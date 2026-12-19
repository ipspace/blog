---
title: "Redistributing OSPFv3 External Routes into RIPng on Cisco IOS"
date: 2026-12-16 08:33:00+0100
tags: [ OSPF, netlab ]
netlab_tag: quirks
ospf_tag: details
---
It seems like every time I test a slightly unusual combination of device features, some implementation quirk (I should have known about in retrospect) inevitably trips me up. This time, Cisco IOS failed to redistribute OSPFv3 external routes into RIPng.

### The Background

While I was testing which devices [don't redistribute OSPF external routes into RIP](/2026/12/ospf-redistribute-external/) due to suboptimal _netlab_ configuration templates, Cisco IOS XE consistently failed the IPv6 portion of the OSPF-to-RIP redistribution tests. The device configurations looked OK; the IPv6 routes were visible in the IPv6 routing table on the Cisco IOS XE device, but they were not sent to RIP.
<!--more-->
### Reproducing the Behavior

I decided to reproduce the behavior with a minimum possible topology:

* Three devices: two FRR containers running RIPng or OSPFv3 respectively, and a Cisco IOL node running both routing protocols.
* The Cisco IOL node is redistributing OSPFv3 into RIPng.
* LLA-only addressing on all point-to-point links to keep the routing tables clean.
* An extra subnet on the OSPFv3-only node redistributed as an E2 route into OSPFv3.

{{<figure src="/2026/12/ospfv3-ripng-topo.png" caption="Lab topology">}}

Here's the resulting _netlab_ topology file:

{{<printout>}}
provider: clab
defaults.device: frr
addressing:
  loopback: { ipv4: False, ipv6: 2001:db8::/48 }
  p2p: { ipv4: False, ipv6: True }
  lan: { ipv4: False, ipv6: 2001:db8:cafe::/48 }

nodes:
  dut:
    module: [ ospf, ripv2 ]
    device: iol
    ripv2.import: [ ospf ]
  xrip:
    module: [ ripv2 ]
  xospf:
    module: [ ospf ]
    ospf.import: [ connected ]

links:
- interfaces: [ dut, xrip ]
  ospf: False
- interfaces: [ dut, xospf ]
  ripv2: False
- interfaces: [ xospf ]
  ospf: False
{{</printout>}}

It should be easy to read and understand even if you've never touched _netlab_. The only potentially unusual details:

* _netlab_ has default IPv4 address pools. I decided to test an IPv6-only network, so I disabled IPv4 in all pools.
* _netlab_ tries to be as helpful as possible and automatically enables every IGP on all interfaces where it could be useful; thus, I had to disable OSPFv3 and RIPng on links where they should not have been used (lines 21, 23, and 25).

### The Results

The above topology resulted in the following device configuration on Cisco IOS XE:

{{<printout caption="Cisco IOS XE OSPFv3-to-RIP redistribution configuration">}}
interface Loopback0
 no ip address
 ipv6 address 2001:DB8:0:1::1/64
 ipv6 rip default enable
 ospfv3 1 ipv6 area 0.0.0.0
!
interface Ethernet0/1
 description dut -> xrip
 no ip address
 ipv6 enable
 ipv6 rip default enable
!
interface Ethernet0/2
 description dut -> xospf
 no ip address
 ipv6 enable
 ipv6 nd ra interval 5
 ospfv3 network point-to-point
 ospfv3 1 ipv6 area 0.0.0.0
!
router ospfv3 1
 router-id 10.0.0.1
 !
 address-family ipv6 unicast
 exit-address-family
!
ipv6 router rip default
 redistribute ospf 1 match internal external 1 external 2
{{</printout>}}

Here's the IPv6 routing table on Cisco IOS XE:

{{<printout caption="IPv6 routing table on Cisco IOS XE running OSPFv3 and RIPng">}}
dut#show ipv6 route
...
C   2001:DB8:0:1::/64 [0/0]
     via Loopback0, directly connected
L   2001:DB8:0:1::1/128 [0/0]
     via Loopback0, receive
O   2001:DB8:0:3::/64 [110/10]
     via FE80::7CDD:2BB9:D9F6:874E, Ethernet0/2
O   2001:DB8:0:3::1/128 [110/10]
     via FE80::7CDD:2BB9:D9F6:874E, Ethernet0/2
OE2 2001:DB8:CAFE::/64 [110/20]
     via FE80::7CDD:2BB9:D9F6:874E, Ethernet0/2
L   FF00::/8 [0/0]
     via Null0, receive
{{</printout>}}

And here's the IPv6 routing table on the FRRouting container running only RIPng. It has routes for the XOSPF loopback interface (advertised as an intra-area OSPFv3 route), but not for its LAN subnet (advertised as an external OSPFv3 route).

{{<printout caption="IPv6 routing table on FRRouting container">}}
xrip# show ipv6 route
...
IPv6 unicast VRF default:
R>* 2001:db8:0:1::/64 [120/2] via fe80::a8bb:ccff:fe00:110, eth1, weight 1, 00:22:25
C>* 2001:db8:0:2::/64 is directly connected, lo, weight 1, 00:22:33
L>* 2001:db8:0:2::1/128 is directly connected, lo, weight 1, 00:22:33
R>* 2001:db8:0:3::/64 [120/11] via fe80::a8bb:ccff:fe00:110, eth1, weight 1, 00:20:12
R>* 2001:db8:0:3::1/128 [120/11] via fe80::a8bb:ccff:fe00:110, eth1, weight 1, 00:20:12
C>* fe80::/64 is directly connected, eth1, weight 1, 00:22:31
{{</printout>}}

Can you figure out what my blunder was?

As I was looking at that table, I started wondering why the OSPFv3 route redistributed into RIPn5 has a metric of 11, and then it hit me.

### It's the Metric, Stupid!

The intra-area OSPFv3 routes on DUT (for example, 2001:DB8:0:3::/64) have an OSPFv3 cost of ten (due to the default interface cost on the DUT-XOSPF link), while the E2 OSPFv3 route has a cost of twenty. Obviously, the OSPFv3 cost is copied directly into the RIPng metric and increased by one when DUT sends the RIPng update. Here's the RIPng update DUT is sending:

```
RIPng [Et0/1, default VRF]: process "default" is sending a multicast update.
       src=FE80::A8BB:CCFF:FE00:110
       dst=FF02::9 (Ethernet0/1)
       sport=521, dport=521, length=92
       command=2, version=1, mbz=0, #rte=4
       tag=0, metric=1, prefix=2001:DB8:0:1::/64
       tag=0, metric=10, prefix=2001:DB8:0:3::1/128
       tag=0, metric=10, prefix=2001:DB8:0:3::/64
       tag=0, metric=16, prefix=2001:DB8:CAFE::/64
```

### Why, Oh Why???

The root cause is the "wonderful" RIPng default: **metric transparent**. Here's the redistribute command help for RIPng:

```
dut(config)#ipv6 router rip default
dut(config-rtr)#redistribute ospf 1 metric ?
  <1-16>  Default metric (default is transparent)
```

To make things worse, RIPng has no **default metric** configuration command to use as a fallback.

I'm positive someone (buying enough boxes) had a really good use case[^GR] for this behavior, and it *might* make sense to use transparent metric for BGP-to-RIP redistribution *if the MED was set to a low value*, but making that a default is (in my totally biased opinion) asking for trouble (as in: a ranty blog post).

Anyhow, while I was ranting, I figured out the root cause, allowing me to [fix the configuration template](https://github.com/ipspace/netlab/pull/4323/). I guess blog posts can serve as [rubber ducks](https://en.wikipedia.org/wiki/Rubber_duck_debugging) sometimes.

[^GR]: Let me guess: two-way RIPng-to-BGP redistribution in an MPLS/VPN network?
