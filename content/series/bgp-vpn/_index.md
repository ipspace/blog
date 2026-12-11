---
title: Building VPN Services with BGP
description: "Building VPN services with BGP: MPLS/VPN, BGP in DMVPN networks, and EVPN."
sidebar_box: skip
layout: custom
tags: [ BGP ]
bgp_tag: using_series
series_weight: 450
---
BGP can carry more than IPv4 and IPv6 prefixes. The MP-BGP extensions made it the control plane of choice for VPN services, first for MPLS/VPN, and more recently for EVPN. Its scalability and policy mechanisms also make it a good fit for large-scale DMVPN networks.
<!--more-->
### MPLS/VPN

MPLS/VPN uses MP-BGP to carry customer routes (VPNv4 and VPNv6 prefixes) between PE routers. These blog posts cover PE-CE routing, Internet access in a VRF, load balancing, AS numbers in VPN backbones, and implementation quirks:

{{<series-listing tag="mplsvpn" year="sure">}}

You'll find more MPLS/VPN details (including troubleshooting, transport options, and Carrier's Carrier designs) in the [MPLS VPN](/tag/mpls-vpn/) blog posts. MPLS/VPN also works over [SR-MPLS](/tag/sr-mpls/) and [SRv6](/tag/srv6/) transport, and you can use it (or EVPN) to build [hub-and-spoke VPN topologies](/2024/09/hub-spoke-vpn-topology/).

### BGP in DMVPN Networks

These blog posts describe how you can use BGP to build large, scalable DMVPN networks. You'll find more DMVPN details on the [DMVPN](/tag/dmvpn/) page.

{{<series-listing tag="dmvpn" year="sure">}}

### EVPN

EVPN uses MP-BGP to build layer-2 and layer-3 VPN services running over MPLS or VXLAN transport. These blog posts cover the BGP aspects of EVPN; you'll find many more EVPN details on the [EVPN](/tag/evpn/) page.

{{<series-listing tag="evpn" year="sure">}}

{{<series-listing notag="sure" title="Posts I Forgot to Classify">}}
