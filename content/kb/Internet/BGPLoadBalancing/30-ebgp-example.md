---
kb_section: BGPLoadBalancing
minimal_sidebar: true
pre_scroll: true
title: EBGP Load Balancing Example
date: 2007-11-01 08:00:00+0100
---
The sample network displayed in Figure 5 is a perfect match for the EBGP load balancing feature; the only configuration command to add to the BGP router configuration is **maximum-paths 2** (Listing 4)

{{<figure src="/kb/Internet/BGPLoadBalancing/EBGPExample.jpg" caption="Figure 5: Sample EBGP load balancing scenario">}}

{{<cc>}}Listing 4: BGP configuration on the Edge router{{</cc>}}
```
router bgp 65001
 no synchronization
 bgp log-neighbor-changes
 neighbor 172.18.1.2 remote-as 65002
 neighbor 172.18.1.6 remote-as 65002
 maximum-paths 2
```

When an EBGP route is received from both routers in autonomous system (AS) 65002, the *Edge* router in AS 65001 would use both routes to load-balance traffic (Listing 5).

{{<cc>}}Listing 5: Load balancing across equal-cost EBGP routes{{</cc>}}
```
edge#show ip bgp 10.1.2.0
BGP routing table entry for 10.1.2.0/24, version 12
Paths: (2 available, best #1, table Default-IP-Routing-Table)
  65002 65003 65200 65300
    172.18.1.2 from 172.18.1.2 (172.16.0.21)
      Origin IGP, localpref 100, valid, external, multipath, best
  65002 65003 65200 65300
    172.18.1.6 from 172.18.1.6 (172.16.0.12)
      Origin IGP, localpref 100, valid, external, multipath
edge#show ip route 10.1.2.0
Routing entry for 10.1.2.0 255.255.255.0
  Known via "bgp 65001", distance 20, metric 0
  Tag 65002, type external
  Last update from 172.18.1.6 00:00:18 ago
  Routing Descriptor Blocks:
    172.18.1.6, from 172.18.1.6, 00:00:18 ago
      Route metric is 0, traffic share count is 1
      AS Hops 4
      Route tag 65002
  * 172.18.1.2, from 172.18.1.2, 00:00:18 ago
      Route metric is 0, traffic share count is 1
      AS Hops 4
      Route tag 65002
```

{{<note>}}

Even though the two BGP routes have "equal cost" and are thus used in packet forwarding, only one of them is selected as the *best* route and advertised to other BGP peers.

{{</note>}}

However, if the content of the AS paths of the received BGP routes does not match (even though they have equal length), the load balancing does not work; only the route selected as the BGP best path is inserted into the IP routing table (Listing 6).

{{<cc>}}Listing 6: Routes with different AS paths are not equal-cost routes{{</cc>}}
```
edge#show ip bgp 10.1.2.0
BGP routing table entry for 10.1.2.0/24, version 13
Paths: (2 available, best #1, table Default-IP-Routing-Table)
  65002 65003 65200 65300
    172.18.1.2 from 172.18.1.2 (172.16.0.21)
      Origin IGP, localpref 100, valid, external, best
  65002 65003 65201 65300
    172.18.1.6 from 172.18.1.6 (172.16.0.12)
      Origin IGP, localpref 100, valid, external
edge#show ip route 10.1.2.0
Routing entry for 10.1.2.0 255.255.255.0
  Known via "bgp 65001", distance 20, metric 0
  Tag 65002, type external
  Last update from 172.18.1.2 00:00:08 ago
  Routing Descriptor Blocks:
  * 172.18.1.2, from 172.18.1.2, 00:00:08 ago
      Route metric is 0, traffic share count is 1
      AS Hops 4
      Route tag 65002
```
