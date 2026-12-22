---
date: 2013-11-18T07:24:00.000+01:00
tags: [ SDN, service providers, IP routing ]
title: 'Deutsche Telekom TeraStream: Designed for Simplicity'
url: /2013/11/deutsche-telekom-terastream-designed/
---
Almost a year ago rumors started circulating about a Deutsche Telekom pilot network utilizing some crazy new optic technology. In spring I'd heard about them using NFV and [Tail-f NCS](/2013/05/tail-f-network-control-system-first/) for service provisioning ... but it took a few more months till we got the first glimpses into their architecture.

**TL&DR summary:** Good design always beats bleeding-edge technologies
<!--more-->
### Business Drivers

Deutsche Telekom realized (early enough) that they would start making losses on every single service they offer unless they drastically reduced their costs and simplified service provisioning.

We've heard similar arguments numerous times during the last few years ([industry press was full of them at the ONF launch](/2011/03/open-networking-foundation-fabric/)), but Deutsche Telekom decided to go down a totally different route. Instead of invoking the ghosts of virgin unicorns and sprinkling pixie dust on white-label boxes, they decided to go back to the basics and design the next-generation network from scratch, simplifying every single component.

### Horseshoes Instead of Rings

Everyone is building ring networks these days. Deutsche Telekom decided to build horseshoes -- a broken ring connecting two core routers (at different locations) with edge (PE) routers in the same region.

{{<figure src="/2013/11/s1600-Terastream_Horseshoe.jpg">}}

Everyone is using complex (and expensive) optical transport gear on long-distance fibers. Deutsche Telekom uses passive add-drop multiplexers and WDM router interfaces (this is the only bleeding-edge part of their solution: they use coherent 100GE optics on router interfaces).

The router interfaces generate signals with the right color to match the ADM to which they are connected. Core routers have numerous interfaces connected to the same ADM (horseshoe headend); PE routers have four 100GE upstream interfaces, each one emitting a different lambda.

{{<figure src="/2013/11/s1600-Terastream_WDM.jpg">}}

{{<note>}}
You could further minimize the equipment by generating multi-lambda signals in router linecards, but such a beast has yet to be built with 100GE coherent optics.
{{</note>}}

The logical topology of the optical network is exceedingly simple. Every PE router has two 100GE lambdas going to each core router, as shown in the next diagram (I drew only one lambda to keep the diagram clean), and they don't use LAG/LACP (or anything similar) to bond the lambdas, but rely instead on IGP and ECMP.

{{<figure src="/2013/11/s1600-Terastream_Lambdas.jpg">}}

Deutsche Telekom presentations are not very explicit when it comes to the core network (upstream of core routers). If I understood correctly, they have a full mesh between the core routers, but it doesn't matter that much. Their primary customer base (at least in the Croatian pilot) is residential customers that communicate with servers outside of the DT network, and DT tries to keep traffic away from the core by establishing extensive peering relationships between external content providers and as many core routers as possible.

### Simplified Routing

Having a simple logical topology greatly simplifies the routing. They use a single simple IGP instance with no MPLS whatsoever.

Customer VPNs are implemented with IP encapsulation (L2TPv3 or equivalent); they wouldn't gain anything by deploying MPLS TE in their topology, and they decided to forgo MPLS fast reroute.

[IGP-based LFA](/2012/01/loop-free-alternate-ospf-meets-eigrp/) would be a good enough fast reroute mechanism in their topology, but (as far as I understood) they decided not to use it. The answer I got from Ian Farrer during his PLNOG presentation was brilliant: "*I couldn't find a single business use case that would require 50 msec failover, and we can easily get 200 msec convergence with IGP.*"

The cherry on the top of the already-beautiful cake: they hate the complexities of dual stack, so the access network (horseshoes) is IPv6-only.

**End result:** extremely simple and reliable network. Easy to operate, easy to troubleshoot, built with traditional technologies, and using traditional equipment (they decided to use ASR 9000s for PE and core routers).

### More Information

- [Ian Farrer's PLNOG presentation](https://www.youtube.com/watch?v=SUebF3UJiU4)
- Peter Lothberg's [Terastream IPv6 Details](https://ripe67.ripe.net/presentations/251-ripe2-4.pdf) from RIPE67 ([video](https://ripe67.ripe.net/archives/video/45/))
- [Building Large-Scale IPv6 Service Provider Networks](https://www.ipspace.net/Building_Large_IPv6_Service_Provider_Networks)
- [IPv6-Only Data Centers](https://my.ipspace.net/bin/list?id=IPv6DC#Videos)
