---
kb_section: OSPFDefault
minimal_sidebar: true
pre_scroll: true
title: Stub Areas
date: 2008-07-01 08:00:00+0200
---
Stub areas are OSPF areas with no external connectivity (routers cannot redistribute non-OSPF routes into a stub area). To ensure end-to-end connectivity between routes in stub areas and external destinations, all area border routers (ABRs) originate default routes into stub areas. These routes are advertised as inter-area (summary) routes. For example, A1 and A2 advertise the default route into area 11 of the sample network shown in Figure 1 as displayed in Listing 11.

{{<cc>}}Listing 11: Default routes in a stub area{{</cc>}}
```
S1#show ip ospf database summary 0.0.0.0 | exc LS|Check|Opt

            OSPF Router with ID (10.0.1.6) (Process ID 1)

                Summary Net Link States (Area 11)

  Link State ID: 0.0.0.0 (summary Network Number)
  Advertising Router: A1
  Length: 28
  Network Mask: /0
        TOS: 0  Metric: 1

  Link State ID: 0.0.0.0 (summary Network Number)
  Advertising Router: A2
  Length: 28
  Network Mask: /0
        TOS: 0  Metric: 1
```

Unless configured otherwise, the default routes are advertised into the stub area with an OSPF metric equal to one. The routers within the stub area thus select the nearest ABR to reach external destinations. If there is a significant bandwidth mismatch between the stub area and the network core (for example, one of the ABRs has a slow core link, as shown in Figure 6), you have to ensure that the routers within the stub area select the desired ABR; adjust the metric of the inter-area default route.

{{<figure src="/kb/Internet/OSPFDefault/StubDefault.jpg" caption="Figure 6: Primary/backup ABR design in an OSPF stub area">}}

The inter-area default route metric is configured with the **area default-cost** router configuration command. In the sample network from Figure 6, the cost of the default route should be raised on the A2 router (Listing 12), ensuring that all routers within the stub area select A1 as the preferred ABR (Listing 13 and Listing 14).

{{<note>}}

ABR selection becomes even more important in the totally stubby areas, as the ABRs advertise only the default route and no other inter-area summaries into these areas.

{{</note>}}

{{<cc>}}Listing 12: High cost of inter-area default route within area 11 is configured on A2{{</cc>}}
```
router ospf 1
 area 11 stub
 area 11 default-cost 64000
```

{{<cc>}}Listing 13: Default routes in stub area 11{{</cc>}}
```
S1#show ip ospf database summary 0.0.0.0 | exc LS|Check|Opt

            OSPF Router with ID (10.0.1.6) (Process ID 1)

                Summary Net Link States (Area 11)

  Link State ID: 0.0.0.0 (summary Network Number)
  Advertising Router: A1
  Length: 28
  Network Mask: /0
        TOS: 0  Metric: 1

  Link State ID: 0.0.0.0 (summary Network Number)
  Advertising Router: A2
  Length: 28
  Network Mask: /0
        TOS: 0  Metric: 64000
```

{{<cc>}}Listing 14: All routers within the stub area select A1 as the preferred ABR{{</cc>}}
```
S1#show ip route 0.0.0.0
Routing entry for 0.0.0.0/0, supernet
  Known via "ospf 1", distance 110, metric 51, candidate default path, type inter area
  Last update from 10.0.7.13 on Serial1/0, 00:02:33 ago
  Routing Descriptor Blocks:
  * 10.0.7.13, from 10.0.1.1, 00:02:33 ago, via Serial1/0
      Route metric is 51, traffic share count is 1
```
