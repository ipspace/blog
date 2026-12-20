---
kb_section: MultiVRF
minimal_sidebar: true
pre_scroll: true
title: Multi-VRF Design
date: 2009-09-02 08:00:00+0200
---
The Multi-VRF functionality allows you to implement multiple independent routing tables on a single physical router without full-blown MPLS VPN functionality. Each VRF (or the global IP routing table) has its own set of associated interfaces and routing processes. In our scenario, the *video* VRF on a remote site needs a LAN interface (where the camera will be connected) and an uplink (see Figure 4).

{{<figure src="/kb/Internet/MultiVRF/GlobalVRFInterfaces.png" caption="Figure 4: Global and VRF interfaces on the Site router">}}

The LAN interface on the remote site could be a dedicated router interface (more expensive, but ideal from a security perspective) or a VLAN connected to the router through an existing switch. The uplink interface has to reuse the existing infrastructure of the enterprise network. Unless you're running a private Layer-2 WAN (for example, using a multi-VLAN Carrier Ethernet service), you'll be forced to use IP-over-IP tunneling; the IP packets routed in the *video* VRF will be encapsulated in an IP header that will allow them to traverse the enterprise network. You can use simple Generic Routing Encapsulation (GRE) tunnels (as shown in Figure 5) or multipoint tunnels using the Dynamic Multipoint Virtual Private Network (DMVPN) technology.

{{<figure src="/kb/Internet/MultiVRF/LogicalVRFInterfaces.png" caption="Figure 5: Physical and logical interfaces on the remote site">}}

On the central site, it's best to terminate the GRE tunnels on a dedicated set of devices (a non-redundant solution is displayed in Figure 6). This design provides better security (core devices are not exposed to raw IP packets traversing the VPN) and clear isolation between the IP transport in the enterprise network and the transport of VPN packets belonging to an external organization.

{{<figure src="/kb/Internet/MultiVRF/TunnelTermination.png" caption="Figure 6: GRE tunnel termination on the central site">}}

After you've created the VPN transport interfaces, you have to propagate the IP routing information across the VPN. To simplify our scenario, we'll use static routes across GRE tunnels. If you decide to implement DMVPN tunnels, you should use a dynamic routing protocol in the VPN.

{{<note>}}

The case study uses a non-redundant design to simplify the description of the architecture. Readers familiar with high-availability IPSec or GRE designs will easily extend the architecture to redundant scenarios.

{{</note>}}
