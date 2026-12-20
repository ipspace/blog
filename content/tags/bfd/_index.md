---
title: BFD
description: "Bidirectional Forwarding Detection (BFD): fast failure detection, BFD with BGP and static routes, BFD over LAG, and interactions with graceful restart and non-stop forwarding."
page_title: Bidirectional Forwarding Detection (BFD)
minimal_sidebar: true
layout: custom
sidebar_box: rb
---
Bidirectional Forwarding Detection (BFD) is a lightweight protocol that detects forwarding path failures between adjacent devices much faster than routing protocol hello messages. 

Routing protocols (OSPF, IS-IS, BGP) and static routes can use BFD to speed up convergence after failures that the devices can't detect on the physical layer.

### {{<plushy confused>}}BFD Basics

What problem is BFD solving, and why do we need it? These blog posts provide some of the answers:

{{<series-listing tag="basics">}}

How do you combine BFD with other technologies to implement fast failure recovery or non-stop forwarding?

{{<series-listing tag="gr">}}

### {{<plushy master>}}BFD Implementation Details

What is the best way to use BFD with BGP? Should you use it on IBGP sessions or just on EBGP ones? What about multihop sessions?

{{<series-listing tag="bgp">}}

Combining BFD with link aggregation (LAG) opens yet another can of worms:

{{<series-listing tag="lag">}}

Finally, using too-short BFD timers might have a few side effects:

{{<series-listing tag="impl">}}

### {{<plushy magic>}}Hands-On Labs

You can practice BFD configuration in these free lab exercises:

* [Use BGP Timers and BFD to Speed Up BGP Convergence](https://bgplabs.net/basic/7-bfd/)
* [Use BFD to Speed Up IS-IS Failure Detection](https://isis.bgplabs.net/feature/8-bfd/)

You can run the lab exercises on your own infrastructure (maybe even on your laptop), or use your browser to access them in GitHub Codespaces.

{{<series-listing title="Other BFD Blog Posts" notag="yes">}}
