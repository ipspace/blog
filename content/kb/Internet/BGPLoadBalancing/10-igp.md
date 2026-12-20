---
kb_section: BGPLoadBalancing
minimal_sidebar: true
pre_scroll: true
title: IGP-Based Load Balancing
date: 2007-11-01 08:00:00+0100
---
The only automatic load balancing you get with BGP is the distribution of load over equal-cost paths between ingress and egress points within the same autonomous system (*Edge-1* and *Edge-2* in Figure 2, assuming both paths between them have equal cost) due to the fact that the forwarding of an IP packet sent toward a BGP destination always involves a two-step lookup:

1. A BGP route in the IP routing table never points to an actual interface, but toward a BGP next-hop (unless you've messed up your BGP design with route-reflectors using next-hop-self; this should be an IP address directly connected to the egress BGP router).

2. The second (recursive) lookup is performed in the IP routing table to find the actual outgoing interface to use in packet forwarding.

{{<figure src="/kb/Internet/BGPLoadBalancing/IGPBalancing.jpg" caption="Figure 2: IGP-based load balancing between the edge routers">}}

**Conclusion:** The load balancing between an ingress BGP router and an egress BGP router is automatic. No BGP-specific configuration is needed to fully utilize internal network resources, as long as they offer multiple equal-cost paths between the edge routers.

{{<note>}}

The edge-to-edge load balancing works even better if you deploy MPLS in your core network, as the core routers don't have to perform IP lookup for BGP destinations. MPLS Traffic Engineering enables you to deploy unequal-cost load balancing.

{{</note>}}

Obviously, a two-step recursive lookup would be too expensive to perform for every switched IP packet. CEF switching thus pre-computes the equal-cost paths toward a BGP prefix and stores them in the Forwarding Information Base (FIB).

For example, the *Edge-2* router in Figure 2 announces a BGP prefix 10.1.2.0/24 to the *Edge-1* router. When you inspect the prefix in the IP routing table on *Edge-1*, you'll find a single route toward the destination (Listing 1). However, two equal-cost OSPF paths toward the BGP next hop (Listing 2) result in load-balancing entries for the BGP prefix in the CEF switching table (Listing 3).

{{<cc>}}Listing 1: IP routing table entry for BGP route 10.1.2.0/24{{</cc>}}
```
Edge-1#show ip route 10.1.2.0
Routing entry for 10.1.2.0/24
  Known via "bgp 65001", distance 200, metric 0
  Tag 65300, type internal
  Last update from 172.16.0.22 00:03:31 ago
  Routing Descriptor Blocks:
  * 172.16.0.22, from 172.16.0.22, 00:03:31 ago
      Route metric is 0, traffic share count is 1
      AS Hops 1
      Route tag 65300
```

{{<cc>}}Listing 2: Equal-cost routes to BGP next-hop 172.16.0.22{{</cc>}}
```
Edge-1#show ip route 172.16.0.22
Routing entry for 172.16.0.22/32
  Known via "ospf 1", distance 110, metric 101, type intra area
  Last update from 172.16.1.10 on Serial0/1/0, 00:00:00 ago
  Routing Descriptor Blocks:
    172.16.1.10, from 172.16.0.22, 00:00:00 ago, via Serial0/1/0
      Route metric is 101, traffic share count is 1
  * 172.16.1.2, from 172.16.0.22, 00:00:00 ago, via Serial0/0/0.100
      Route metric is 101, traffic share count is 1
```

{{<cc>}}Listing 3: CEF load balancing information for BGP route 10.1.2.0/24{{</cc>}}
```
Edge-1#show ip cef 10.1.2.0 internal
10.1.2.0/24, version 40, epoch 0, per-destination sharing
0 packets, 0 bytes
  via 172.16.0.22, 0 dependencies, recursive
    next hop 172.16.1.2, Serial0/0/0.100 via 172.16.0.22/32
    valid adjacency

  Recursive load sharing using 172.16.0.22/32
  Load distribution: 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 (refcount 2)

  Hash  OK  Interface                 Address         Packets
  1     Y   Serial0/1/0               point2point           0
  2     Y   Serial0/0/0.100           point2point           0
  3     Y   Serial0/1/0               point2point           0
  4     Y   Serial0/0/0.100           point2point           0

… rest deleted …
```
