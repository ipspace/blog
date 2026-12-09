---
title: BGP
description: "Border Gateway Protocol (BGP): the Routing Protocol Powering the Internet"
page_title: Border Gateway Protocol (BGP)
minimal_sidebar: true
layout: custom
---
[Border Gateway Protocol](https://en.wikipedia.org/wiki/Border_Gateway_Protocol) (BGP) is the routing protocol powering the global Internet. It was designed to carry a humongous amount of endpoint reachability information (IP prefixes in the global Internet) and provide a rich set of policy mechanisms, not to provide fast convergence or the hop-by-hop optimal path.

Those capabilities made it a perfect fit for VPN services (first MPLS/VPN, later EVPN), and its policy mechanisms enticed very large data center operators to use it instead of an IGP routing protocol in large data center fabrics.

I wrote hundreds of blog posts on BGP. You might want to start with these topics; they will make it easier to find the relevant blog posts:

{{<link-boxes>}}
{{<series-listing title="BGP Essentials" tag="tech_series" include_all="yes" section_only="yes" weight="sure">}}
{{<series-listing title="Using BGP" tag="using_series" include_all="yes" section_only="yes" weight="sure">}}
{{</link-boxes>}}

Other blog posts I wrote include:

{{<series-untagged year="sure" format="2006" notitle="yes" no_related="yes">}}
