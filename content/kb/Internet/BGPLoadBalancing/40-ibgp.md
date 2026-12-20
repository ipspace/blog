---
kb_section: BGPLoadBalancing
minimal_sidebar: true
pre_scroll: true
title: IBGP Load Balancing
date: 2007-11-01 08:00:00+0100
---
IBGP load balancing addresses the next common design scenario: for redundancy purposes, our network has two egress routers toward a neighboring AS. Although it's clear that these two routers cannot load-balance traffic toward the neighboring AS, at least the other routers in our AS should be able to do so (from *POP* into *neighbor AS* in Figure 6).

{{<figure src="/kb/Internet/BGPLoadBalancing/IBGPLoadBalancing.jpg" caption="Figure 6: IBGP Load Balancing">}}

The IBGP load balancing (configured with the **maximum-paths ibgp *number*** router configuration command) is even more restrictive than the EBGP load balancing. You need a perfect match of BGP attributes (MED, Local preference, complete AS path) and weights, but also equal-cost IGP paths toward the BGP next hops.

The equal-cost requirement might present tough design problems. It's obvious that the IGP cost toward the edge routers has to be the same to enable load balancing; otherwise, there's potential for routing loops. Quite often, you'd like to achieve IBGP load balancing even when the interfaces between the neighboring autonomous systems don't have equal bandwidth. 

In such a case, the paths toward the neighbor AS would not have equal cost if you simply include these interfaces in your IGP (as passive interfaces for security reasons), but there are a few design options to achieve the equal-cost IGP path toward the BGP next hop even in these cases.

## Option #1: Use next-hop-self

As discussed above, if you have equal-cost paths to the edge routers, but the inter-AS interfaces do not have equal bandwidth, the total cost to the BGP next-hop (which is usually the IP address of the edge router in the neighboring AS) will not be the same if you include the inter-AS links as passive interfaces in your IGP (Figure 7).

{{<figure src="/kb/Internet/BGPLoadBalancing/OSPFDomain.jpg" caption="Figure 7: Inter-AS links are passive interfaces in OSPF">}}

In this case, you could set the BGP next hop in internal BGP updates to be the loopback interface of the edge BGP router with the **neighbor *ip-address* next-hop-self** router configuration command, to ensure that the cost to all BGP next-hops is the same.

## Option #2: External OSPF Routes

If you use OSPF as the internal routing protocol in the scenario in Figure 7, you could benefit from the fact that the internal OSPF cost is not added to the cost of the external type-2 OSPF routes. Redistributing inter-AS links as external type-2 OSPF routes with fixed cost will thus ensure that the cost toward the BGP next-hops will be the same, resulting in IBGP load balancing (Figure 8).

Obviously, the intra-AS OSPF cost to the AS boundary router (ASBR; *Edge-1* and *Edge-2* in Figure 8) still has to be equal, as the intra-AS cost is used as a tie-breaker between routes with the same external cost.

{{<note>}}

You could even fix unequal-cost IGP paths by using external type-1 routes with well-considered costs (which you can specify manually in the **redistribute** command).

{{</note>}}

{{<figure src="/kb/Internet/BGPLoadBalancing/OSPFRedistribute.jpg" caption="Figure 8: Inter-AS subnets are redistributed as type-2 external routes into OSPF">}}

## Route Reflectors and IBGP Load Balancing

Before going into sample IBGP load sharing configurations (and associated design challenges), you should be aware of the impact of BGP route reflectors on IBGP load sharing. As discussed in the EBGP load balancing section, each BGP router selects a single best route (even though it might use more than one for packet forwarding) and propagates it to its BGP neighbors.

A route reflector might thus use multiple IBGP routes and load balance between them, but its clients would only receive a single route (Figure 9). The impact of this behavior can only be alleviated with a careful placement of route reflectors or a sophisticated BGP design.

{{<figure src="/kb/Internet/BGPLoadBalancing/RRProblem.jpg" caption="Figure 9: Route reflector kills load balancing">}}

{{<note update>}}
**2026-12-20:** A generic solution ([RFC 7911: Advertisement of Multiple Paths in BGP](https://www.rfc-editor.org/info/rfc7911/)) has emerged since this article has been written. Use it if at all possible instead of relying on weird BGP tricks.
{{</note>}}
