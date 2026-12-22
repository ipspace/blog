---
bgp-essentials_tag: policy
date: 2012-10-31 06:52:00+01:00
series: bgp-essentials
tags: [ Internet, BGP ]
title: Setting NO-EXPORT BGP Community
url: /2012/10/setting-no-export-bgp-community/
---
A reader of my blog [experienced problems setting *no-export* BGP community](/2011/10/bgp-and-route-maps/#c2840746556571289253). Here's a quick how-to guide (if you're new to BGP, you might want to read [BGP Communities](/2008/02/bgp-essentials-bgp-communities/) and [BGP and route maps](/2011/10/bgp-and-route-maps/) posts first).
<!--more-->
The *no-export* BGP community is defined in [RFC 1997](https://tools.ietf.org/html/rfc1997): "*All routes received carrying a* *\[BGP\]* *communities attribute* *containing this value MUST NOT be advertised outside a BGP* *confederation boundary*" (i.e. outside our own AS, or across regular EBGP sessions).

If you want to use the *no-export* community to ensure some of your prefixes are never announced to routers outside of your AS, then the router originating the prefix should set the community with a **network route-map** or **redistribute route-map** BGP router configuration command. This design is commonly used in [large ISP networks that propagate provider aggregatable customer prefixes in BGP](https://my.ipspace.net/bin/get?watch=yes&id=D1%20Large%20Scale%20Network%20Design%20Guidelines.mp4).

If you want to use the *no-export* community to prevent the upstream AS (your ISP) from propagating a BGP prefix to the rest of the Internet (example: [advertising two /25s for traffic engineering purposes](/2012/10/is-layer-3-dci-safe/)), then you MUST NOT set the community with the **network** or **redistribute** command -- the default filters applied to every EBGP session would never allow such a prefix to be propagated to EBGP peers.

In this case, you MUST attach the *no-export* community to the BGP prefixes you're advertising with a **neighbor route-map** command (or **neighbor default-originate route-map** command -- see the comment by Jose Jara) because the route map attached to a BGP neighbor gets executed (and the *no-export* community attached to BGP prefixes) after the default filters have already been applied.
