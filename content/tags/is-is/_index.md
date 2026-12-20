---
title: IS-IS
description: "IS-IS: hands-on labs, OSI background, flooding, levels and areas, unnumbered interfaces, convergence, and deployment details of the Intermediate System to Intermediate System routing protocol."
page_title: Intermediate System to Intermediate System (IS-IS) Routing Protocol
minimal_sidebar: true
layout: custom
sidebar_box: rb
---
IS-IS is "the other" link-state routing protocol, a cousin of the more familiar [OSPF](/tag/ospf). It was designed to route CLNP as part of the ISO/OSI protocol stack, was extended to carry IPv4 (and later IPv6) routing information, and became the routing protocol of choice in large service provider networks.

### {{<plushy confused>}}IS-IS and the OSI Protocol Stack

IS-IS was designed to route CLNP, and people familiar with IP and OSPF immediately assumed it runs over CLNP. It does not; these blog posts describe how it fits into the OSI protocol stack:

{{<series-listing tag="osi">}}

### {{<plushy master>}}Implementation Details

IS-IS is conceptually simpler than OSPF, but still full of niche details that can trip you. I tried to cover some of them in these blog posts:

{{<series-listing tag="details">}}

IS-IS is not running over CLNP or IPv4, so could work with unnumbered IPv4 interfaces or LLA-only IPv6 interfaces? Of course; most implementations have no problem dealing with multi-access Ethernet segments:

{{<series-listing tag="unnumbered">}}

Like OSPF, IS-IS can be combined with LDP, or use the loop-free alternates (LFA), prefix-independent convergence (PIC), or even unequal-cost multipathing (UCMP):

{{<series-listing tag="mp">}}

I also managed to rescue a few [IS-IS-related articles](/kb/tag/ISIS/) I published on other websites.

### {{<plushy idea>}}Deploying IS-IS

A few deployment hints I collected over the years:

{{<series-listing tag="deploy">}}

Running IS-IS over partially meshed (hub-and-spoke) subnets like Carrier Ethernet E-Tree services is a fun challenge:

{{<series-listing tag="hub" reverse="yes">}}

### {{<plushy magic>}}Hands-On Labs

Want to get hands-on IS-IS experience? I create a series of free open-source [IS-IS labs](https://isis.bgplabs.net/). They use [_netlab_](https://netlab.tools/) to build the lab topologies, and you can run them on your own lab infrastructure or [in your browser using GitHub Codespaces](https://isis.bgplabs.net/4-codespaces/).

### What Others Are Writing About IS-IS

{{<series-listing tag="read">}}

{{<series-listing title="Other IS-IS Blog Posts" notag="yes">}}
