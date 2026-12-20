---
kb_section: ChangeRouting
minimal_sidebar: true
pre_scroll: true
title: Why Does It Work?
date: 2007-10-01 08:00:00+0200
---
It seems almost impossible that a routing protocol migration could be as seamless as the process described in this article. The basic explanation is simple: as there is no route redistribution involved, there is no chance that a routing loop would be introduced in the network. Nonetheless, let's examine the potential scenarios. There are four types of potential traffic paths based on the migration status of the ingress and egress routers:

1. Both routers still use the old routing protocol.
2. Both routers use only the new routing protocol.
3. The ingress router uses both routing protocols; the egress one uses only the new one.
4. The ingress router uses the new routing protocol; the egress one uses both.

The first scenario is obvious; as the routers using the old routing protocol should form a contiguous part of the network, the traffic between these routers follows the old paths (remember: the old protocol has a lower administrative distance than the new one).

## Both Routers Use the New Routing Protocol

If both routers lie in a contiguous part of the network that uses only the new routing protocol (A to B in Figure 3), it's obvious that the traffic between them follows the path computed by the new routing protocol; it's more challenging to figure out what happens if the path between them still uses the old routing protocol (A to Z in Figure 3).

{{<figure src="/kb/Internet/ChangeRouting/HalfMigratedNetwork.jpg" caption="Figure 3: Half-migrated network">}}

As long as the packet traverses the routers that use only the new routing protocol (from A to B), it obviously follows the topology computed by the new protocol. But even when it reaches a router using both protocols (let's assume it's E), the route toward the destination (Z) is no longer known to the old routing protocol (as Z is not using it anymore), so the whole network is traversed according to the loop-free topology computed by the new routing protocol.

## From Old to New

This scenario is identical to the previous one. Let's assume the packet travels from F to A. As the route toward A is no longer known by the old routing protocol, all routers involved in packet forwarding use the path computed by the new routing protocol.

## From New to Old

This is the only scenario where the path taken by a packet (for example, from A to H) is influenced by both routing protocols. As long as the forwarding routers use only the new routing protocol, the packet is progressing toward the egress router following the topology computed by the new routing protocol. As soon as the packet is received by a router using both routing protocols, it starts following the topology computed by the old protocol.

Assuming that the routers using the old routing protocol form a contiguous part of the network, the routing protocol boundary is crossed only once, and thus there is no possibility of a permanent routing loop.
