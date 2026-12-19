---
kb_section: GracefulShutdown
kb_parent: Internet
minimal_sidebar: true
title: OSPF Graceful Shutdown
toc_title: Introduction
tags: [ OSPF ]
ospf_tag: details
date: 2007-12-01 08:00:00+0100
alt_section: posts
index: true
url: /kb/Internet/GracefulShutdown/
---
The five nines (99.999% availability of a service) is the holy grail of many Chief Information Officers (CIOs), sometimes having a direct impact on their bonus structure. What the five nines translate to in real life is the [average monthly downtime of about 25 seconds](https://en.wikipedia.org/wiki/Myth_of_the_nines), which is extremely hard to reach even in a fully redundant architecture.

It's quite a challenge to fine-tune your network to reroute around link and node failures in seconds if you want to keep the overall downtime to a minimum. The scheduled router outages (upgrades, hardware maintenance), while necessary, are only an additional burden, further reducing the safety margin you have.

In this article, you'll see how you can use the stub router advertisement functionality built into the OSPF (Open Shortest Path First) routing protocol to implement graceful shutdown and reduce the network downtime caused by scheduled router outages.
<!--more-->
{{<note migrated>}}
This article was written in 2007 and republished on ipSpace.net in December 2026.
{{</note>}}

## Graceful Shutdown Principles

The traditional approach to detecting a router being shut down is hostile to high-availability goals:

* Some routing protocols (most notably, OSPF and IS-IS) have no mechanisms to inform the neighbors that a router is going to be shut down.
* The only means of detecting a reloading neighbor device is through the absence of hello packets, which can take seconds (unless you use [Bidirectional Forwarding Detection](https://www.ietf.org/html.charters/bfd-charter.html) protocol).
* Until a neighbor loss is detected, packets are forwarded to it, resulting in packet loss.
* The network re-convergence can start only after the node failure has been detected, further increasing the downtime.

The graceful shutdown functionality is trying to address all these issues by announcing that a router is about to disappear from the network:

1. The router about to be shut down starts advertising its links with a maximum cost.
2. The change in link cost starts a network convergence process. If there are alternate paths, the traffic will be rerouted around the device that is about to be shut down.
3. Throughout the convergence period, the routing and forwarding tables on the router about to be removed from the network are intact, allowing it to properly forward any traffic still sent to it.
4. After the network convergence is complete, you can safely remove the router from the network.

{{<note update>}}
**2026-12-19**: Several vendors have implemented graceful shutdown functionality for OSPF, IS-IS, and BGP. Some of them call it *maintenance mode* and have dedicated CLI commands to enable it and exit from it.
{{</note>}}
