---
kb_section: BFD
kb_parent: Internet
minimal_sidebar: true
title: Improve the Network Convergence with BFD
toc_title: Introduction
tags: [ IP routing, BFD ]
date: 2008-11-07 07:17:00+0100
alt_section: posts
index: true
url: /kb/Internet/BFD/
bfd_tag: basics
---
A few years ago, we measured network convergence times in seconds, and aimed to establish an alternate path across the network following a link or node failure within a few seconds. Ten seconds was a sensible number that wouldn't upset users (assuming that the failures weren't too common) and definitely wouldn't break TCP sessions. (The DLSw local termination would take care of the leftovers of the SNA networks.) The only environments aiming at sub-second convergence times were real-time mission-critical applications, from industrial control to battlefield communications.
<!--more-->
The introduction of Voice over IP (VoIP) into the data networks changed the rules completely; the human ear tends to be upset by even a sub-second loss of signal. While the quality-of-service requirements of VoIP deployment are usually well understood (and often implemented quite successfully), the convergence aspects are often forgotten -- that is, until the first major failure, when even the proverbial phone doesn't ring any more.

Until recently, we've had to struggle with a patchwork of (frequently proprietary) kludges implemented on top of unreliable data-link layers (for example, frame relay end-to-end keepalives) and routing protocol "solutions" that offered only shortened *hello* timers. Fortunately, after struggling for more than 25 years with the deficiencies of Layer 2 signaling, major router vendors introduced an interoperable standard protocol aimed exclusively at detecting two-way communication with the next-hop router: [Bidirectional Forwarding Detection (BFD)](https://www.ietf.org/html.charters/bfd-charter.html).

{{<note migrated>}}
This article was written in 2008 and republished on ipSpace.net in December 2026.
{{</note>}}

## Introduction to BFD

The Bidirectional Forwarding Detection (BFD) protocol has a single, well-defined goal: "\[P\]rovide low-overhead, short-duration detection of failures in the path between adjacent forwarding engines, including the interfaces, data links and (to the extent possible) the forwarding engines themselves" (source: [RFC 5880: Bidirectional Forwarding Detection (BFD)](https://www.rfc-editor.org/info/rfc5880/)).

{{<note>}}
Forwarding engines are commonly known as *routers*. The distinction between a router and a forwarding engine is significant only in distributed architectures with physically separate control and forwarding plane; for example, the Gigabit Switch Router (GSR).
{{</note>}}

The BFD protocol is very similar to the *hello* mechanisms used in the majority of the routing protocols, with a few significant differences:

* BFD tests bidirectional communication. (The EIGRP *hello* protocol can have problems with unidirectional links.)
* BFD packets are small (24 bytes on top of the UDP+IP header) and focused exclusively on path-failure detection. (Routing protocol *hello* packets perform a number of additional duties.)
* In routers with a distributed architecture, BFD packets can be processed on interface modules (see Figure 1), whereas routing protocol *hello* packets are always processed by the control plane (main CPU).

{{<figure src="/kb/Internet/BFD/DistributedBFD.png" caption="Figure 1: Distributed platforms run BFD on the line cards">}}

{{<note>}}
Due to the low overhead, it's common to use BFD timers in the milliseconds range. (The minimum value accepted by Cisco IOS is 50 milliseconds.)
{{</note>}}

BFD can rely on control packets (similar to the *hello* packets used by the routing protocols), or use echo packets (IP packets addressed to the router itself but sent to the Layer 2 address of the next-hop node, as shown in Figure 2) in parallel with control packets. The echo packets thoroughly test the complete bidirectional forwarding path between adjacent routers, as they have to be transmitted by the originating router, propagated to the adjacent router, received by its interface logic, switched by its forwarding engine and sent back to the originator (similar to the way in which [GRE keepalives](/2007/10/gre-tunnel-keepalives/) work).

For example, when R1 sends a BFD echo packet in Figure 2, it sets the destination IP address in the packet to its own interface IP address and the MAC address in the Layer 2 frame header to the neighbor's (R2) MAC address. When R2 receives the packet, it performs a Layer 3 lookup and sends the packet toward its final destination (back to R1).

{{<figure src="/kb/Internet/BFD/BFDEcho.png" caption="Figure 2: BFD echo mode">}}

The BFD protocol has no inherent discovery mechanisms to detect adjacent BFD nodes; it's designed solely as an agent for other applications requiring fast failure-detection. Whenever a routing protocol (or any other application) configured to use BFD detects a new neighbor, it requests availability tracking from the BFD module, as shown in Figure 3. After the BFD session is established with the new neighbor, BFD signals adjacent node failure to the routing protocol, significantly reducing failure-detection time.

{{<figure src="/kb/Internet/BFD/BFDRegistration.png" caption="Figure 3: OSPF registers its neighbors with BFD">}}
