---
title: BGP Configuration Hints
bgp_title: Configuration Hints
description: "BGP configuration hints: configuring BGP sessions, AS numbers, route origination, routing policies, and load balancing, and displaying BGP information on Cisco IOS, Arista EOS, and other platforms."
sidebar_box: skip
layout: custom
tags: [ BGP ]
bgp_tag: config_series
series_weight: 400
---
Knowing how BGP works is one thing; getting a network device to do what you want is another. Over the years, I wrote dozens of blog posts focused on configuring BGP features, mostly on Cisco IOS[^IOSH], and later on Arista EOS and other platforms.

[^IOSH]: One of these days, I have to write a "_how this blog got started_" post for the newcomers.

<!--more-->
### BGP Sessions

Configuring BGP sessions is trivial; all you need is a **neighbor** router configuration command (described in a gazillion places and well-explained by your favorite AI companion). These blog posts deal with more interesting aspects of BGP sessions:
{{<series-listing tag="session" year="sure">}}

### AS Numbers

A few hints on tweaking the AS path parameter. For more details, explore the [BGP AS Number and AS Path Manipulations](https://bgplabs.net/basic/#aspath) hands-on lab exercises.

{{<series-listing tag="asn" year="sure">}}

### Route Origination

BGP does not originate a prefix unless you either redistribute it into BGP or list it with a **network** statement (or an equivalent policy construct). These blog posts describe a few interesting edge cases; you'll find more in the [Simple BGP Deployments](https://bgplabs.net/basic/#simple) lab exercises.

{{<series-listing tag="origin" year="sure">}}

### Routing Policies and Filters

BGP routing policies are a never-ending saga including prefix filters, AS-path filters, route maps, and BGP communities:

{{<series-listing tag="policy" year="sure">}}

### Load Balancing

Before BGP implementations got decent load balancing mechanisms (more about those in the [BGP Load Balancing](https://bgplabs.net/basic/#lb) lab exercises), we had to use weird tricks like running an EBGP session between loopbacks advertised over multiple equal-cost paths:

{{<series-listing tag="lb" year="sure">}}

### Displaying BGP Information

A few show commands and CLI extensions I found useful in the past:

{{<series-listing tag="show" year="sure">}}

### Automating BGP Configuration

Generating BGP configurations from a data model and using the data collected from BGP routers:

{{<series-listing tag="automation" year="sure">}}

### Other Configuration Hints

{{<series-listing tag="other" year="sure">}}

{{<series-listing notag="sure" title="Posts I Forgot to Classify">}}
