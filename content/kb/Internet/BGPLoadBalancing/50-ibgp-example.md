---
kb_section: BGPLoadBalancing
minimal_sidebar: true
pre_scroll: true
title: IBGP Load Balancing Example
date: 2007-11-01 08:00:00+0100
---
The IBGP load balancing concepts will be illustrated in the sample three-router network shown in Figure 10. Although the POP router receives two paths for IP prefix 10.1.2.0/24 (one from Edge-1, the other from Edge-2, as shown in Listing 7), the IGP cost toward the BGP next hops is not equal (113 versus 51), so there can be no IBGP load balancing and only one path is inserted in the IP routing table (Listing 8).

{{<figure src="/kb/Internet/BGPLoadBalancing/IBGPSample_1.jpg" caption="Figure 10: Unequal-cost BGP network">}}

{{<cc>}}Listing 7: POP router is receiving two IBGP paths toward 10.1.2.0/24{{</cc>}}
```
POP#show ip bgp 10.1.2.0
BGP routing table entry for 10.1.2.0/24, version 2
Paths: (2 available, best #2, table Default-IP-Routing-Table)
Multipath: iBGP
Flag: 0x820
  Not advertised to any peer
  65003 65200 65300
    172.16.1.6 (metric 113) from 172.16.0.12 (172.16.0.12)
      Origin IGP, metric 0, localpref 100, valid, internal
  65003 65200 65300
    192.168.0.6 (metric 51) from 172.16.0.21 (172.16.0.21)
      Origin IGP, metric 0, localpref 100, valid, internal, best
```

{{<cc>}}Listing 8: A single BGP route is inserted into IP routing table{{</cc>}}
```
POP#show ip route 10.1.2.0
Routing entry for 10.1.2.0 255.255.255.0
  Known via "bgp 65001", distance 200, metric 0
  Tag 65003, type internal
  Last update from 192.168.0.6 00:02:39 ago
  Routing Descriptor Blocks:
  * 192.168.0.6, from 172.16.0.21, 00:02:39 ago
      Route metric is 0, traffic share count is 1
      AS Hops 3
      Route tag 65003
```

When the links to the edge of the autonomous system are made equal (their OSPF cost is the same), the two BGP routes have the same cost toward the IGP next-hop (Listing 9) and are both installed in the IP routing table (Listing 10).

{{<cc>}}Listing 9: BGP routes have equal cost to the BGP next-hop{{</cc>}}
```
POP#show ip bgp 10.1.2.0
BGP routing table entry for 10.1.2.0/24, version 5
Paths: (2 available, best #1, table Default-IP-Routing-Table)
Multipath: eBGP iBGP
Flag: 0x900
  Not advertised to any peer
  65003 65200 65300
    172.16.1.6 (metric 100) from 172.16.0.12 (172.16.0.12)
      Origin IGP, metric 0, localpref 100, valid, internal, multipath, best
  65003 65200 65300
    192.168.0.6 (metric 100) from 172.16.0.21 (172.16.0.21)
      Origin IGP, metric 0, localpref 100, valid, internal, multipath
```

{{<cc>}}Listing 10: Both BGP routes are installed into the IP routing table{{</cc>}}
```
POP#show ip route 10.1.2.0
Routing entry for 10.1.2.0 255.255.255.0
  Known via "bgp 65001", distance 200, metric 0
  Tag 65003, type internal
  Last update from 192.168.0.6 00:00:32 ago
  Routing Descriptor Blocks:
  * 192.168.0.6, from 172.16.0.21, 00:00:32 ago
      Route metric is 0, traffic share count is 1
      AS Hops 3
      Route tag 65003
    172.16.1.6, from 172.16.0.12, 00:00:32 ago
      Route metric is 0, traffic share count is 1
      AS Hops 3
      Route tag 65003
```
