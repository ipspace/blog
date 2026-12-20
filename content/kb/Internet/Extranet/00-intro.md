---
kb_section: Extranet
kb_parent: Internet
minimal_sidebar: true
title: Flexible Extranet Implementation
toc_title: Introduction
tags: [ MPLS VPN, NAT ]
date: 2009-01-07 06:38:00+0100
alt_section: posts
index: true
url: /kb/Internet/Extranet/
---
I've seen numerous extranets in my professional life, ranging from a system used by a central bank to gather information from commercial banks to a network of car dealers sponsored by the manufacturer. In most cases, the organizer of the extranet forced tough IP addressing decisions on the participants: each site got a fixed IP address range that was statically routed within the extranet.

It was assumed that each participant would install a few workstations on a dedicated LAN segment and work from there (Figure 1).
<!--more-->
{{<figure src="/kb/Internet/Extranet/SimpleClassicExtranet.png" caption="Figure 1: Classic centralized extranet approach">}}

{{<note migrated>}}
This article was written in 2009 and republished on ipSpace.net in December 2026.
{{</note>}}

As you might imagine, life is never so easy, and most of the participants in complex extranets had to use multiple solutions. A commercial bank might need to exchange data with the central bank, the stock exchange (supporting its brokerage division), financial clearinghouses, information services (Reuters) and numerous other sources. All these applications usually have to be accessible from the employee's desk, not from a dedicated workstation.

The results were in most cases spaghetti-like constructions of complex Network Address Translation (NAT) rules, sometimes implemented on multiple NAT devices (see Figure 2) due to routing problems caused by the extranet providers (some of them assumed that they could use default routing from the "dedicated workstations" to the core of their network).

{{<figure src="/kb/Internet/Extranet/ExtranetCustomerPerspective.png" caption="Figure 2: Managing multiple extranets: participant's perspective">}}

A production-grade solution to this mess (MPLS VPN) has existed for several years, but is rarely used since network engineers believe it's usable purely in the service provider world. This article describes how you can use the MPLS VPN technology to create flexible extranets that are easily integrated with the existing networks of external partners.

## Case Study Description

Throughout the article, we'll use a simple non-redundant extranet implementation, linking multiple large enterprise networks with a provider of extranet services (Figure 3). The extranet services are offered on a single server with the private IP address 10.17.3.2. This IP address is mapped to the "public" IP address 192.168.0.1 to ensure that all extranet participants can access the server regardless of their internal IP addressing scheme.

{{<figure src="/kb/Internet/Extranet/ExtranetCaseStudy.png" caption="Figure 3: Case study topology and addressing">}}

The extranet should allow simple integration of participants with no extra action (apart from provisioning a link to the extranet router) required on the part of the participants. The extranet router (*exCore* router in Figure 3) should support either static routing or a dynamic routing protocol with each participant's network.

{{<note>}}

The case study uses a non-redundant design to simplify the description of the architecture. Readers familiar with NAT and the MPLS VPN technology will easily extend the architecture to redundant scenarios.

{{</note>}}
