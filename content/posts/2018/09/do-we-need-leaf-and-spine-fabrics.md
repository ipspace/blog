---
date: 2018-09-03T08:38:00.000+02:00
tags: [ design, data center, fabric ]
title: Do We Need Leaf-and-Spine Fabrics?
url: /2018/09/do-we-need-leaf-and-spine-fabrics/
---
Evil CCIE left a [lengthy comment](/2018/06/is-ebgp-really-better-than-ospf-in-leaf/#c4430946733793890437) on [one of my blog posts](/2018/06/is-ebgp-really-better-than-ospf-in-leaf/) including this interesting observation:

> It's always interesting to hear all kind of reasons from people to deploy CLOS fabrics in DC in Enterprise segment typically that I deal with while they mostly don't have clue about why they should be doing it in first place. \[...\] Usually a good justification is DC to support high amount of East-West Traffic....but really? \[...\] Ask them if they even have any benchmarks or tools to measure that in first place :)

What he wrote proves that most networking practitioners never move beyond regurgitating vendor marketing (because that's so much easier than making the first step toward becoming an engineer by figuring out how technology really works).
<!--more-->
{{<note>}}Note that I decided to call some people working in networking *practitioners* because I honestly can't see where they'd be applying any [engineering methodology](https://en.wikipedia.org/wiki/Engineering#Methodology) to their work.{{</note>}}

There's another really good reason to use leaf-and-spine fabrics: equidistant bandwidth. Regardless of where a device is connected to the fabric, it has the same (minimum average) bandwidth to every other device connected to the same fabric, removing all restrictions on server- or workload placement... or even the discussions about optimal firewall- or load balancer placement. Compare that to traditional 3-tier architectures (or [watch the Introduction section](https://my.ipspace.net/bin/list?id=Clos#INTRO) of the [Leaf-and-Spine Fabric Architectures webinar](https://www.ipspace.net/Leaf-and-Spine_Fabric_Architectures)).

{{<note info>}}This argument obviously applies only when your fabric needs [more than just two switches](/kb/DCInfra/). Also note that [leaf-and-spine fabrics are nothing new](/2017/03/why-didnt-we-have-leaf-and-spine/).{{</note>}}

In slightly larger fabrics, the leaf-and-spine architecture with more than two spine switches allows you to use fixed-size switches instead of [more complex](/2014/04/should-we-use-redundant-supervisors/) and more expensive chassis switches. Russ White and Shawn Zandi talked about this topic (and single-SKU data center fabric) in [Open Networking webinar](https://www.ipspace.net/Open_Networking_for_Large-Scale_Networks).

Finally, if you build a leaf-and-spine fabric with more than two spine nodes, you decrease the performance hit you take on spine switch failure, and (potentially) remove the need for a maintenance window when doing spine switch upgrades.

### Next Steps

Found something interesting in this blog post? Maybe you want to explore the leaf-and-spine fabrics a bit further?

Start with the [Leaf-and-Spine Fabric Architectures webinar](https://www.ipspace.net/Leaf-and-Spine_Fabric_Architectures) and continue with [EVPN Technical Deep Dive](https://www.ipspace.net/EVPN_Technical_Deep_Dive).
