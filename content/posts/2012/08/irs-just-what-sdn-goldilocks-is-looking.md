---
url: /2012/08/irs-just-what-sdn-goldilocks-is-looking/
title: "IRS – Just What the SDN Goldilocks Is Looking For?"
date: "2012-08-10T06:58:00.000+02:00"
tags: [ SDN, OpenFlow, Internet, IP routing ]
---
Most current SDNish tools are too cumbersome for everyday use: [OpenFlow](/2011/04/what-is-openflow/) is too granular (the controller interacts directly with the FIB or TCAM), and [NETCONF](/2012/06/netconf-expect-on-steroids/) is too coarse (it works on the device configuration level and thus cannot be used to implement anything the networking device can't already do). In many cases, we'd like an external application to interact with the device's routing table or routing protocols (similar to tracked static routes available in Cisco IOS, but without the configuration hassle).
<!--more-->
{{<note update>}}
**2026-12-22:** I haven't heard about IRS in a decade or so. Another interesting idea that disappeared with little trace.
{{</note>}}

Internet Routing System (with an [unfortunate acronym](https://en.wikipedia.org/wiki/Internal_Revenue_Service)) is a new initiative that should provide just what we might need in those cases. The details are still sketchy (after all, this baby is only a few weeks old), but promising. To learn more about IRS, you might want to read the [problem statement](https://tools.ietf.org/html/draft-atlas-irs-problem-statement-00) and [framework](https://tools.ietf.org/html/draft-ward-irs-framework-00) drafts, [view the slides presented at IETF84](https://www.ietf.org/proceedings/84/slides/slides-84-rtgarea-3.pptx), or even join the [irs-discuss mailing list](https://www.ietf.org/mailman/listinfo/irs-discuss).

{{<figure src="https://upload.wikimedia.org/wikipedia/commons/thumb/9/97/The_three_bears_pg_16.jpg/250px-The_three_bears_pg_16.jpg" caption="Looks like IRS went the same way (source: [wikimedia](https://commons.wikimedia.org/wiki/File:The_three_bears_pg_16.jpg))">}}

Even if you don't want to know those details, but consider yourself a person interested in routing and routing protocols, do read two excellent e-mails written by Russ White: in the first one he explained how [IRS might appear as yet another routing protocol and benefit from the existing routing-table-related infrastructure](https://mailarchive.ietf.org/arch/msg/irs-discuss/MgiO3jJS33yhuXtCilaUjnaXGt0/) (including admin distance and route redistribution), in the second one he [described several interesting use cases](https://mailarchive.ietf.org/arch/msg/irs-discuss/HeOl5dk5IYBR1HWEF-Ecs94h6ig/).

Is IRS the SDN porridge we're looking for? It's way too early to tell (we need to see more than an initial attempt to define the problem and the framework), but the idea is definitely promising.
