---
kb_section: BGPLoadBalancing
kb_parent: Internet
minimal_sidebar: true
title: Load Balancing in BGP Networks
toc_title: Introduction
tags: [ BGP, load balancing ]
series: bgp-config
bgp-config_tag: lb
date: 2007-11-01 08:00:00+0100
alt_section: posts
index: true
url: /kb/Internet/BGPLoadBalancing/
---
A few years ago, the traditional wisdom was that you could not do load balancing in networks using Border Gateway Protocol (BGP) as their core routing protocol. The technology (actually, its implementation in Cisco IOS) has evolved since then, resulting in a number of load balancing options for BGP-based networks. However, even though it's possible to load-balance in BGP networks, it's still not as easy as Interior Gateway Protocol (IGP; for example, OSPF or EIGRP) based load balancing, which happens automatically.
<!--more-->
{{<note info>}}

**Definitions:** *Load sharing* is the ability to distribute outgoing traffic (or influence the flow of incoming traffic) over multiple paths. *Load balancing* is the ability to split the load toward the same destination (host or IP prefix) over multiple paths.

{{</note>}}

{{<note migrated>}}
This article was written in 2007 and republished on ipSpace.net in December 2026.
{{</note>}}

## Setting the Stage

Before we start discussing load-balancing options available with BGP, let's skim through a few generic load-balancing facts.

### Fact #1: Load-Balancing Is Always Unidirectional

The load-balancing mechanisms are part of IP packet forwarding performed in the data (forwarding) plane of the layer-3 switches (sometimes known as routers). As IP transport is not connection-oriented, IP packets flowing in one direction are not necessarily taking the same path as IP packets flowing in the reverse direction. Load balancing thus has to be tested in each direction separately. For example, in the network shown in Figure 1, the load balancing from the clients to the server is automatic, while the load balancing in the reverse direction is very hard to achieve unless the server itself acts like a very good router; a few alternative approaches are also described in the [IP Corner](/kb/Internet/) article [*Perfect Load-Balancing: How Close Can You Get?*](/kb/Internet/LoadBalancing/)

{{<figure src="/kb/Internet/BGPLoadBalancing/BasicProblem.jpg" caption="Figure 1: Simple network design with load balancing challenges">}}

### Fact #2: Not All Load-Balancing Mechanisms Are Equal

Load balancing toward a destination IP prefix can happen only if the forwarding device has two equal-cost paths to the destination (EIGRP also [supports unequal-cost load balancing](/2007/02/unequal-cost-load-sharing/)). Even then, although multiple paths are installed in the IP routing table, only one of them might actually be used to forward the traffic, depending on the forwarding (sometimes called *switching*) mechanism used in the device.

{{<note>}}

**Rule:** If at all possible, use Cisco Express Forwarding (CEF) on Cisco IOS devices to achieve better load-balancing results.

{{</note>}}

CEF can use three load distribution methods:

* *Per-host load-balancing*, where the algorithm [selects the outgoing path](/2006/12/fine-tuning-cef-load-sharing/) based on [the combination of the source and destination IP addresses](/2006/10/cef-load-sharing-details/).

* [*Per-port load balancing*](/2006/12/per-port-cef-load-sharing/), where even distinct layer-4 (TCP or UDP) sessions between the same pair of hosts can flow over different paths.

* *Per-packet load balancing*, where each successive packet is sent onto a different outbound path.

Per-packet load balancing can easily [result in out-of-order packets](/2006/12/per-destination-or-per-packet-cef-load/) that significantly reduce TCP session throughput or result in loss of data in some UDP-based protocols, for example, SNA or NetBIOS Fast Sequenced Transport (FST) or Voice-over-IP (VoIP) transport. Even worse, out-of-order packets might be interpreted as attacks by some firewalls.

{{<note>}}

**Rule:** Avoid per-packet load balancing at all costs.

{{</note>}}

Last but not least, sometimes you should replace IP-based load balancing with layer-2 mechanisms like Link Aggregation (LAG, sometimes also called PortChannel or EtherChannel).
