---
kb_section: LoadBalancing
kb_parent: Internet
minimal_sidebar: true
title: "Perfect Load-Balancing: How Close Can You Get?"
toc_title: Introduction
tags: [ MPLS, traffic engineering, load balancing ]
date: 2006-11-01 08:00:00+0100
alt_section: posts
index: true
url: /kb/Internet/LoadBalancing/
---
Have you ever considered how much we're missing in our lives just because we've always been trained (not to say indoctrinated) to respect the rules and guidelines? For example, how many solutions and useful implementations of available networking tools and technologies have we missed just because we strictly followed the manuals and were unable to think out-of-the box? In fact, what's the difference between a proper use of a tool or available technology from an improper one? What separates a creative engineer from an average implementer? Standards? Best practices? Actually, no-one can really say. But still, it's something that limits us in our thinking and creativity.
<!--more-->
Do you need an example? Multi-protocol Label Switching (MPLS) is considered by most enterprise-focused network engineers to be a technology that is only useful in a Service Provider environment. No doubt that's the main focus of MPLS. But did you know you can deploy it to solve some of the challenging problems of today's enterprise networks? In this article, you'll see how you can deploy MPLS Traffic Engineering (MPLS-TE) in your enterprise network to achieve optimal load-balancing in a highly redundant setup.

{{<note migrated>}}
This article was written in 2006 and republished on ipSpace.net in December 2026.
{{</note>}}

## Overview

Load-balancing is one of those topics that we all mastered a long time ago ... or so we like to think, until the users come to us with impossible requirements. A common cause for our headaches is designs where the customers expect perfect load-balancing between two Local Area Networks (LANs) connected in a fully redundant setup similar to one in Figure 1. The task would be simple if the end devices were able to load-balance their traffic between the attached routers. Unfortunately, not many IP hosts support dynamic routing protocols (or have them properly configured); usually they send the outbound traffic to a *default gateway* (a single IP address).

{{<figure src="/kb/Internet/LoadBalancing/LoadSharing01.jpg" caption="Figure 1: LAN-to-LAN load-balancing in redundant setup">}}

Ages ago, Cisco recommended a kludge: configuring multiple HSRP groups (MHSRP) on the same LAN interface to achieve at least a minimum amount of load-balancing (provided the default gateways on the end hosts were configured correctly). With the implementation of Gateway Load-Balancing Protocol (GLBP), LAN-to-LAN load-balancing became more predictable and easier to implement. However, both MHSRP and GLBP implement load-balancing based on source IP hosts; all sessions from the same IP host (or server) use the same WAN link. While this approach provides good link utilization in environments with a large number of clients and servers, it fails completely in cases where a small group of IP hosts (or even a single session between two IP hosts) should utilize all the available WAN bandwidth (see Figure 2 for a sample server-to-server replication scenario).

{{<figure src="/kb/Internet/LoadBalancing/LoadSharing02.jpg" caption="Figure 2: Server-to-server replication">}}
