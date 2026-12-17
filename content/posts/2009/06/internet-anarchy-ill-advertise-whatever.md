---
bgp-security_tag: incidents
date: 2009-06-25 06:41:00.001000+02:00
series: bgp-security
tags: [ what went wrong, Internet, BGP ]
title: 'Internet Anarchy: I’ll Advertise Whatever I Like'
url: /2009/06/internet-anarchy-ill-advertise-whatever/
---
We all know that the global BGP table is exploding (see the [*Active BGP entries*](https://bgp.potaroo.net/as1221/bgp-active.html) graph) and that it will eventually reach a point where the router manufacturers will not be able to cope with it via constant memory/ASIC upgrades (Note: a layer-3 switch is just a fancy marketing name for a router). The engineering community is struggling with new protocol ideas (for example, [LISP](https://web.archive.org/web/20090611104657/http://www.lisp4.net/) (archived)) that would reduce the burden on the core Internet routers, but did you know that we could reduce the overall BGP/FIB memory consumption by over 35% (rolling back the clock by two and a half years) if only the Internet Service Providers would get their act together.
<!--more-->
Take a look at the [weekly CIDR report](https://www.cidr-report.org/as2.0/) (archived by WebCite on June 22{{<sup>}}nd{{</sup>}}), more specifically into its [Aggregation summary](https://www.cidr-report.org/as2.0/) section. The BGP table size could be reduced by over 35% if the ISPs would stop announcing superfluous more specific prefixes (as the report heading says, the algorithm checks for an exact match in AS path, so people using deaggregation for traffic engineering purposes are not even included in this table). You can also take a look at the worst offenders and form your own opinions. These organizations increase the cost of doing business for everyone on the Internet.

Why is this behavior tolerated? It's very simple: advertising a prefix with BGP (and affecting everyone else on the globe) costs you nothing. There is no direct business benefit gained by reducing the number of your BGP entries (and who cares about other people's costs anyway) and [you don't need an Internet driver's license](https://web.archive.org/web/20090220101634/http://www.renesys.com/blog/2009/02/the-flap-heard-around-the-worl.shtml) (archived) (there's also no BGP police, although it would be badly needed).

Fortunately, there are some people who got their act together. The leader in the week of June 15{{<sup>}}th{{</sup>}} was JamboNet (AS report archived by Webcite on June 22{{<sup>}}nd{{</sup>}}) that went from 42 prefixes to 7 prefixes.

What can you do to help? Advertise the prefixes assigned to you by Internet Registry, not more specific ones. Check your BGP table and clean it. Don't use more specific prefixes solely for primary/backup uplink selection.
