---
kb_section: OSPFDefault
minimal_sidebar: true
pre_scroll: true
title: Conditional Default Route Origination
date: 2008-07-01 08:00:00+0200
---
Whenever you have multiple upstream links from your OSPF network, you should not use unconditional default route advertisements, as they might result in traffic "black holes." For example, if both X1 and X2 in the sample network advertise the default route unconditionally and one of the Internet links fails, the traffic sent to the router with the failed link would be dropped (Figure 3).

{{<figure src="/kb/Internet/OSPFDefault/BlackHole.jpg" caption="Figure 3: Unconditional default route advertisement results in a traffic black hole">}}

The easiest conditional default route origination is configured with the **default-information originate** router configuration command without the **always** option, which will advertise an external default route into the OSPF domain only if the advertising router has a non-OSPF default route in its routing table.

{{<note>}}

The **default-information originate** command without the **always** option is functionally equivalent to redistributing the default route into OSPF.

{{</note>}}

In the sample network, this command has to be entered on X1 and X2, resulting in two external default routes being originated into the OSPF domain. Both routers would also need a non-OSPF default route. You could use static routes pointing to the Internet interface (as shown in Listing 3), [static routes based on IP SLA measurements](/2008/01/ospf-default-route-based-on-ip-sla/) (reliable static routes), [PPP-](/2007/11/install-default-route-with-ppp/) or [DHCP-based](/2007/08/dhcp-based-static-routes/) default routes or even [BGP-advertised default routes](/2007/11/bgp-default-route/).

{{<cc>}}Listing 3: Conditional default route origination on X1 and X2{{</cc>}}
```
interface Serial1/3
 description *** Upstream link to the Internet ***
 ip address 10.0.7.37 255.255.255.252
 encapsulation ppp
!
router ospf 1
 default-information originate
!
ip route 0.0.0.0 0.0.0.0 Serial1/3
```

After configuring conditional default route origination on X1 and X2, both routers start announcing the default route as an E2 OSPF route with metric 1 (Listing 4). Since the external metrics are identical, each OSPF router in the non-stub areas selects the closest exit point, resulting in proximity-based load sharing. For example, A1 will select X1 as its exit point (Listing 5), while A3 will select X2. A2 has two equal-cost paths toward the Internet (A1-X1 and A2-X2) and thus will load-balance between them (Listing 6).

{{<cc>}}Listing 4: External routes in the OSPF topology database{{</cc>}}
```
A1#show ip ospf data ext 0.0.0.0 | exc Options|LS|Check|TOS|Length

            OSPF Router with ID (10.0.1.1) (Process ID 1)

                Type-5 AS External Link States

  Link State ID: 0.0.0.0 (External Network Number )
  Advertising Router: X1
  Network Mask: /0
        Metric Type: 2 (Larger than any link state path)
        Metric: 1
        Forward Address: 0.0.0.0
        External Route Tag: 1

  Link State ID: 0.0.0.0 (External Network Number )
  Advertising Router: X2
  Network Mask: /0
        Metric Type: 2 (Larger than any link state path)
        Metric: 1
        Forward Address: 0.0.0.0
        External Route Tag: 1
```

{{<cc>}}Listing 5: Default route on A1 points toward X1{{</cc>}}
```
A1#show ip route 0.0.0.0
Routing entry for 0.0.0.0/0, supernet
  Known via "ospf 1", distance 110, metric 1, candidate default path
  Tag 1, type extern 2, forward metric 50
  Last update from 10.0.7.10 on Serial1/0, 00:34:44 ago
  Routing Descriptor Blocks:
  * 10.0.7.10, from 10.0.1.4, 00:34:44 ago, via Serial1/0
      Route metric is 1, traffic share count is 1
      Route tag 1
```

{{<cc>}}Listing 6: A2 load-shares traffic between X1 and X2{{</cc>}}
```
A2#show ip route 0.0.0.0
Routing entry for 0.0.0.0/0, supernet
  Known via "ospf 1", distance 110, metric 1, candidate default path
  Tag 1, type extern 2, forward metric 51
  Last update from 10.2.1.3 on FastEthernet0/0, 00:35:56 ago
  Routing Descriptor Blocks:
    10.2.1.3, from 10.0.1.5, 00:35:56 ago, via FastEthernet0/0
      Route metric is 1, traffic share count is 1
      Route tag 1
  * 10.2.1.1, from 10.0.1.4, 00:36:12 ago, via FastEthernet0/0
      Route metric is 1, traffic share count is 1
      Route tag 1
```
