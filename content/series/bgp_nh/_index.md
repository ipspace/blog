---
title: BGP Next Hop Processing
description: "Why do we need next hops on BGP routes? How does BGP handle them? Can we trust that information?"
sidebar_box: skip
layout: custom
tags: [ BGP ]
bgp_tag: tech_series
series_weight: 600
---
The BGP next hop is the most important (and often the most misunderstood) attribute of a BGP route: it tells the router where to send the traffic, but BGP has no idea whether the next hop is actually reachable.

### BGP Next Hop Processing

Let's start with the basics: how BGP sets and changes the next hop on IBGP and EBGP sessions, and how you can change that behavior:

{{<series-listing tag="process" year="sure">}}

### Can We Trust BGP Next Hops?

A BGP route is valid even when its next hop is not reachable, and a router considers a next hop reachable as long as it can find it in the routing table. These blog posts explore the consequences:

{{<series-listing tag="trust" year="sure">}}

### Route Reflectors and IGP Interactions

Route reflectors don't change BGP next hops, and IGP metrics to those next hops influence BGP route selection. That combination can result in suboptimal routing or even forwarding loops:

{{<series-listing tag="rr" year="sure">}}

### Implementation Quirks

Some BGP implementations handle next hops (or related configurations) in unexpected ways:

{{<series-listing tag="quirks" year="sure">}}

{{<series-listing notag="sure" title="Posts I Forgot to Classify">}}
