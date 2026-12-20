---
kb_section: LoadBalancing
minimal_sidebar: true
pre_scroll: true
title: Load-Balancing with MPLS Traffic Engineering
date: 2006-11-01 08:00:00+0100
---
One of the design goals of the Traffic Engineering module of the Multi-Protocol Label Switching (MPLS-TE) was to enable optimum network utilization beyond the equal-cost load-balancing permitted by the IP routing. MPLS TE is thus the ideal candidate technology in optimal load-balancing designs.

A TE tunnel between A1 and B1 going through A2 and B2 would give us a second direct path between A1 and B1. As the routing protocol cost of a TE tunnel is by default equal to the IP routing cost between the tunnel endpoints, the A1-A2-B2-B1 tunnel would be the second equal-cost path between A1 and B1 (Figure 5).

{{<note>}}

A similar result could be achieved with a GRE tunnel between A1 and B1, but the routing setup needed to ensure the GRE tunnel goes through A2 and B2 is exceedingly complex and not worth exploring.

{{</note>}}

{{<figure src="/kb/Internet/LoadBalancing/LoadSharing05.jpg" caption="Figure 5: MPLS TE tunnel between A1 and B1">}}

However, Cisco IOS does not permit load-balancing between an MPLS TE interface and a regular IP interface. It's thus necessary to establish a second MPLS TE tunnel directly between A1 and B1 (Figure 6). With the two tunnels in place, A1 performs equal-cost load-balancing between the two tunnels (Listing 3)

{{<figure src="/kb/Internet/LoadBalancing/LoadSharing06.jpg" caption="Figure 6: Complete TE solution">}}

{{<cc>}}Listing 3: Load-balancing over MPLS TE tunnels{{</cc>}}
```
a1#show ip route

… parts deleted …

O    192.168.0.0 255.255.255.0 [110/51] via 0.0.0.0, 00:00:31, Tunnel1
                               [110/51] via 0.0.0.0, 00:00:31, Tunnel0
a1#show ip cef 192.168.0.0
192.168.0.0/24, version 17, epoch 0, per-packet sharing
0 packets, 0 bytes
  tag information set
    local tag: tunnel-head
  via 0.0.0.0, Tunnel1, 0 dependencies
    traffic share 1, current path
    next hop 0.0.0.0, Tunnel1
    valid adjacency
    tag rewrite with Tu1, point2point, tags imposed: {}
  via 0.0.0.0, Tunnel0, 0 dependencies
    traffic share 1
    next hop 0.0.0.0, Tunnel0
    valid adjacency
    tag rewrite with Tu0, point2point, tags imposed: {17}
  0 packets, 0 bytes switched through the prefix
  tmstats: external 0 packets, 0 bytes
           internal 0 packets, 0 bytes
```

The MPLS TE tunnels are unidirectional, so a corresponding set of tunnels has to be configured separately on B1 if you want to have optimal load-balancing in both directions.

{{<note>}}

In most designs, you want to achieve optimized load-balancing in one direction only (from the server toward the clients).

{{</note>}}

If you want to load-share IP packets from the LAN to the two ingress routers for any reason, or if you have further IP subnets attached to the LAN via additional routers, a set of tunnels has to be configured on A2 and B2 to reach a symmetrical bidirectional design where a packet is always optimally load-shared regardless of its direction or ingress router.
