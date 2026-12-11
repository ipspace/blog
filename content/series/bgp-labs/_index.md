---
title: BGP Labs
description: "Hands-on BGP labs: free open-source lab exercises covering BGP sessions, IBGP, routing policies, load balancing, and BGP challenges, plus building your own BGP labs with netlab."
sidebar_box: skip
layout: custom
tags: [ BGP ]
bgp_tag: config_series
series_weight: 900
---
You can't master complex technologies (including BGP) in theory; you have to touch them, configure them, break them, and fix them. Fortunately, that's easy in the brave new world of virtual routers and open-source routing software, but a bit of scaffolding and guidance never hurts.

That's why I started the free open-source [BGP Labs](https://bgplabs.net/) project in 2023. The labs use [netlab](https://netlab.tools/) to set up the lab topology and configure everything apart from the feature you're practicing; you can run them on your laptop or in GitHub Codespaces.

### The BGP Labs Project

This is how the project started, where you can run the resulting labs, and how the system helps you check your work.

{{<series-listing tag="project" year="sure">}}

This is how you can get the most out of the project:

{{<series-listing tag="hints" year="sure">}}

The results: over 50 lab exercises covering:

- [Simple BGP Deployments](https://bgplabs.net/basic/#simple)
- [Protecting BGP Sessions](https://bgplabs.net/basic/#protect)
- [Running BGP in Larger Networks](https://bgplabs.net/basic/#ibgp)
- [BGP AS Number and AS Path Manipulations](https://bgplabs.net/basic/#aspath)
- [BGP Load Balancing](https://bgplabs.net/basic/#lb)
- [Filtering BGP Updates](https://bgplabs.net/policy/#filter)
- [Adjusting Outgoing (Egress) Traffic Flow](https://bgplabs.net/policy/#egress)
- [Influencing Incoming (Ingress) Traffic Flow](https://bgplabs.net/policy/#ingress)

Need a challenge? How about:

- [Advanced BGP Session Topics](https://bgplabs.net/basic/#advanced)
- [More Complex Routing Policies](https://bgplabs.net/policy/#complex)
- [Challenge Labs](https://bgplabs.net/#challenge-labs)

### Build Your Own BGP Lab

Want to explore a BGP feature that's not covered by the BGP Labs? Build your own lab with _netlab_:

{{<series-listing tag="diy" year="sure">}}

<style>
.post__content h4 { font-size: 100%; font-weight: 600; }
</style>

### Individual Lab Exercises

While writing the BGP lab exercises, I sometimes wrote blog posts explaining why you might find them useful. Here they are:

#### BGP Session Parameters

{{<series-listing tag="basic" year="sure">}}

#### Build Larger Networks with IBGP

{{<series-listing tag="ibgp" year="sure">}}

#### Routing Policies

{{<series-listing tag="policy" year="sure">}}

#### BGP Sessions and AS Numbers

{{<series-listing tag="session" year="sure">}}

#### Load Balancing

{{<series-listing tag="lb" year="sure">}}

#### BGP Challenges

{{<series-listing tag="challenge" year="sure">}}

{{<series-listing notag="sure" title="Posts I Forgot to Classify">}}
