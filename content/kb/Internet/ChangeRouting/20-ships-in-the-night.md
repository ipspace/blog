---
kb_section: ChangeRouting
minimal_sidebar: true
pre_scroll: true
title: Ships in the Night
date: 2007-10-01 08:00:00+0200
---
The first migration step is very simple: deploy the new routing protocol on all routers with a very high administrative distance. Since we're going from EIGRP to OSPF, you have to design your OSPF areas in advance; replacing EIGRP with a flat single-area OSPF network might not be a good idea if your network is too large.

Assuming you did not do any route summarization in EIGRP (and it's amazing how few people actually use route summarization in EIGRP), you would not need to consider OSPF inter-area summarization in the migration phase, but might want to add it in a later stage to further stabilize your network.

{{<note>}}

When designing OSPF areas, you have to be very careful to establish the correct boundaries of area 0. EIGRP by itself imposes no restrictions on traffic flow (unless you deploy route filters, summarization, or stub routers), whereas OSPF does not allow inter-area traffic unless the path goes through area 0 (which you can extend with virtual links).

{{</note>}}

After you've completed the OSPF network design, start deploying OSPF on your routers:

* Configure an OSPF routing process
* Set the administrative distance of OSPF routes above 200 (by default, EIGRP external routes have an administrative distance of 170) with the **distance ospf** router configuration command
* Assign individual IP interfaces to OSPF areas.

{{<note info>}}

**Hint:** Unless you have a very large number of interfaces on a single router or a very well-designed addressing scheme, it's [easier to assign each individual interface to an OSPF area](/2007/07/be-smart-when-using-ospf-network/) with the **ip ospf *id* area *area-number*** interface configuration command than using the **network** statements.

{{</note>}}

When you've completed OSPF configuration on a particular router, check that the expected OSPF neighbors are discovered and that no OSPF routes appear in the IP routing table. OSPF routes might appear in the IP routing table if you forgot to change the OSPF administrative distance (in which case you'd likely encounter an interesting routing loop) or if your EIGRP network used route summarization that you were not aware of (either configured with the **ip summary-address eigrp** interface configuration command or the default automatic EIGRP summarization between major networks).

{{<note info>}}

**Hint:** To ensure you don't make configuration errors, it's advantageous to have an automatic configuration generation tool.

{{</note>}}
