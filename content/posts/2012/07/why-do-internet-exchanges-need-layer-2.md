---
bgp-sp_tag: ixp
date: 2012-07-12 07:18:00+02:00
series: bgp-sp
tags: [ switching, Internet, BGP ]
title: Why Do Internet Exchanges Need Layer-2?
url: /2012/07/why-do-internet-exchanges-need-layer-2/
---
My [tweet](https://twitter.com/ioshints/status/208994429716013059) about the [latest proof](https://web.archive.org/web/20120805024431/http://www.theregister.co.uk/2012/06/01/linx_outage_caused_by_internet_loop/print.html) (archived) of my [layer-2 = single failure domain](/2012/05/layer-2-network-is-single-failure/) claim has raised numerous questions about the use of bridging (aka switching) within Internet Exchange Points (IXP). Let's see why most IXPs use L2 switching and why L2 switching is the simplest solution to the problem they're solving.
<!--more-->
### What Is an Internet Exchange Point?

This section is a gross oversimplification intended for readers who have never been exposed to this topic. Please listen to the [Packet Pushers Show 24](https://web.archive.org/web/20120501062102/http://packetpushers.net/show-24-internet-exchanges-peering/) (archived) for a more in-depth IXP discussion.

**Quick summary**: [IXP](https://en.wikipedia.org/wiki/Internet_exchange_point) is the place where ISPs (member of the IXP) exchange traffic.

Only a few very large transit providers are considered [Tier 1 networks](https://en.wikipedia.org/wiki/Tier_1_network) (see [Renesys blog](https://web.archive.org/web/20120711072446/http://www.renesys.com/blog) (archived) for [yearly updates](https://web.archive.org/web/20120615011249/http://www.renesys.com/blog/2012/02/a-bakers-dozen-2011-edition.shtml) (archived)), everyone else has to buy transit to the rest of the Internet from one or more of the bigger fish in the pond.

The smaller providers are thus interested in minimizing the amount of transit traffic and [peering agreements](https://en.wikipedia.org/wiki/Peering_agreement#Peering_agreement) are usually a good mechanism. However, there are usually tens or hundreds of ISPs operating in a given geographical area, and private peering between them would result in an N-square full mesh problem. It's thus in interest of almost everyone to meet in a common place, connect to a shared infrastructure -- Internet Exchange Point -- and exchange traffic.

### How Does an IXP Work?

To keep things simple, let's gloss over the details, and assume that every ISP participating in an IXP brings its own router to premises owned by IXP, and connects it to a shared network infrastructure.

Each ISP has its own AS number and uses BGP to exchange routes with other ISPs. ISPs might decide to peer with everyone, or with a select set of peers, and accept all routes or just a few routes from their peers.

{{<figure src="/2012/07/s1600-Low_IXP_BGP.jpg">}}

An ISP can also decide to implement local transit agreements across an IXP infrastructure, or prefer routes from one of the peering partners over routes received from another peering partner.

In the example in the following diagram, AS 3 receives two paths toward AS X, one from AS 2, one from AS 4. It might prefer the route through AS 4, whereas AS 1 cannot use that route, since it's not peering with AS 4 (unless AS 2 is willing to provide transit services).

{{<figure src="/2012/07/s1600-Low_IXP_BGP_2P.jpg">}}

**To summarize:** each ISP participating in an IXP might have its own BGP routing policy, resulting in an individualized view of the local parts of the Internet.

### IP- or MAC-Based Forwarding in an IXP?

In the previous diagrams, the IXP infrastructure was drawn as a symbolic Ethernet cable, and some very early IXPs were actually implemented that way, using either [thick coax](https://en.wikipedia.org/wiki/10BASE5) or Ethernet hubs.

Today we could use L2 or L3 switches to implement the IXP infrastructure. Ethernet-based IXP design is obvious and simple (while we're still glossing over details): all ISP routers connect to a switched LAN.

{{<figure src="/2012/07/s1600-Low_IXP_L2.jpg">}}

We all know [bridging doesn't scale](/2012/05/transparent-bridging-aka-l2-switching/), so one might want to implement IP-based IXP infrastructure -- all ISP routers would be connected to an IXP router, exchange BGP routes with it, and potentially still run BGP between themselves to support various routing policies.

{{<figure src="/2012/07/s1600-Low_IXP_L3.jpg">}}

This scenario might work as long as all ISPs share the same routing policy. IP uses hop-by-hop destination-only forwarding (tunnels are obvious exceptions triggering the scholastic [*Is MPLS Tunneling*](https://web.archive.org/web/20120718075612/http://packetpushers.net/show-102-a-layer-of-indirection-is-mpls-tunneling/) (archived) problem), and thus it's impossible for the IXP router to forward packets from different ISPs based on their preferred routing policy.

Going back to our example: if the IXP router decides to prefer route to AS X going through AS 2, it's impossible for AS 3 to forward the packets toward AS X through AS 4. While the router in AS 3 might decide to prefer the path advertised by AS 4, once the IP packets leave it and arrive at the IXP router, the IXP router will make its own independent forwarding decision and send the packets to AS 2.

**Conclusion:** Internet Exchange Points are one of the rare scenarios where large L2 domains actually make sense, and once they grow and get distributed across multiple locations (example: [AMS-IX](https://web.archive.org/web/20120716210645/http://www.ams-ix.net/infrastructure/) (archived), [LINX](https://web.archive.org/web/20120805173138/https://www.linx.net/pubtools/topology.html) (archived)), they get exposed to the same set of problems all large L2 networks face, including occasional meltdowns.
