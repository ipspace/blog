---
kb_section: BGPLoadBalancing
minimal_sidebar: true
pre_scroll: true
title: Summary
date: 2007-11-01 08:00:00+0100
---
In well-designed networks, you can achieve a surprising amount of load balancing even when you use BGP as one of your core routing protocols.

It's always possible to load-balance between a pair of edge routers; if you don't have two equal-cost paths between them across your network, you can engineer them with MPLS Traffic Engineering. Similarly, you can always load-balance traffic across parallel links between two edge routers in adjacent autonomous systems.

Furthermore, you can configure EBGP load balancing on edge routers that have multiple links connected to neighbors in the same adjacent autonomous system, as long as routes received from all neighbors have the same AS path and MED (and they have the same local preference and weight if you've set these attributes with an inbound **route-map**). Load balancing between EBGP and IBGP routes is not possible, as it might lead to forwarding loops.

You can also configure IBGP load-balancing, allowing you to split traffic between a number of edge routers, as long as all the BGP paths received from them have identical path-selection attributes and the IGP cost to the BGP next-hop is the same. With the support of the *link bandwidth* extended community introduced in IOS release 12.3, you can split the traffic proportionally to the interface bandwidth of the inter-AS links.

## More to Explore

* [Unequal cost load balancing](/2007/02/unequal-cost-load-sharing/)
* [Unequal load split with static routes](/2007/02/unequal-load-split-with-static-routes/)
* [CEF load balancing algorithms](/2006/10/cef-per-destination-load-sharing/)
* [Per-port CEF load balancing](/2006/12/per-port-cef-load-sharing/)
* [More load balancing tips](/2007/02/unequal-cost-load-sharing/)
* [More CEF tips](/tag/cef/)

## Get Hands-On Experience

You can practice the BGP load balancing features described in this article in these free [BGP lab exercises](https://bgplabs.net/):

* [Load Balancing Across External BGP Paths](https://bgplabs.net/lb/1-ebgp/)
* [EBGP Load Balancing with BGP Link Bandwidth](https://bgplabs.net/lb/2-dmz-bw/)
* [IBGP Load Balancing with BGP Link Bandwidth](https://bgplabs.net/lb/3-ibgp/)
* [IBGP Load Balancing with BGP Additional Paths](https://bgplabs.net/lb/4-ibgp-add-path/)
