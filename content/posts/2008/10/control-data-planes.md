---
date: 2008-10-27 07:00:00+01:00
tags: [ networking fundamentals ]
networking-fundamentals_tag: switching
title: Introduction to Control and Data Planes
rescued: 2026-12-20 08:00:00
---
Routers (also known as layer-3 switches) perform two basic functions:

* Forward packets between interfaces (layer-3 switching).
* Exchange reachability information between routers (routing).

{{<note info>}}
* There is no conceptual difference between a [*router*](https://en.wikipedia.org/wiki/Router_(computing)) and a [*layer-3 switch*](https://en.wikipedia.org/wiki/Multilayer_switch#Layer-3_switching). *Layer-3 switching* is a product of [creative vendor marketing](/2011/02/how-did-we-ever-get-into-this-switching/).
* You'll find an updated version of this article in the [Management, Control, and Data Planes in Network Devices and Systems](/2013/08/management-control-and-data-planes-in/) blog post.
{{</note>}}
<!--more-->
{{<ct3_rescue>}}

*Switching* (packet forwarding) is performed in the [*data (forwarding) plane*](https://en.wikipedia.org/wiki/Data_plane). [*Routing*](https://en.wikipedia.org/wiki/Routing) (exchange of routing information) is performed in the [*control plane*](https://en.wikipedia.org/wiki/Control_plane). The information collected with [routing protocols](https://en.wikipedia.org/wiki/Routing_protocol) (for example, OSPF) is used to build *topology databases* (also known as *link state* databases or *routing databases* depending on the terminology of the routing protocol). The routing protocols extract best paths from the protocol-specific data structures and insert them in the *routing table*. The *routing table* might contain recursive information and is thus not suitable for fast packet forwarding. The routers use two mechanisms to speed up packet forwarding:

* They can cache the results of routing table lookup for recently used destinations (*fast switching* in Cisco IOS terminology).
* They can pre-compute the actual forwarding data for every destination and store them in the *forwarding table* that can be directly used by the control plane.

Figure 1 illustrates the relationships between the control and the data planes.

{{<figure src="/2008/10/Control_Data_Plane.png" caption="Figure 1: Control and data planes">}}

### Processing of Inbound Packets

In most router implementations, the data plane receives and processes all inbound packets and selective forwards packets destined for the router (for example, routing protocol updates) or packets that need special processing (for example, IP datagrams with IP options or IP datagrams that have exceeded their TTL) to the control plane.

The control plane might pass outbound packets to the data plane or use its own forwarding mechanisms to determine the outgoing interface and the next-hop router (for example, when using the local policy routing).

Figure 2 shows common packet flow in a router.

{{<figure src="/2008/10/Control_Data_PacketFlow.png" caption="Figure 2: Typical packet flow">}}

### Common Architectures

In devices with distributed (multiple CPU) architecture, the central CPU implements the control plane (most routing protocols are designed to operate on a single control plane node), while the CPUs on linecards implement distributed high-speed data plane.

High-speed layer-3 switches commonly implement data plane with special hardware (for example, [Ternary Content Addressable Memory](https://en.wikipedia.org/wiki/Content-addressable_memory#Ternary_CAMs); TCAM).

Single-CPU devices that perform layer-3 switching in software usually implement the data plane in the interrupt code (high-priority process-independent code in the kernel of the operating system) to minimize the overhead associated with forwarding of individual packet. For example, Cisco IOS implements the Cisco Express Forwarding (CEF) and the fast switching in the interrupt code.

### Further Reading

* [Inside Cisco IOS Software Architecture](https://www.amazon.com/gp/product/1578701813)
* [TCAM on Catalyst switches](/2008/01/tcam-on-catalyst-switches/)
* [Which switching path does an IOS feature use?](/2006/12/which-switching-path-does-ios-feature/)
* [CEF punted packets](/2007/01/cef-punted-packets/)
* [Cisco IOS scheduling parameters](/2008/08/ios-scheduling-parameters/)
* [More CEF-related posts](/tag/cef/)
