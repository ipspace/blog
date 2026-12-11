---
title: BGP in Open-Source Routing Software
description: "BGP in open-source routing software: FRRouting, Cumulus Linux, BIRD, OpenBGPD, ExaBGP, GoBGP, and other open-source BGP implementations."
sidebar_box: skip
layout: custom
tags: [ BGP ]
bgp_tag: config_series
series_weight: 450
---
You don't have to buy a router to run BGP. Several high-quality open-source BGP implementations run on any Linux server, virtual machine, or container. Internet exchange points use them as route servers, data center operators run them on servers, and smaller networking vendors build products around them.
<!--more-->
### Why Open-Source Routing Software?

Open-source routing software lets you implement the features you need, run BGP on your servers, or deploy route reflectors and route servers on commodity x86 hardware:

{{<series-listing tag="general" year="sure">}}

### FRRouting

FRRouting (FRR) is the most popular open-source routing suite. It's used in Cumulus Linux, SONiC, VyOS, and numerous other products:

{{<series-listing tag="frr" year="sure">}}

### Cumulus Linux

Cumulus Linux used FRRouting to bring simplified BGP configuration to data center switches:

{{<series-listing tag="cumulus" year="sure">}}

### Other Open-Source BGP Implementations

There are probably a dozen open-source BGP implementations, including BIRD, OpenBGPD, ExaBGP, and GoBGP. We discussed a few of them in the [Software Gone Wild podcast](https://www.ipspace.net/Podcast/Software_Gone_Wild/), and I touched upon a few more in blog posts:

{{<series-listing tag="other" year="sure">}}

{{<series-listing notag="sure" title="Posts I Forgot to Classify">}}
