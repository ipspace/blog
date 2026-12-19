---
kb_section: OSPFDefault
minimal_sidebar: true
pre_scroll: true
title: Integration with Other Routing Protocols
date: 2008-07-01 08:00:00+0200
---
If OSPF is not your core routing protocol, you might want to replace two-way route redistribution between OSPF and the core routing protocol (most commonly BGP) with advertisements of the default route into the OSPF domain. For example, if you use an MPLS VPN service with BGP as the routing protocol for your international connectivity and multi-area OSPF within each country (Figure 5), the default routing from OSPF toward BGP might simplify your overall network design and increase the stability of in-country networks because the international route flaps would not be propagated to local OSPF areas.

{{<figure src="/kb/Internet/OSPFDefault/BGPIntegration.jpg" caption="Figure 5: Integration with BGP-based MPLS VPN backbone">}}

To prevent black holes caused by failures in the MPLS VPN infrastructure or PE-CE links, X1 and X2 should not advertise the default route unconditionally, but only if they're receiving BGP routes from the MPLS VPN backbone. You can use the **default-information originate route-map** command to achieve this goal: whenever a route in the IP routing table matches the conditions specified in the route-map, the default route is advertised into OSPF.

{{<note warn>}}

The **route-map** specified in the **default-information originate route-map** command checks the entries in the IP routing table. Therefore, you can use matches on IP prefixes, next-hops and metrics, but not on BGP attributes such as AS-path or local preference.

{{</note>}}

The **default-information originate route-map** command is very limited in its functionality:

* The **route-map** has to use a standard IP access list to match the IP route in the main IP routing table. Prefix lists don't work.
* The entry in the standard IP access list has to be an exact match of the entry in the main IP routing table. Wildcard bits don't work.
* The default route is originated only when a major network is matched (tested in IOS release 12.2SRC). You cannot originate a default route based on the presence of a subnet or a supernet.

Assuming that the presence of the IP prefix 198.18.2.0/24 indicates that the MPLS VPN backbone is operational, you could originate the default route into the OSPF network from X1 and X2 with the configuration in Listing 10.

{{<cc>}}Listing 10: Route map-based default route origination on X1 and X2{{</cc>}}
```
router ospf 1
 default-information originate always metric 10 route-map CoreRoutes
!
route-map CoreRoutes permit 10
 match ip address CoreRoutes
!
ip access-list standard CoreRoutes
 permit 198.18.2.0
```

{{<note>}}

You should set the default route metrics based on whether you want to have load-balancing between X1 and X2, or a primary/backup design.

{{</note>}}
