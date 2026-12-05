---
title: SR-MPLS
description: "Segment Routing with MPLS labels (SR-MPLS): how it improves on LDP and RSVP-TE, traffic engineering, fast failover, and implementation details."
page_title: Segment Routing with MPLS Labels (SR-MPLS)
minimal_sidebar: true
layout: custom
sidebar_box: sw
---
Segment Routing with MPLS Labels (SR-MPLS) is a major improvement over the traditional MPLS control plane (LDP or RSVP-TE). Instead of running two protocols (a routing protocol and a signaling protocol), SR-MPLS adds segment information to the IS-IS or OSPF topology database, avoiding the pesky IGP/LDP synchronization issues we've been fighting for decades.

The MPLS labels (Segment Identifiers) assigned to nodes, adjacencies, or prefixes can be used to transport data across the network (similar to traditional MPLS core), to establish traffic engineering tunnels, or to implement topology-independent loop-free alternate paths for [fast failover](/series/fast-failover/).

### {{<plushy confused>}}What Is SR-MPLS?

{{<series-listing tag="intro" weight="yes">}}

Interested in what others are saying about SR-MPLS?

{{<series-listing tag="read">}}

### {{<plushy master>}}SR-MPLS Details

As always, the devil is in the details. Here are a few SR-MPLS details you might want to know about:

{{<series-listing tag="details" weight="yes">}}

Also, you might want to explore why I claim SR-MPLS is better than LDP:

{{<series-listing tag="ldp">}}

### {{<plushy magic>}}Try It Out {#try}

These blog posts describe SR-MPLS scenarios I presented during the [ITNOG10 SR-MPLS workshop](/2026/04/sr-mpls-workshop/):

{{<series-listing tag="ws">}}

### More Lab Scenarios

Want even more lab scenarios? Here they are:

{{<series-listing tag="lab" weight="yes">}}

### More Information

* We [implemented SR-MPLS in _netlab_](https://netlab.tools/module/sr-mpls/). You can try it out on Arista EOS, Cisco IOS XE, Cisco IOS XR, FRRouting, Junos, Nokia SR OS, and Nokia SR Linux.
* Browse [SR-MPLS workshop](https://github.com/ipspace/SR-workshop) for sample lab topologies.
* Watch the [Segment Routing Introduction](https://my.ipspace.net/bin/list?id=SR101) videos by [Jeff Tantsura](https://datatracker.ietf.org/person/jefftant.ietf@gmail.com)
* [Tiziano Tofoni](https://www.linkedin.com/in/tiziano-tofoni-1361759/) covered SR-MPLS basics and LDP-to-SR migration in his [ITNOG10 workshop](https://www.itnog.it/itnog10/files/TRaining_Segment%20Routing%20ITNOG%202026%20april%2020_signed.pdf)

{{<series-listing title="Blog Posts I Forgot to Categorize" notag="yes">}}
