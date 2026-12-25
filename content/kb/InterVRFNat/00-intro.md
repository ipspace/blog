---
index: true
kb_section: InterVRFNat
minimal_sidebar: true
title: Inter-VRF NAT in DMVPN Local Internet Exit Designs
url: /kb/InterVRFNat/
tags: [ DMVPN, NAT, MPLS VPN ]
---
DMVPN designs with front-door VRF (VRF used to transport DMVPN data across the WAN network) are extremely common with Phase 2 and Phase 3 DMVPN or Cisco IWAN deployments.

In these designs, a transport (front) VRF is created, and the WAN interfaces are placed in the transport VRF. This VRF has an independent routing table and default route, allowing the DMVPN traffic to use a different default route than the user-generated traffic.
<!--more-->
A typical configuration using a transport VRF is shown in the following figure:

{{<figure src="/kb/InterVRFNat/DMVPN_NAT_FVRF.png" caption="DMVPN remote site using Front VRF">}}

{{<note info>}}
For more information on DMVPN technology and DMVPN designs, watch the [webinars from the DMVPN Trilogy](https://www.ipspace.net/DMVPN_trilogy).
{{</note>}}

If you want to combine the front VRF designs with local Internet exit (and associated Network Address Translation -- NAT), you have to implement inter-VRF NAT. Packets received through the global routing table (user traffic) have to be translated using NAT rules associated with an interface belonging to the transport VRF.

{{<figure src="/kb/InterVRFNat/DMVPN_NAT_Rules.png" caption="NAT rules configured between global routing table and Front VRF">}}

Configuring the NAT rules between the global routing table and transport VRF is not enough. There must be an entry in the global routing table (for example, a default route) that will send the incoming packet toward the Internet-facing interface.

{{<note>}}
The best default route should point to the local Internet uplink for the local Internet exit to work. The simplest design that achieves this requirement is a default-free internal network.
{{</note>}}

With a route pointing to the Internet interface, the incoming packet might get forwarded to the upstream DMVPN tunnel (if the hub router announces a default route) or dropped.

{{<figure src="/kb/InterVRFNat/DMVPN_NAT_Incoming_Packet.png" caption="Packet for an Internet destination is received by the DMVPN spoke router">}}

There are two mechanisms that could be used to create the default route in the global routing table pointing to the Internet-facing interface in the transport VRF:

* Static default route in the global routing table pointing to the interface in the transport table;
* IP prefix export from VRF table into global routing table (available in IOS XE release 3.7S)

{{<figure src="/kb/InterVRFNat/DMVPN_NAT_Default_Route.png" caption="Default route in the global routing table points to a VRF interface">}}

Once the default static route pointing to the Internet interface is present in the global routing table, the incoming packet could be sent toward the Internet interface, creating a NAT translation entry on the way.

{{<figure src="/kb/InterVRFNat/DMVPN_NAT_Outgoing_Packet.png" caption="Packet routed to VRF interface triggers source NAT translation">}}

There's no need to have a static route in the transport VRF to handle the return traffic.

The NAT translation entry created by the outgoing packet contains ingress and egress forwarding table information. When the return packet arrives, its (outside) destination IP address is in the transport VRF and thus routable to the local interface which contains the NAT rules and associated NAT translation table.

When the destination IP address in the return packet is translated using the NAT translation entry that was created by the outgoing packet, the return packet is automatically forwarded using the correct forwarding table.

{{<note warn>}}
Static NAT entries are an obvious exception. Routes toward these destinations would have to be leaked from the global routing table to the transport VRF. While Cisco IOS doesn't have a global-to-VRF route leaking functionality, PBR seems to be a good alternative.
{{</note>}}

{{<figure src="/kb/InterVRFNat/DMVPN_NAT_Return_Packet.png" caption="Return packet is routed to global routing table based on NAT translation entry">}}

{{<note info>}}For more information on VRFs and inter-VRF NAT in Cisco IOS, watch the [Enterprise MPLS/VPN](https://www.ipspace.net/Enterprise_MPLS_VPN_Deployment) webinar.{{</note>}}
