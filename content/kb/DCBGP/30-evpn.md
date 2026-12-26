---
kb_section: DCBGP
minimal_sidebar: true
title: "BGP in EVPN-Based Data Center Fabrics"
url: /kb/DCBGP/30-evpn/
---
In this section, we’ll focus on running EVPN with VXLAN or MPLS encapsulation within a single data center fabric and not consider the implications of running EVPN between data center fabrics, where a robust implementation would need at least some minimal broadcast domain isolation on the fabric edge.
<!--more-->
{{<note info>}}
Extensive feedback from [Dinesh Dutt](https://www.ipspace.net/Author:Dinesh_Dutt), [Lukas Krattiger](https://www.ipspace.net/Author:Lukas_Krattiger), [Nicola Modena](https://www.ipspace.net/Expert:Nicola_Modena) and [Alexander Grigorenko](https://www.linkedin.com/in/grigorenkoae/) made this section of the document significantly better. Thank you!
{{</note>}}

Similar to MPLS/VPN, EVPN uses an additional BGP address family that can be used with IBGP or EBGP sessions. However, EVPN technology assumes the traditional use of BGP as an endpoint reachability distribution protocol working in combination with an underlying routing protocol:

- BGP next hops advertised in EVPN updates point to an egress Label Switch Router (LSR) or VXLAN Tunnel Endpoint (VTEP);
- Underlying routing protocol computes the best path(s) to BGP next hops;
- A BGP router that changes the BGP next hop in an EVPN update must also perform data plane decapsulation and re-encapsulation.

{{<note warn>}}
Numerous ASICs used in high-speed data center switches cannot perform VXLAN-to-VXLAN forwarding. This functionality is usually known as RIOT -- Routing In and Out of the Tunnels; VXLAN-to-VXLAN bridging requires even more complex setup due to split-horizon rules controlling BUM flooding. You can find the details in the *Using VXLAN and EVPN in Multi-Pod and Multi-Site Fabrics* part of the [*Multi-Pod and Multi-Site Fabrics*](https://my.ipspace.net/bin/list?id=Clos) section of the [Leaf-and-Spine Fabric Architectures](https://www.ipspace.net/Leaf-and-Spine_Fabric_Architectures) webinar.
{{</note>}}

## Overview of Design Options

You can implement an EVPN-based data center fabric using a combination of IGP, IBGP and/or EBGP. Use the following decision tree to decide whether individual options described later in this section might be a good fit for your needs:

- If you decided to use an IGP routing protocol in your data center fabric (see the [introductory part of this document](/kb/DCBGP/) for more details), use IBGP on top of an IGP underlay;
- If you decide to use BGP as the underlay routing protocol, and your chosen vendor provides a robust and easy-to-use implementation of EVPN over EBGP, use an EBGP-only EVPN design;
- If you cannot use an IGP routing protocol in your data center fabric, and your chosen vendor discourages the use of EVPN route servers on spine switches, you might have to use a combination of IBGP-based EVPN on top of EBGP-based underlay routing;
- If your fabric requires an extremely large number of prefixes that cannot be handled by data center switches acting as route reflectors or route servers, you’ll have to use VM-based route reflectors or route servers. IBGP-based EVPN on top of an EBGP-based underlay might be your only option.

{{<note warn>}}
If you’re building an EVPN fabric that might exceed the control-plane capabilities of modern data center switches, you really shouldn’t rely on generic design guidelines like this document. Hire competent data center network architects or get expert help.
{{</note>}}

## EVPN Using IBGP with IGP

The easiest way to build an EVPN-based data center fabric is to:

- Use an IGP (OSPF or IS-IS) as the underlay fabric routing protocol;
- Use IBGP between leaf switches to exchange EVPN updates.

{{<note info>}}
Use the guidelines from the *[BGP as a Data Center Routing Protocol](/kb/DCBGP/10-routing-protocol/)* section to decide whether you need BGP as the underlay fabric routing protocol.
{{</note>}}

{{<figure src="/kb/DCBGP/Simple_IBGP_IGP_Setup.png" caption="Running EVPN over IBGP sessions on IGP-based underlay">}}

In fabrics larger than a few switches, you should deploy BGP route reflectors. Spine switches are usually an acceptable choice assuming their CPU and memory can handle the load. Larger fabrics could use dedicated BGP route reflectors running on bare-metal servers or as virtual machines.

{{<note info>}}
If you use virtual machines as BGP route reflectors, make sure the infrastructure needed to run them (compute, storage, virtual networking, virtualization manager, orchestration system) does not rely on EVPN fabric, or you might end up in a situation where you cannot recover from a fabric failure. For an in-depth discussion of running a network controller as a virtual machine, watch the [*Managing Software-Defined Networks*](https://my.ipspace.net/bin/list?id=SDNMonitor) section of the Monitoring SDN webinar.
{{</note>}}

## EVPN Using EBGP Without an Additional IGP

If you decided to use EBGP as your underlay fabric routing protocol due to a large number of switches in your fabric or some other design criteria, you could run EVPN as an additional address family over existing EBGP sessions.

However, as the spine switches should not be involved in intra-fabric customer traffic forwarding regardless of whether your implementation uses MPLS or VXLAN encapsulation, the BGP next hop in an EVPN update *must not be changed* on the path between egress and ingress switches -- the BGP next hop should always point to the egress fabric edge switch.

{{<figure src="/kb/DCBGP/EVPN_with_EBGP.png" caption="Running EVPN over EBGP: BGP next hop must be preserved">}}

**Conclusion**: if you want to exchange EVPN updates across EBGP sessions within a data center fabric, the EVPN implementation *must* support retaining the original value of BGP next hop on outgoing EBGP updates (similar to Inter-AS Option C in the MPLS/VPN world).

Not all vendors have seamlessly integrated EVPN with EBGP, so you might encounter interesting vendor limitations like:

- EVPN is supported only on IBGP;
- EVPN is supported on EBGP, but the vendor does not support *next-hop-unchanged* on EBGP sessions;
- Configuring EVPN over EBGP involves many more configuration tweaks than configuring EVPN with IBGP.

In these cases, you might be better off using EVPN over IBGP sessions with an IGP as the underlay fabric routing protocol.

{{<note>}}
Several data center switching vendors implemented EVPN on top of their existing BGP codebase, resulting in complex configuration constructs. Greenfield implementations like Free Range Routing (FRR) have significantly simpler configuration mechanisms while still supporting most of the familiar nerd knobs. You’ll find more details in the configuration sections of the [EVPN Technical Deep Dive](https://www.ipspace.net/EVPN_Technical_Deep_Dive) webinar.
{{</note>}}

## IBGP-Based EVPN on Top of EBGP-Based Fabric Routing

Several vendors advocate designs using IBGP between leaf switches on top of intra-fabric EBGP. Some of these designs use the same AS number on all leaves (requiring **allowas-in** configuration on leaf switches); others use **local-as** to pretend the leaf switches are in the same autonomous system as the route reflectors.

These designs are more complex and harder to troubleshoot than simpler IBGP+IGP or EBGP-only designs and should be avoided unless you have a very large fabric (making IGP impractical) or expect a very large number of EVPN prefixes that would exceed the control-plane (CPU/main memory) capability of the spine switches.

{{<figure src="/kb/DCBGP/EVPN_using_IBGP_over_EBGP.png" caption="Running IBGP/EVPN over EBGP/IPv4 is a complex design that should be used only when necessary">}}

## More Information

- The [Leaf-and-Spine Fabric Architectures](https://www.ipspace.net/Clos) webinar gives you plenty of Data Center BGP design guidelines, including an introduction to EVPN. The [EVPN Technical Deep Dive](https://www.ipspace.net/EVPN) webinar covers EVPN in more detail.
- If you need a deeper understanding of data center fabric designs, check out the [Designing and Building Data Center Fabrics](https://www.ipspace.net/FabricDesign) online course.
- A good data center networking engineer or architect understands the networking technologies and design guidelines. A great networking engineer or architect understands the needs and limitations of the whole stack of technologies and architectures, including compute, storage, and network services. You'll get that in the [Building Next-Generation Data Center](https://www.ipspace.net/NextGenDC) online course.
