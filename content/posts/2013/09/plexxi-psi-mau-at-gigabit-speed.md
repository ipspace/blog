---
date: 2013-09-18T07:26:00.001+02:00
tags: [ data center, workshop, fabric, optical ]
title: 'Plexxi PSI: MAU at Gigabit Speed'
url: /2013/09/plexxi-psi-mau-at-gigabit-speed/
---
{{<note update>}}
**2026-12-22:** Plexxi was acquired by HPE and then silently ~~killed~~ discontinued. Another interesting idea bit the dust.
{{</note>}}

Regardless of the advantages of photonic switching ([David Husak claims it's 20.000 times more effective than electronic switching](https://youtu.be/eIpV60EDkuw)), the programmable optical components remain ludicrously expensive, prompting Plexxi to launch a cost-optimized fixed-topology version of their data center products.
<!--more-->
The next generation of Plexxi switches has two product lines:

- Plexxi Switch 2 and 2S use the same WDM LightRail backbone as the existing Plexxi Switch 1;
- Plexxi Switch 2P and 2SP (targeting fixed-topology pods) use the same LightRail connectors, but simpler FP 1310 optics -- each fiber pair in the LightRail cable carries a 10 GE point-to-point link.

The beauty of the Plexxi solution is the [Chordal ring between the Plexxi switches](/2013/09/the-plexxi-challenge-or-dont-blame-tools/) that obviates the need for the data center fabric spine layer. WDM-based Plexxi switches implement the ring with programmable optics (note: although the optical components are programmable, the current ring topology is fixed); in fixed-topology deployments, the switches connect to a Pod Switch Interconnect (PSI) that implements the Chordal ring with prewired fiber cables.

Here's what a 2-pod deployment would look like:

{{<figure src="/2013/09/s1600-Plexxi_2pod.png" caption="Source: [Plexxi presentation @ NFD6](https://youtu.be/yUrWo_WIZ1M)">}}

Plexxi claims PSI has these capabilities:

- 100% passive optical chassis solution;
- Passive bypass;
- Online insertion-and-removal of nodes;
- Inter-switch paths not disrupted by leaf node maintenance.

Sounds exactly like a description of a [Token Ring MAU](https://en.wikipedia.org/wiki/Media_Access_Unit) to me ;)

{{<figure src="/2013/09/s1600-Plexxi_PSI.png" caption="Source: [Plexxi presentation @ NFD6](https://youtu.be/yUrWo_WIZ1M)">}}

Joking aside, you might be left wondering (like we were): how exactly does a PSI work?

### PSI Internal Wiring

Let's start with a 30-node Plexxi ring implemented with WDM switches. Each node establishes four 10GE connections (lambdas) with adjacent (east and west) nodes and two 10GE connections with the next four east and west nodes. The Chordal ring between the 30 switches looks like this (the width of the line between two nodes represents bandwidth; individual lambdas are not shown).

{{<note>}}The "bypass" links that don't touch individual nodes still flow through the nodes on the WDM optical layer.{{</note>}}

{{<figure src="/2013/09/s1600-PSI_C30.png" caption="Plexxi Chordal ring with 30 nodes (5 pods)">}}

Focus on a single 6-node section of the ring. These are the optical connections (lambdas) between the six nodes that we'll turn into a pod and the rest of the switches in the ring

{{<figure src="/2013/09/s1600-PSI_6pod-crop.png" caption="Connectivity of a single 6-node pod">}}

Replace the lambdas in the Chordal ring with fixed fibers. Optical connections (now fibers) that would terminate at a node are hard-wired to the node's access port on the PSI. Two 24-strand cables connect the node (switch) and its associated PSI ports, implementing 12 x 10GE connectivity in east and west directions.

{{<figure src="/2013/09/s1600-PSI_6pod_cables-crop.png" caption="Pod wiring implemented with PSI">}}

The "bypass" links cannot flow through the switch nodes anymore; they have to be implemented within the PSI. The internal PSI wiring that implements intra-pod connectivity looks like this:

{{<figure src="/2013/09/s1600-PSI_6pod_internal-crop.png" caption="Intra-pod PSI connections">}}

Connections in our Chordal ring extend beyond a single pod. PSI has to provide those as well -- fibers link individual node ports with East and West extender ports:

{{<figure src="/2013/09/s1600-PSI_6pod_external-crop.png" caption="External PSI connections">}}

Now, what happens if you deploy a single Plexxi pod? All the red links from the previous figure become disconnected (and bits might drop on the floor), significantly reducing the overall bandwidth available in the ring backbone. To use all the available backbone bandwidth in a single pod deployment, you *must* connect East extender interfaces with West extender interfaces *of the same PSI*, as shown in the wiring diagrams from the Plexxi NDF6 presentation:

{{<figure src="/2013/09/s1600-Plexxi_Wiring.png" caption="Source: [Plexxi presentation @ NFD6](https://youtu.be/yUrWo_WIZ1M)">}}

### Disclosure

Plexxi was a sponsor of Networking Tech Field Day 6.
