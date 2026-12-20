---
kb_section: MultiVRF
minimal_sidebar: true
pre_scroll: true
title: Summary
date: 2009-09-02 08:00:00+0200
---
Multi-VRF functionality, available on many modern routers and layer-3 switches, gives you the ability to configure multiple Virtual Routing and Forwarding tables on a single router without deploying full-blown MPLS VPN functionality.

You can use Multi-VRF functionality to implement tightly controlled VPNs across a traditional enterprise IP network without changing the network core or introducing MPLS VPN functionality in the network. The VRFs configured on the edge routers have to be connected with distinct logical or physical interfaces; if you want to leverage an existing IP infrastructure, your only option is to implement GRE or DMVPN tunnels.

{{<note>}}

In pure switched-LAN environments, you can use separate VLANs for the VPN links.

{{</note>}}

The Multi-VRF solution does not scale well if you want to deploy numerous VPNs across a common infrastructure. If your network is evolving in that direction, consider deploying the MPLS VPN technology in your network.

## More to Explore

* More [NAT](/tag/nat/) and [MPLS VPN](/tag/mpls-vpn/) hints
