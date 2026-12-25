---
date: 2011-02-25T07:05:00.003+01:00
tags: [ data center ]
title: What Exactly Makes Something “Mission Critical”?
url: /2011/02/what-exactly-makes-something-mission/
needs_fix: True
rescued: 2026-12-25 08:00:00
---
Pete Welcher wrote an excellent *Data Center L2 Interconnect and Failover* article with a great analogy: he compares layer-2 data center interconnect to beer (one might be a good thing, but it rarely stops there). He also raised an extremely good point: while it makes sense to promote load balancers and [scale-out architectures](https://en.wikipedia.org/wiki/Scalability#Scale_horizontally_.28scale_out.29), many existing applications will never run on more than a single server (sometimes using an embedded database like SQL Express).
<!--more-->
He's right ... but then you have to ask your CIO what exactly makes something "mission critical" and why it would be necessary to implement L2 DCI and risk the stability of a VLAN (or even a whole data center, depending on how bad your design is) just to increase the uptime of such a brittle kludge by transporting it between data centers intact (while it's quite probable that it will implode on its own without being touched or moved). It might make more sense to be pragmatic, acknowledge that some applications will never be highly reliable, and live with the consequences.

You can read a bit more about this topic in the "*Long distance vMotion = traffic trombone, so why go there?*" article I wrote for SearchNetworking (below); numerous details are also covered in the [Data Center Interconnect](https://www.ipspace.net/DCI) webinar.

{{<st_rescue year="2011" site="SearchNetworking.com" title="Long distance vMotion = traffic trombone, so why go there?">}}

I am [not a big fan](/2010/10/coping-with-long-distance-vmotion/) of [long-distance vMotion and the associated traffic trombones](/2010/09/long-distance-vmotion-and-traffic/). I am positive that some application developers and server administrators *believe* that moving a working virtual machine from one data center to another is a prerequisite for unlimited flexibility and high uptime necessary for quality of service and flexibility, but what they don't consider are the risks that long-distance data center bridging imposes on the underlying network.

I wasn't persuaded to change my opinion on long-distance data center bridging during a [Packet Pushers podcast](https://packetpushers.net/) I did with virtualization veteran [Scott Lowe](https://blog.scottlowe.org/) on [Layer 2 Data Center Interconnect (DCI)](https://packetpushers.net/show-27-layer-two-2-data-centre-interconnect/). The only good reason Scott could give for long-distance data center bridging was *disaster avoidance* -- the ability to move workloads from a data center that is about to be shut down.

But if you have a mission-critical application, it's probably running on multiple servers (for redundancy) and you (hopefully) already have a load balancer in front of those servers. In that case, it is safer to start new instances in the new data center (using new IP addresses belonging to the new data center), shut down instances in the old data center, and use load balancers to slowly shift the load across the DC interconnection link. You might still get traffic trombones until you move all the interconnected servers and the primary LUNs to the secondary data center, but at least you don't have to deal with the inter-data center bridging mess.

### Using Load Balancers to Avoid Long-Distance Data Center Bridging

VMware-aware load balancers like F5's BIG-IP can automatically adjust load-balancing pools based on vCenter information, placing preference for local machines over those in the distant data center. In this scenario, there is no long-distance bridging or fancy new untested technologies -- just old time-tested recipes and a bit of orchestration (the magic juice that makes this approach work).

If your answer is that you don't have load balancers or the budget to buy them, how can you claim the applications are mission-critical and must be moved intact? Or maybe it's one of those legacy applications designed in the last millennium that can only run on a single server. Last I heard, 80% of service failures were caused by software and human error, the other 20% by various hardware failures. Yet some people still have the guts to claim an application that cannot run on more than a single server is mission-critical. That is the only justification for application folks to be able to move their precious applications between data centers without touching or changing the outdated environment they use.

If you ever encounter a situation like this (and I'm positive you will), make sure you make your position very clear: Long-distance bridging is potentially dangerous and can bring down not one, but two (or more) data centers. Then let the CIO decide which risk he's willing to take: short application downtime or potential network infrastructure meltdown.
