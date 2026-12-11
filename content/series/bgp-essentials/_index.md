---
title: BGP Attributes and Mechanisms
bgp_title: Attributes and Mechanisms
description: "BGP essentials: IBGP sessions, route reflectors, next-hop processing, AS-path prepending, route maps, and advertising prefixes into the Internet."
sidebar_box: skip
layout: custom
tags: [ BGP ]
bgp_tag: tech_series
series_weight: 1000
---
BGP is a simple protocol with a long list of features, configuration knobs, and implementation details. The blog posts on this page cover the basics you need to know before diving into more complex designs.
<!--more-->
### Configuring BGP Sessions

Let's start with a few hints on configuring BGP sessions, advertising your IP prefixes, and using templates to keep the configuration manageable:

{{<series-listing tag="config" year="sure">}}

### Routing Policy

BGP is all about routing policy. You can use default routes, AS-path prepending, BGP communities, and route maps to influence what you advertise and which paths your routers select:

{{<series-listing tag="policy" year="sure">}}

### BGP Attributes and Route Selection

Why do we need some of the more arcane BGP attributes, and how do they influence the BGP route selection process?

{{<series-listing tag="attr" year="sure">}}

### Internal BGP and Route Reflectors

Internal BGP sessions behave differently from external ones: they need a full mesh (or route reflectors), and they don't change the BGP next hop:

{{<series-listing tag="ibgp" year="sure">}}

### Design Considerations

Should you run IBGP or EBGP within your network, and how do you combine BGP with an IGP?

{{<series-listing tag="design" year="sure">}}

### Implementation Details

Every BGP implementation has its own quirks. You'll find blog posts describing the odd behavior of individual platforms in the [BGP Implementation Quirks](/series/bgp-quirks/) series.

{{<series-listing notag="sure" title="Posts I Forgot to Classify">}}
