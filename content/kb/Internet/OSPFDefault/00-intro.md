---
kb_section: OSPFDefault
kb_parent: Internet
minimal_sidebar: true
title: The OSPF Default Mysteries
toc_title: Introduction
tags: [ OSPF ]
ospf_tag: default
date: 2008-07-01 08:00:00+0200
alt_section: posts
index: true
url: /kb/Internet/OSPFDefault/
lastmod: 2026-12-19 20:01:00+01:00
---
Default routing should be a simple concept (packets with unknown destinations are forwarded to a router that advertises it has more information), but it becomes surprisingly complex in routing protocols that have multiple layers of default routes. In this article, you'll see how the Open Shortest Path First (OSPF) protocol uses default routes and how various OSPF-generated default routes interact in typical network scenarios.
<!--more-->
{{<note migrated>}}
This article was written in 2008 and republished on ipSpace.net in December 2026.
{{</note>}}

## Sample Network

Throughout the article, we'll work on a sample three-area OSPF network (Figure 1). The core area has three central routers (A2 is used solely for redundancy) and two upstream Internet connections through X1 and X2.

{{<figure src="/kb/Internet/OSPFDefault/Network_Diagram.jpg" caption="Figure 1: Structure of the sample network">}}

Area 11 connects small offices (S1 and S2) to the core. As these sites have no other external connectivity, area 11 is configured as a stub area to minimize the impact of routing changes on its routers and WAN link utilization. Area 22 connects international offices. These could have their own Internet links; therefore, area 22 is configured as a not-so-stubby area (NSSA) to allow the routers within it to advertise their own external routes while still retaining the isolation benefits of a stub area.

{{<note>}}

Figure 1 shows the OSPF router IDs of all routers in the network diagram. Please refer to this diagram whenever analyzing printouts throughout this article.

{{</note>}}
