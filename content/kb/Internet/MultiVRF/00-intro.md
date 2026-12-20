---
kb_section: MultiVRF
kb_parent: Internet
minimal_sidebar: true
title: Implement a VPN with Multi-VRF Functionality
toc_title: Introduction
tags: [ MPLS VPN, NAT ]
date: 2009-09-02 08:00:00+0200
alt_section: posts
index: true
url: /kb/Internet/MultiVRF/
---
Let's assume that you're the Chief Information Officer (CIO) of a large corporation with numerous small sites spread throughout the world. Financial pressures have forced management to outsource non-core services, including physical site security. The security vendor you're using would like to implement video surveillance on the remote sites, and it's your task to provide a transport path between the sites and the gateway located in your data center. The connectivity requirements of the external vendor are displayed in Figure 1.
<!--more-->
{{<figure src="/kb/Internet/MultiVRF/ProblemDefinition.png" caption="Figure 1: Connectivity requirements">}}

{{<note migrated>}}
This article was written in 2009 and republished on ipSpace.net in December 2026.
{{</note>}}

If you've decided to build your network with Cisco routers, you already have all the building blocks you need to implement this project. You could build a fully functional MPLS VPN network (but this would require extensive MPLS VPN and BGP knowledge), or you could add a simple VPN to your existing network with the Multi-VRF functionality available in all Cisco routers (Figure 2).

{{<figure src="/kb/Internet/MultiVRF/ProblemDefinitionVPN.png" caption="Figure 2: VPN is used to transport video data across the enterprise network">}}

{{<note>}}

The Multi-VRF design does not scale if you have to add numerous VPNs to your network. In this case, it's easier to convert your core network into a full-blown MPLS VPN network.

{{</note>}}

## Case Study Description

Throughout this article, we'll use a simple non-redundant network with a single remote site. The remote site and the core router are connected with a point-to-point link; the gateway to the external vendor (the *CGW* router in Figure 3) is connected to the data center LAN. The physical connectivity of the sample network and its IP addressing are shown in Figure 3.

{{<figure src="/kb/Internet/MultiVRF/CaseStudyAddressing.png" caption="Figure 3: Case study topology and addressing">}}
