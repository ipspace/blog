---
kb_section: LoadBalancing
minimal_sidebar: true
pre_scroll: true
title: Configure MPLS TE Tunnels
date: 2006-11-01 08:00:00+0100
---
In this section, you'll find the steps necessary to implement a load-balancing design in an IP network running the OSPF routing protocol. The section lists only the steps necessary to configure the routers; in-depth technology explanation and further reading can be found in the references at the end of the article.

Before you can configure the MPLS TE tunnels in our design, you have to prepare the underlying MPLS TE infrastructure with the following steps:

1. Enable CEF with the **ip cef** global configuration command. MPLS TE tunnels can only work in conjunction with CEF switching.

2. Enable MPLS TE on all the routers that an MPLS TE tunnel can cross with the **mpls traffic-eng tunnels** global configuration command.

3. Specify the interface bandwidth on all interfaces (or at least those interfaces that have no hardware default, like the WAN links) with the **bandwidth** interface configuration command.

4. Specify the amount of interface bandwidth the MPLS TE tunnels can use with the **ip rsvp bandwidth *bandwidth*** interface configuration command.

5. Enable MPLS TE on all interfaces that an MPLS TE tunnel can cross with the **mpls traffic-eng tunnels** interface configuration command.

6. Enable OSPF support for MPLS TE with the **mpls traffic-eng router-id *interface*** and **mpls traffic-eng area *area*** router configuration commands.

The complete configuration for the A1 router is displayed in Listing 4. Similar commands have to be entered on A2, B1, and B2.

{{<cc>}}Listing 4: MPLS TE infrastructure configuration on A1{{</cc>}}
```
hostname A1
!
ip cef
!
mpls traffic-eng tunnels
!
interface Loopback0
 ip address 172.16.0.11 255.255.255.255
!
interface FastEthernet0/0
 mpls traffic-eng tunnels
 ip rsvp bandwidth 100000
!
interface Serial0/0/0.100 point-to-point
 description *** Link to B1 ***
 bandwidth 2000
 mpls traffic-eng tunnels
 ip rsvp bandwidth 2000
!
router ospf 1
 mpls traffic-eng router-id Loopback0
 mpls traffic-eng area 0
```

Once the MPLS TE infrastructure has been configured, you have to configure two MPLS TE tunnels on each router:

1. Create **tunnel** interfaces. Specify tunnel encapsulation with the **tunnel mode mpls traffic-eng** command and the tunnel endpoint with the **tunnel destination *ip-address*** command.

{{<note>}}

The IP address entered in the **tunnel destination** command must match the IP address entered in the **mpls traffic-eng router-id** command on the tunnel tail router.

{{</note>}}

2. Specify an IP address on the tunnel interfaces (most commonly MPLS TE tunnels are unnumbered interfaces).

3. Allow the tunnels to be used as shortcuts by the dynamic routing protocols with the **tunnel mpls traffic-eng autoroute announce** command.

The direct tunnel between a pair of routers shall follow the optimum IP routing path, so you can use the **tunnel mpls traffic-eng path-option 1 dynamic** command. The path for the tunnel across the second parallel WAN link can be specified in three ways:

* You could specify the hop-by-hop explicit path listing ingress interface IP addresses or router-ids of each router in the explicit path (awkward and error-prone);

* You could use MPLS TE link attributes and tunnel affinity bits to ensure that the tunnels follow specific links (manageable, but complex);

* The best configuration option is the use of the *IP explicit address exclusion* feature introduced in IOS release 12.2(4)T, where you specify which IP addresses the tunnel shall *not* use (in our design, tunnel A1-A2-B2-B1 shall not cross the WAN link A1-B1).

The tunnel configuration on A1 is summarized in Listing 5.

{{<cc>}}Listing 5: Tunnel configuration on A1{{</cc>}}
```
interface Tunnel0
 ip unnumbered Loopback0
 tunnel destination 172.16.0.21
 tunnel mode mpls traffic-eng
 tunnel mpls traffic-eng autoroute announce
 tunnel mpls traffic-eng path-option 1 explicit name Through_A2
 tunnel mpls traffic-eng path-option 2 dynamic
 tunnel mpls traffic-eng record-route
!
interface Tunnel1
 ip unnumbered Loopback0
 tunnel destination 172.16.0.21
 tunnel mode mpls traffic-eng
 tunnel mpls traffic-eng autoroute announce
 tunnel mpls traffic-eng path-option 1 dynamic
 no routing dynamic
!
ip explicit-path name Through_A2 enable
 exclude-address 172.16.1.2
```
