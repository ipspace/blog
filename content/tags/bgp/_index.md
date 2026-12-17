---
title: BGP
description: "Border Gateway Protocol (BGP): the Routing Protocol Powering the Internet"
page_title: Border Gateway Protocol (BGP)
minimal_sidebar: true
sidebar_box: rb
layout: custom
---
[Border Gateway Protocol](https://en.wikipedia.org/wiki/Border_Gateway_Protocol) (BGP) is the routing protocol powering the global Internet. It was designed to carry a humongous amount of endpoint reachability information (IP prefixes in the global Internet) and provide a rich set of policy mechanisms, not to provide fast convergence or the hop-by-hop optimal path.

Those capabilities made it a perfect fit for VPN services (first MPLS/VPN, later EVPN), and its policy mechanisms enticed very large data center operators to use it instead of an IGP routing protocol in large data center fabrics.

I wrote hundreds of blog posts on BGP. I grouped them into these topics[^CAI]; I hope they will make it easier to find the relevant blog posts[^RL]:

[^CAI]: With copious help from Claude Code. I've wanted to do this for years, but there was no way I would manually classify/tag hundreds of blog posts.

[^RL]: Admittedly, that's a low bar. Anything is easier than scrolling through ~30 pages of random blog post intros.

{{<link-boxes>}}
{{<series-listing title="BGP Essentials" tag="tech_series" include_all="yes" section_only="yes" weight="sure">}}
{{<series-listing title="Using BGP" tag="using_series" include_all="yes" section_only="yes" weight="sure">}}
{{<series-listing title="Hands-On BGP" tag="config_series" include_all="yes" section_only="yes" weight="sure">}}
{{<series-listing title="Advanced Scenarios" tag="advanced_series" include_all="yes" section_only="yes" weight="sure">}}
{{</link-boxes>}}
{{<link-boxes>}}
{{<link-boxes title="Even More BGP" full="yes">}}
* Listen to [podcast episodes about BGP](/series/bgp-podcast/)
* Explore ipSpace.net [Internetworking Technologies](https://www.ipspace.net/Roadmap/Internetworking_Fundamentals) webinars
* Get some hands-on experience with [free open-source BGP labs](https://bgplabs.net/)
* Read the [third-party content I found interesting](/series/bgp-read/)
{{</link-boxes>}}
{{</link-boxes>}}

Finally, a few bits are always destined to become a leftover. Here are my BGP ones:

{{<series-untagged tag="other" format="2006" notitle="yes" no_related="yes">}}
