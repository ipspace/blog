---
kb_section: LoadBalancing
minimal_sidebar: true
pre_scroll: true
title: Routing Tricks
date: 2006-11-01 08:00:00+0100
---
The first solution any good networking engineer would propose is routing tricks -- if we can ensure that all IP hosts send their traffic to a designated LAN router (A1 and B1 in the example from Figure 2), and this router has two equal-cost paths to the destination, the traffic would always be optimally load-balanced as displayed in Figure 3.

{{<figure src="/kb/Internet/LoadBalancing/LoadSharing03.jpg" caption="Figure 3: Load-balancing with a single LAN gateway">}}

The only way to get there is to decrease the cost of the A2-B2 link (even EIGRP with non-equal-cost load-balancing would not work otherwise) to ensure that the cost of the A1-A2-B2-B1 path is equal to the cost of the A1-B1 link (Figure 4)

{{<figure src="/kb/Internet/LoadBalancing/LoadSharing04.jpg" caption="Figure 4: Load-balancing with reduced WAN link cost">}}

When using OSPF or IS-IS as your routing protocol, you would specify manual costs of the WAN links with the **ip ospf cost** or **isis metric** interface configuration command. EIGRP users would have to change the **delay** portion of the EIGRP metric (as the EIGRP composite metric by default considers *minimum bandwidth* and *sum of delays*). With the reduced cost of the A2-B2 link, the A1 router would find two equal-cost paths to the destination network, performing load-balancing between them (Listing 1). Of course, the A2 router would never load-balance the traffic in this scenario (Listing 2).

{{<cc>}}Listing 1: Load-balancing on A1{{</cc>}}
```
a1#show ip route 192.168.0.0
Routing entry for 192.168.0.0 255.255.255.0
  Known via "ospf 1", distance 110, metric 51, type intra area
  Last update from 10.0.0.6 on FastEthernet0/0, 00:00:03 ago
  Routing Descriptor Blocks:
  * 172.16.1.2, from 172.16.0.22, 00:00:03 ago, via Serial0/0/0.100
      Route metric is 51, traffic share count is 1
    10.0.0.6, from 172.16.0.22, 00:00:03 ago, via FastEthernet0/0
      Route metric is 51, traffic share count is 1
```

{{<cc>}}Listing 2: A2 cannot load-balance{{</cc>}}
```
a2#show ip route 192.168.0.0
Routing entry for 192.168.0.0 255.255.255.0
  Known via "ospf 1", distance 110, metric 50, type intra area
  Last update from 172.16.1.6 on Serial0/0/0.101, 00:01:04 ago
  Routing Descriptor Blocks:
  * 172.16.1.6, from 172.16.0.22, 00:01:04 ago, via Serial0/0/0.101
      Route metric is 50, traffic share count is 1
```

It's obvious that the routing tricks can solve load-balancing problems only in a very tightly controlled environment (the example solution was used on a firewall-to-firewall connection between two corporations with the routing protocol not being extended beyond the four routers described in this scenario). Additional routers participating in the same routing protocol or more complex paths between the LANs make this solution extremely complex and thus highly unusable.
