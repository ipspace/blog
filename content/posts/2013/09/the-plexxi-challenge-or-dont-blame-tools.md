---
date: 2013-09-03T07:35:00.000+02:00
tags: [ SDN, data center, workshop, fabric, optical ]
title: 'The Plexxi Challenge (Or: Don’t Blame the Tools)'
url: /2013/09/the-plexxi-challenge-or-dont-blame-tools/
---
{{<note update>}}
**2026-12-22:** Plexxi was acquired by HPE and then silently ~~killed~~ discontinued. Another interesting idea bit the dust.
{{</note>}}

Plexxi has an incredibly creative data center fabric solution: they paired data center switching with CWDM optics, programmable ROADMs and controller-based traffic engineering to get something that looks almost like a distributed switched version of FDDI (or Token Ring for the [FCoTR](https://web.archive.org/web/20100725150913/http://etherealmind.com/myth-fibrechannel-over-token-ring/) (archived) fans). Not surprisingly, the tools we use to build traditional networks don't work well with their architecture.
<!--more-->
In a recent blog post, Marten Terpstra [hinted at shortcomings of the Shortest Path First (SPF) approach](https://web.archive.org/web/20131011035121/http://www.plexxi.com/2013/08/spf-shortest-is-not-always-best/) (archived), which is used by every single modern routing algorithm. Let's take a closer look at why Plexxi's engineers couldn't use SPF.

### One Ring to Rule Them All

The cornerstone of the Plexxi ring is the optical mesh that's automatically built between the switches. Each switch can control 24 lambdas in the CWDM ring (8 lambdas pass through the switch) and uses them to establish connectivity with (not so very) adjacent switches:

- Four lambdas (40 Gbps) are used to connect to the adjacent (east and west) switch;
- Two lambdas (20 Gbps) are used to connect to four additional switches in both directions.

{{<figure src="/2013/09/s1600-Plexxi_Lambdas.jpg">}}

The CWDM lambdas established by Plexxi switches build a [chordal](https://en.wikipedia.org/wiki/Chordal_graph) ring. Here's the topology you get in a 25-node network:

{{<figure src="/2013/09/s1600-C25.png">}}

And here's what a 10-node topology would look like:

{{<figure src="/2013/09/s1600-C10.png">}}

The beauty of the Plexxi ring is the ease of horizontal expansion: assuming you got the wiring right, all you need to do to add a new ToR switch to the fabric is to disconnect a cable between two switches and insert a new switch between them as shown in the next diagram. You could do it in a live network if the network survives a short-term drop in fabric bandwidth while the CWDM ring is reconfigured.

{{<figure src="/2013/09/s1600-Plexxi_Deployment.jpg">}}

### Full Mesh Sucks with SPF Routing

Now imagine you're running a shortest path routing protocol over a chordal ring topology. Smaller chordal rings look exactly like a full mesh, and we know that a [full mesh is the worst possible fabric topology](/2012/04/full-mesh-is-worst-possible-fabric/). You need non-SPF routing to get reasonable bandwidth utilization and more than 20 (or 40) Gbps of bandwidth between a pair of nodes.

There are at least two well-known solutions to the non-SPF routing challenge:

- Central controllers (well known from SONET/SDH, Frame Relay and ATM days);
- Distributed traffic engineering (thoroughly hated by anyone who had to operate a large MPLS TE network close to its maximum capacity).

Plexxi decided to use a central controller, not to provision the virtual circuits (like we did in the ATM days) but to program the UCMP (Unequal Cost Multipath) forwarding entries in their switches.

Does that mean that we should forget all we know about routing algorithms and SPF-based ECMP and rush into controller-based fabrics? Of course not. SPF and ECMP are just tools. They have well-known characteristics and well-understood use cases (for example, they work great in leaf-and-spine fabrics). In other words, don't blame the hammer if you decided to buy screws instead of nails.

### More Information

Dan Backman did a great job [describing Plexxi ring architecture](https://my.ipspace.net/bin/get?watch=yes&id=5.20%20-%20Plexxi%20Affinity%20Networking.mp4) during the last [Data Center Fabrics](https://www.ipspace.net/Data_Center_Fabrics) update session. If you're even remotely interested in creative data center solutions, you really should [watch the recording of his presentation](https://my.ipspace.net/bin/get?watch=yes&id=5.20%20-%20Plexxi%20Affinity%20Networking.mp4).

If you plan to stick to more traditional concepts, watch the [Clos Fabrics Explained](https://www.ipspace.net/Clos_fabrics_explained) webinar or watch [free videos](https://my.ipspace.net/bin/list?id=Clos#Videos) describing several leaf-and-spine deployment scenarios.
