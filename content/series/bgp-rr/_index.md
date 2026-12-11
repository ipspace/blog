---
title: BGP Route Reflectors
bgp_title: Route Reflectors
description: "BGP route reflectors: why we need them, how they work, how they impact network design, and how to get optimal paths in networks using them."
sidebar_box: skip
layout: custom
tags: [ BGP ]
bgp_tag: tech_series
series_weight: 800
---
Originally, IBGP needed a full mesh of BGP sessions (details [below](#basics)). Route reflectors relax that requirement at the cost of reduced path visibility, potential suboptimal routing, and a few interesting gotchas.
<!--more-->
### Route Reflector Basics {#basics}

Why do we need IBGP full mesh, how do route reflectors work, and what are the common route reflector myths?

{{<series-listing tag="basics" year="sure">}}

### Network Design with Route Reflectors

Route reflectors aren't just a configuration trick; they affect routing in your network. These blog posts describe the design challenges and alternatives:

{{<series-listing tag="design" year="sure">}}

### Optimal Paths in Networks with Route Reflectors

A route reflector advertises only its best path to its clients. You can use BGP additional paths (AddPath) or optimal route reflection (ORR) to give the clients more information:

{{<series-listing tag="paths" year="sure">}}

### Implementation Details

Route reflector behavior and configuration on individual platforms:

{{<series-listing tag="quirks" year="sure">}}

### Hands-on

Want to try out route reflectors, dynamic BGP peers, or BGP additional paths? Use these lab exercises:

{{<series-listing tag="labs" year="sure">}}

{{<series-listing notag="sure" title="Posts I Forgot to Classify">}}
