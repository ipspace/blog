---
kb_section: FastBGP
kb_parent: Internet
minimal_sidebar: true
title: Designing Fast Converging BGP Networks
toc_title: Introduction
tags: [ BGP ]
series: bgp-config
bgp-config_tag: session
date: 2008-03-01 08:00:00+0100
alt_section: posts
index: true
url: /kb/Internet/FastBGP/
---
Border Gateway Protocol (BGP) was always considered a ginormous routing protocol: huge, complex, hard to understand and configure, and very slow to converge. When Cisco decided to use it to implement layer-3 Virtual Private Networks (VPNs) due to its enormous route-carrying capabilities, the slow convergence that did not bother us when we were implementing the Internet with BGP all of a sudden became a liability.

Initially we were told to tweak numerous BGP parameters in Cisco IOS, but finally the Cisco engineers decided to fix the BGP code, resulting in a routing protocol with decent convergence times (assuming you configure it properly). In this article, you'll see how you can optimize BGP convergence in your network without overloading the routers running it.
<!--more-->
{{<note migrated>}}
This article was written in 2008 and republished on ipSpace.net in December 2026.
{{</note>}}

## BGP Convergence Components

BGP is a distance-vector[^PV] routing protocol designed to perform well in environments with a huge number of routes (today there are almost 250,000 routes in the global Internet, and the number is rising). The convergence times were not considered important in initial BGP implementations and were commonly sacrificed to reduce the CPU utilization BGP imposed on the router[^CPU].

[^PV]: OK, path vector for the pedants

[^CPU]: The CPU utilization is less important on today's high-end platforms with dedicated control and data (forwarding) planes, as BGP uses only the control-plane CPU.

To understand the reasons for BGP's slow convergence, let's analyze a typical scenario, where a router loses its BGP neighbor:

* Even though the IP routing table might indicate the neighbor is no longer reachable, BGP will not trigger the convergence process until the TCP session with the neighbor times out or the BGP session holddown timer expires (the default value is 3 minutes) or TCP disconnects the session due to TCP acknowledgment timeouts.
* BGP limits the generation of outbound advertisements to its neighbors. By default, it sends the updates to the routers in the same autonomous system every five seconds, and the external peers are notified only every 30 seconds.
* BGP relies on another interior routing protocol (IGP) to calculate the best paths across your network. However, if the BGP neighbor is lost and IGP reports a change in the next-hop reachability, BGP might not react for a long time. For decades, the Cisco IOS implementation of BGP verified the presence of the BGP next-hop every 60 seconds.

This article addresses the neighbor loss detection issues, as you can solve the majority of BGP convergence problems by reducing the time it takes a BGP router to detect that its BGP peer has disappeared. In a follow-up article, I'll describe the next-hop-related improvements and other tuning mechanisms implemented in Cisco IOS.
