---
title: Using BGP as an SDN Tool
bgp_title: BGP-Based SDN
description: "Using BGP as a network programmability (SDN) tool: BGP-based SDN controllers, exception routing, real-life BGP-based SDN solutions, and programmable BGP implementations."
sidebar_box: skip
layout: custom
tags: [ BGP ]
bgp_tag: advanced_series
series_weight: 100
---
You don't need OpenFlow (or any other new protocol) to program your network. Every decent router or switch supports BGP; it can carry rich policy information (thanks to its attributes), and you can use the FlowSpec address family to insert or modify forwarding entries. No wonder many scalable real-life SDN solutions use BGP to change a network's forwarding behavior.
<!--more-->
### BGP-Based SDN Concepts

Why would you use BGP to program the network, and how could you build a BGP-based SDN controller?

{{<series-listing tag="ideas" year="sure">}}

### Real-Life BGP-Based SDN Solutions

{{<series-listing tag="solutions" year="sure">}}

### Programmable BGP

Extending BGP implementations with new functionality, or using BGP FlowSpec to steer the traffic:

{{<series-listing tag="programmable" year="sure">}}

You'll find more BGP-based SDN solutions in the [SDN Use Cases](https://www.ipspace.net/SDN_Use_Cases) webinar.

{{<series-listing notag="sure" title="Posts I Forgot to Classify">}}
