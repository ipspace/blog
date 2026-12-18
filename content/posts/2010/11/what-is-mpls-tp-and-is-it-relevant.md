---
date: 2010-11-04 09:35:00+01:00
tags: [ MPLS, WAN ]
title: "What Is MPLS-TP and Is It Relevant?"
url: /2010/11/what-is-mpls-tp-and-is-it-relevant/
rescued: 2026-12-18 08:00:00
---
At the time when I was writing my MPLS books and developing MPLS courses for Cisco, everyone was ecstatically promoting GMPLS (Generalized MPLS) as the next unifying technology of everything, making someone so fed up with the fad that he wrote the [*Electricity over IP* RFC](http://tools.ietf.org/html/rfc3251).

GMPLS got implemented in high-end routers, but never really took off (at least I've never seen or even heard about it). Obviously the transport teams found the idea of routers requesting on-demand lambdas with IP-based protocols too hard to swallow.
<!--more-->
A few years ago, ITU-T tried to reinvent the wheel (and ride on the MPLS brand name) and started the T-MPLS effort. After a while, IETF and ITU-T managed to sort out the paperwork (including plenty of liaison notes) and started a joint MPLS-TP task group and new standardization efforts.

The first MPLS-TP RFCs have already started to appear, and there are [numerous drafts in the pipeline](https://datatracker.ietf.org/wg/mpls/), so it's high time to take a second look at MPLS-TP and figure out what's new and whether it's a useful technology. I tried to do that in the following article, published in 2010.

{{<note update>}}
**2026-12-18:** For whatever reason, I haven't heard much about MPLS-TP or GMLPS in the more than 15 years since I wrote the article.
{{</note>}}

{{<st_rescue year="2010" title="MPLS and MPLS Transport Profile (MPLS-TP): The technology differences">}}

If you were configuring routers in the early 1990s, you remember that they had to support about 10 different internetworking protocols. Most of them have gone the way of the dinosaurs, and almost all data communications now use the Internet Protocol (IP), which significantly reduces cost and complexity.

A decade ago, Multiprotocol Label Switching (MPLS) emerged as another unifying technology. Forwarding most packets at Layer 2, MPLS allowed service providers to build large-scale IP-based networks that supported traffic engineering, connection-oriented packet transport and virtual private networks (VPNs), features that were hard or impossible to implement with native IP. The widespread deployment of MPLS and Carrier Ethernet caused transmission price-per-bit to drop by orders of magnitude and put frame relay and asynchronous transfer mode (ATM) on the endangered technologies list.

Encouraged by the rapid uptake and enormous success of MPLS in the IP world, vendors tried to apply the same principles to transport and optical networks. They tried to unify Synchronous Digital Hierarchy (SDH), [optical transport network](https://www.itu.int/dms_pub/itu-t/oth/0B/04/T0B040000150001PDFE.pdf) (OTN), and dense wave division multiplexing (DWDM), and developed Generic MPLS (GMPLS), which so far has been a failure. The mentality of transport network operators is obviously incompatible with the connectionless, unpredictable, self-adjusting world of IP.

### Standards Groups to Bring Layer 2 Features to MPLS-TP

In 2006, the International Telecommunication Union standardization sector ([ITU-T](https://www.itu.int/ITU-T/)) decided to merge the same architectural principles used in transport network technologies like SDH, SONET and OTN with MPLS. The ITU tried to recycle GMPLS into its own MPLS-like technology called Transport-MPLS (T-MPLS).

Fortunately, the ITU's development efforts were quickly stopped, and the development of [MPLS Transport Profile](https://en.wikipedia.org/wiki/MPLS-TP) (MPLS-TP) continues as a joint [Internet Engineering Task Force (IETF)](https://www.ietf.org/)/ITU effort.

The first result of the joint effort had a [list of 115 requirements](https://tools.ietf.org/html/rfc5654) that identified MPLS-TP-specific requirements in six major areas. Some of these requirements specify the mandatory or recommended use of existing MPLS technologies or components, but many require new functionality and significant reworking of existing MPLS control and management protocols *(see below)*.

Even though MPLS-TP requires significant deviation from the traditional MPLS model and a lot of standardization work, the first requests for comments (RFCs) have just started to emerge. The expected payoffs, which include unified technology, reduced transport network complexity and associated cost reductions, have clearly excited service providers. If successful, MPLS-TP will give service providers unified network management and provisioning, and a single packet switching technology they will be able to use across numerous transport networks, thus reducing the total cost of ownership.

### Breaking Down the Differences Between MPLS and MPLS-TP
When it comes to the major differences between MPLS and MPLS-TP, here's what you need to know.

- **Bidirectional Label Switched Paths (LSPs).** MPLS is based on the traditional IP routing paradigm -- traffic from A to B can flow over different paths than traffic from B to A. But transport networks commonly use bidirectional circuits, and MPLS-TP also mandates the support of bidirectional LSPs (a path through an MPLS network). In addition, MPLS-TP must support point-to-multipoint paths.
- **Management plane LSP setup.** Paths across MPLS networks are set up with control-plane protocols (IP routing protocols or Resource Reservation Protocol (RSVP) for MPLS Traffic Engineering (MPLS-TE). MPLS-TP could use the same path setup mechanisms as MPLS (control plane-based LSP setup) or the traditional transport network approach where the paths are configured from the central network management system (management plane LSP setup).
- **Control plane is not mandatory.** Going a step further, MPLS-TP nodes should be able to work with no control plane, with paths across the network computed solely by the network management system and downloaded into the network elements.
- **Out-of-band management.** MPLS nodes usually use in-band management or at least in-band exchange of control-plane messages. MPLS-TP network elements have to support out-of-band management over a dedicated management network (similar to the way some transport networks are managed today).
- **Total separation of management/control and data plane.** Data forwarding within an MPLS-TP network element must continue even if its management or control plane fails. High-end routers provide similar functionality with non-stop forwarding, but this kind of functionality was never mandatory in traditional MPLS.
- **No IP in the forwarding plane.** MPLS nodes usually run IP on all interfaces because they have to support the in-band exchange of control-plane messages. MPLS-TP network elements must be able to run without IP in the forwarding plane.
- **Explicit support of ring topologies.** Many transport networks use ring topologies to reduce complexity. MPLS-TP thus includes mandatory support for numerous ring-specific mechanisms.

### Summing It Up: The Jury Is Out on MPLS-TP Advantages
Given the attention that MPLS-TP is getting in some service provider environments and the amount of time invested in the standard development process, we will see products based on MPLS-TP in a few years. Whether MPLS-TP is a good idea is another story, however. Some of its features are definitely needed in transport networks (for example, there is currently no IP in the forwarding plane). Some MPLS-TP features are desirable, like bidirectional LSP, but others, like LSP configuration from the network management station, look like someone trying to fit a square peg in a round hole. I've heard comments that once you implement all SONET-like features in Ethernet line cards, Ethernet ports become almost as expensive as SONET ports are. MPLS-TP might face a similar fate, which would defeat the purpose, or at least part of it.
