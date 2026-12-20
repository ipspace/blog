---
kb_section: BGPLoadBalancing
minimal_sidebar: true
pre_scroll: true
title: External BGP Load Balancing
date: 2007-11-01 08:00:00+0100
---
The IGP-based load balancing commonly used within an autonomous system is applicable to external BGP (EBGP) sessions as well and allows you to split the traffic load on parallel lines between a pair of EBGP-speaking routers (Figure 3).

{{<figure src="/kb/Internet/BGPLoadBalancing/EBGPLoopback.jpg" caption="Figure 3: Load balancing with multihop EBGP session">}}

To enable this type of load balancing, you have to configure a multihop EBGP session between loopback interfaces and use static host routes (or an IGP) to make the loopback address of the EBGP neighbor reachable. As there are multiple paths to the neighbor's loopback address (which is the BGP next hop), the load balancing works as expected.

{{<note>}}
An alternate design, available only on serial links, is to use the same IP address on all parallel links.
{{</note>}}

The true BGP-only EBGP load balancing is configured with the **maximum-paths** router configuration command and allows a BGP router with multiple EBGP sessions to load balance the traffic toward destinations received in EBGP updates. However, as the router would only load balance across "equal-cost" EBGP routes, severe limitations apply:

* All EBGP sessions must be established with routers in the same autonomous system. Routes received from different autonomous systems are never considered to have equal cost.

* All the path selection attributes of the received routes (MED, AS Path) have to be the same. Obviously, the routes also have to have equal BGP local preference and weight (if you set those with an inbound **route-map**).

{{<note>}}

Although the router only considers the autonomous system (AS) path length when selecting the best BGP path, the actual value of the AS path attribute has to match for two paths to be considered equal-cost.

{{</note>}}

The only applicability of EBGP load balancing is thus the design where a single BGP router has two EBGP sessions into the same autonomous system (Figure 4).

{{<figure src="/kb/Internet/BGPLoadBalancing/EBGPBalancing.jpg" caption="Figure 4: EBGP load balancing">}}

Even then, unless the EBGP sessions terminate on the same router (which would not make sense; you could use the scenario above), you would have to configure IBGP-based load balancing (described in the next section) in the adjacent autonomous system to achieve balanced traffic in the reverse direction. In all other designs, the best you could hope for is load sharing, usually achieved with sophisticated design or clever configuration tricks.
