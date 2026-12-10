---
title: Optimizing the Size of the BGP Table
description: "Redundant Internet connectivity without the full BGP table: accept a subset of BGP routes and generate default routes the right way."
sidebar_box: rb
layout: custom
tags: [ BGP ]
bgp_tag: advanced_series
series_weight: 200
---
If you want to implement redundant Internet connectivity with multiple upstream Internet Service Providers, you don't have to accept the entire global (Default-Free) BGP table. You could select a subset of (locally important) BGP routes and use default routes to reach the rest of the Internet.

I described that idea in several blog posts:

{{<series-listing year="sure" tag="basics">}}

Years later (in late 2026), I did a recap of the concepts as an answer to a reader's question:

{{<series-listing tag="recap">}}

One of the most important details in that concept is generating the default route. You should not accept an unconditional default route advertised by your ISP; the ISP might keep advertising it even if their network is broken. For more details, read these blog posts:

{{<series-listing year="sure" tag="default">}}

Finally, you could optimize just the forwarding resources. For example, BGP routes that use the same next hop as the default route do not have to be installed in the forwarding table; an old concept known as *virtual aggregation*

{{<series-listing year="sure" tag="vagg">}}

Alternatively, you could install just the important BGP prefixes  (those with enough traffic) into the BGP table -- the approach taken by David Barroso in his SDN Internet Router project (you'll find further links in the podcast episode pages):

{{<series-listing year="sure" tag="sdn">}}

{{<series-listing notag="sure" title="Posts I Forgot to Classify">}}
