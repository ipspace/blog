---
bgp-sp_tag: internet
date: 2010-08-31 07:26:00.003000+02:00
series: bgp-sp
tags: [ what went wrong, Internet, BGP ]
title: 'BGP: Time to Grow Up'
url: /2010/08/bgp-time-to-grow-up/
---
If you're in the Service Provider business, this is (hopefully) old news: on Friday, [RIPE decided to experiment with the Internet](https://web.archive.org/web/20100830194355/http://www.merit.edu/mail.archives/nanog/msg11505.html) (archived) causing [routers running IOS-XR to hiccup](https://web.archive.org/web/20110429014138/http://www.cisco.com/en/US/products/products_security_advisory09186a0080b4411f.shtml) (archived). They stopped the experiment in less than half an hour and [only 2% of the Internet was affected according to Renesys analysis](https://web.archive.org/web/20100830151858/http://www.renesys.com/blog/2010/08/house-of-cards.shtml) (archived) (a nice side effect: [Tassos had great fun decoding the offending BGP attribute from hex dumps](https://ccie-in-3-months.blogspot.com/2010/08/decoding-ripe-experiment.html)).

My first gut reaction was "something's doesn't feel right". A BGP bug in IOS-XR affects only 2% of the Internet? Here are some possible conclusions:
<!--more-->
- Most other intermediate routers (IOS and JunOS based, one would assume) decided to silently drop the offending attribute and thus only those IOS XR routers directly peering with RIPE were exposed. Not likely, that would be a direct violation of current BGP standards.
- IOS XR is not widely used (read: not many people have CRS routers). Not likely, at least some very big providers have them.
- Most people don't run BGP on IOS XR and use the high-end boxes only in their IP+MPLS core.
- IOS XR is typically not in the BGP update propagation path. If your core routers are receiving BGP updates solely from the BGP route reflector, there's nobody behind them and nobody would notice the malformed updates (yet another reason to have good network design).

On a more serious note: the experiment has unintentionally exposed another long-term problem we're facing: anyone can obviously attach any garbage to a BGP prefix and cause global memory consumption. The only thing you'd notice is increased BGP memory utilization that would be extremely hard to troubleshoot manually. Cisco IOS and IOS XR have no relevant filtering or scrubbing mechanisms (like they have for BGP communities) that you could use to protect yourself (and JunOS is probably no better).

The first line of defense could be BGP monitoring services like bgpmon.net. They could detect unknown transitive BGP attributes and report all memory-consuming attributes.

However, it's high time we get away from "everyone is a trusted good guy" model BGP uses today and (at least) get a knob in BGP implementations that allows us to drop unknown attributes (today, unknown transitive attributes are silently propagated). Ideally, we would have a route-map/route-policy mechanism that would allow us to match BGP attributes based on their ID and accept BGP routes with select unknown attributes based on the attribute ID and its length.

Last but not least (before someone starts yelling at me): I know the "drop unknown attributes" knob will make all the future extensions to BGP harder to deploy, but the alternative is worse.

**UPDATE (2010-09-01)**: Russell Heilling makes a very good point in his [*Unexpected Consequences* post](https://perlmonkey.blogspot.com/2010/08/unexpected-consequences.html): it would be better to drop IP prefixes with unknown (or oversized) attributes than to silently scrub the attributes. In any case, we need conditions in the route maps/route policies that can match unknown attributes and the size of unknown (or all) attributes of a BGP route; the action to take (drop/permit/scrub) can then be specified in the route map/route policy.
