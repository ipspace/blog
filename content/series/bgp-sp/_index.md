---
title: BGP in Service Provider Networks
description: "BGP in service provider networks: BGP-free core and MPLS transport, Internet routing and peering, Internet exchange points, and traffic engineering with BGP-LS and PCEP."
sidebar_box: skip
layout: custom
tags: [ BGP ]
bgp_tag: using_series
series_weight: 450
---
BGP was designed to exchange routing information between autonomous systems in the global Internet, and service providers remain its most demanding users: they carry the full Internet routing table, implement complex routing policies with their customers and peers, and use BGP as the control plane for transport and VPN services.
<!--more-->
This series focuses on the service provider network core and Internet routing. You might also want to explore these related series:

* [Building VPN Services with BGP](/series/bgp-vpn/) (MPLS/VPN, DMVPN, and EVPN)
* [BGP Route Reflectors](/series/bgp-rr/) and [BGP Next Hop Processing](/series/bgp_nh/)
* [BGP Security](/series/bgp-security/)
* [Optimizing the Size of the BGP Table](/series/vagg/) and [Valley-Free Routing](/series/valley-free/)

### Service Provider Network Core

These blog posts describe the BGP-free core concept (using MPLS, SR-MPLS or SRv6 to reach the egress routers), MPLS transport for BGP next hops (LDP, BGP labeled unicast, segment routing), and interactions between BGP and IGP:

{{<series-listing tag="core" year="sure">}}

### Internet Routing and Peering

Over the years, I wrote "a few" blog posts about the challenges of the ever-growing global Internet routing table, inter-AS routing, peering, and keeping your customers happy:

{{<series-listing tag="internet" year="sure">}}

### Internet Exchange Points

Small Internet Service Providers quickly realized it's best to exchange customer traffic over shared LANs that became known as *Internet Exchange Points*.  These blog posts explain why IXPs have to provide layer-2 services, the various layer-2 transport options, and how IXPs use BGP route servers.

{{<series-listing tag="ixp" year="sure">}}

### Traffic Engineering with BGP-LS and PCEP

PCEP lets a central (SDN) controller install end-to-end traffic-engineering paths into a network core. To do that well, the controller needs visibility into the network's current state, and as is often the case, the IETF decided to throw yet another BGP address family at the problem: routers can use the BGP-LS address family to send IGP (OSPF or IS-IS) information as BGP updates to an SDN controller.

{{<series-listing tag="te" year="sure">}}

{{<series-listing notag="sure" title="Posts I Forgot to Classify">}}
