---
title: BGP Default Routes
bgp_title: Default Routes
description: "Default routes in BGP: originating, advertising, and conditionally generating the BGP default route, and deciding between default routes and the full Internet routing table."
sidebar_box: skip
layout: custom
tags: [ BGP ]
bgp_tag: tech_series
series_weight: 900
---
While every routing protocol handles default routes slightly differently, BGP is a true outlier. Some implementations don't want to redistribute a default route into BGP, and a default route originated with **neighbor default-originate** bypasses the outbound filters. It's also non-trivial to figure out when to advertise the default route to your customers.

These blog posts describe how BGP default routes work, how to generate them responsibly, and when you might want to use them instead of the full Internet routing table:

{{<series-summary>}}
