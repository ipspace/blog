---
kb_section: OSPFDefault
minimal_sidebar: true
pre_scroll: true
title: Not-So-Stubby Areas
date: 2008-07-01 08:00:00+0200
---
The not-so-stubby areas (NSSAs) present a particular challenge to router vendors, as the routers within the NSSA could originate an external default route with the NSSA external route (type-7) LSA.

{{<note>}}

Cisco routers don't advertise external default routes into an NSSA area even when configured with **default-information originate always**, but RFC 3101 does not explicitly prohibit default route advertising into an NSSA area.

{{</note>}}

The Cisco routers acting as ABRs in an NSSA area thus don't advertise the OSPF default route without manual configuration. You can configure the ABRs to advertise the OSPF default route with the following configuration commands:

* **area nssa default-information-originate** advertises a type-7 (NSSA external) default route into the NSSA area. Similar to the **default-information originate** command, this command enables you to configure the external metric and metric type.
* **area nssa no-summary** configures an NSSA area as a totally stubby area (no inter-area summaries are advertised into the NSSA area) and generates an inter-area (type 3) external route. You can adjust the metric of this default route with the **area default-cost** router configuration command.

{{<note warn>}}

If you don't configure the default route origination into an NSSA area with one or the other router configuration command, the routers within the area will not be able to reach destinations advertised as external routes within the OSPF backbone area.

{{</note>}}

The considerations for default route metrics are the same as in the stub area or external default route designs: if the routers within an NSSA area should choose the closest ABR (default scenario), the default route metrics should be identical on all ABRs. If you want to implement a primary/backup scenario, you should use an E2 metric type (to ensure that the intra-area cost is not added to the cost of the default route) and different default route metrics on ABRs.

If one of the ABRs has a significantly faster core uplink than the other ABRs in the same area (see Figure 7 for a sample network diagram), you should advertise type-7 default routes with different E2 metrics into the NSSA area. The relevant parts of the OSPF router configuration on A2 and A3 are included in Listing 15 and Listing 16, and the OSPF topology database in area 22 is displayed in Listing 17.

{{<figure src="/kb/Internet/OSPFDefault/NSSADefault.jpg" caption="Figure 7: Primary/backup ABR design in an NSSA area">}}

{{<cc>}}Listing 15: OSPF router configuration on A2{{</cc>}}
```
router ospf 1
 log-adjacency-changes
 area 11 stub
 area 11 default-cost 64000
 area 22 nssa default-information-originate metric 20
```

{{<cc>}}Listing 16: OSPF router configuration on A3{{</cc>}}
```
router ospf 1
 log-adjacency-changes
 area 22 nssa default-information-originate metric 10
```

{{<cc>}}Listing 17: External default routes in the NSSA area{{</cc>}}
```
R1#show ip ospf database nssa 0.0.0.0 | exc LS|Check|Opt|Length

            OSPF Router with ID (10.0.1.8) (Process ID 1)

                Type-7 AS External Link States (Area 22)

  Link State ID: 0.0.0.0 (External Network Number )
  Advertising Router: A2
  Network Mask: /0
        Metric Type: 2 (Larger than any link state path)
        Metric: 20
        Forward Address: 0.0.0.0
        External Route Tag: 0

  Link State ID: 0.0.0.0 (External Network Number )
  Advertising Router: A3
  Network Mask: /0
        Metric Type: 2 (Larger than any link state path)
        Metric: 10
        Forward Address: 0.0.0.0
        External Route Tag: 0
```
