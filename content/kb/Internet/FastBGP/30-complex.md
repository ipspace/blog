---
kb_section: FastBGP
minimal_sidebar: true
pre_scroll: true
title: Complex Scenarios
date: 2008-03-01 08:00:00+0100
---
The fast session deactivation works extremely well if you don't use summary routes or default routes in your network; the summary or default IGP routes almost always break it.

For example, if you decide to use partial BGP routing in your network and advertise OSPF default routes from X1 and X2 (the modified IP routing table on the POP router is shown in Listing 6), the path toward the IBGP peer on the POP router would never be lost, as there would always be a less-specific route toward the IBGP peer's IP address (the default route).

This behavior is very evident in the debugging printouts in Listing 7; the IGBP session is terminated long after the host route toward the IBGP peer disappears (after the expiration of the BGP hold timer).

{{<note info>}}

**Design tip:** You could bypass this limitation by [announcing the default route in BGP](/2007/11/bgp-default-route/), as BGP routes are rejected as possible paths toward BGP peers.

{{</note>}}

{{<cc>}}Listing 6: The POP router receives two default routes through OSPF{{</cc>}}
```
POP#show ip route 0.0.0.0
Routing entry for 0.0.0.0/0, supernet
  Known via "ospf 1", distance 110, metric 1, candidate default path
  Tag 1, type extern 2, forward metric 128
  Last update from 10.0.2.1 00:01:00 ago
  Routing Descriptor Blocks:
    10.0.2.1, from 10.0.0.22, 00:01:00 ago
      Route metric is 1, traffic share count is 1
      Route tag 1
  * 10.0.1.1, from 10.0.0.21, 00:06:05 ago
      Route metric is 1, traffic share count is 1
      Route tag 1
```

{{<cc>}}Listing 7: IBGP peer is lost only after the BGP hold timer expires{{</cc>}}
```
14:08:37.723: RT: del 10.0.0.22/32 via 10.0.2.1, ospf metric [110/129]
14:08:37.723: RT: add 10.0.0.22/32 via 10.0.1.1, ospf metric [110/139]
14:08:37.723: RT: NET-RED 10.0.0.22/32
14:08:37.739: RT: del 10.0.0.22/32 via 10.0.1.1, ospf metric [110/139]
14:08:37.739: RT: delete subnet route to 10.0.0.22/32
14:08:37.739: RT: NET-RED 10.0.0.22/32
14:08:37.739: RT: Try lookup less specific 10.0.0.22/32, default 1
14:08:37.739: RT: Failed found subnet on less specific
14:08:37.739: RT: return default 0.0.0.0/0
14:10:47.899: %BGP-5-ADJCHANGE: neighbor 10.0.0.22 Down BGP Notification sent
14:10:47.903: %BGP-3-NOTIFICATION: sent to neighbor 10.0.0.22 4/0 (hold time expired) 0 bytes
```

To address the undesired side effects of the summary or default IGP routes in the network, the *Selective Address Tracking for BGP Fast Session Deactivation* introduced in IOS release 12.4(4)T enhanced the **neighbor fall-over** command with a **route-map** option that allows you to select which IP routes can be used to reach BGP peers.

In our sample network, all IBGP peers are within the IP address space 10.0.0.0/8 and have to be reached via a host route (the OSPF-advertised route toward the IGBP peer's loopback address). We can thus define a route map (see Listing 8) that selects only the OSPF host routes within the desired address range (a **prefix-list** is used within the route map to match the addresses and subnet masks of the IP routes).

{{<cc>}}Listing 8: A route-map matching loopback addresses in AS 65000{{</cc>}}
```
ip prefix-list Loopbacks description Match BGP router loopbacks
ip prefix-list Loopbacks seq 10 permit 10.0.0.0/8 ge 32
!
route-map Loopbacks permit 10
 match ip address prefix-list Loopbacks
 match source-protocol ospf 1
```

When the route map is applied to IBGP neighbors with the **neighbor fall-over route-map** router configuration command (Listing 9), the default route is no longer considered as a potential path toward the IBGP peer; the BGP session is terminated as soon as the host route toward the BGP peer's loopback address disappears (Listing 10).

{{<note>}}

The configuration in Listing 9 clearly demonstrates the scalability offered by the BGP peer templates; we've changed only the peer session template parameters and the change was applied to all IBGP peers.

{{</note>}}

{{<cc>}}Listing 9: BGP fast session deactivation with a route-map{{</cc>}}
```
router bgp 65000
 template peer-session IBGP
  remote-as 65000
  update-source Loopback0
  fall-over route-map Loopbacks
 exit-peer-session
```

{{<cc>}}Listing 10: IBGP session is terminated as soon as the host route to the IBGP peer is lost{{</cc>}}
```
14:36:11.024: RT: del 10.0.0.22/32 via 10.0.2.1, ospf metric [110/129]
14:36:11.028: RT: add 10.0.0.22/32 via 10.0.1.1, ospf metric [110/139]
14:36:11.028: RT: NET-RED 10.0.0.22/32
14:36:11.072: RT: del 10.0.0.22/32 via 10.0.1.1, ospf metric [110/139]
14:36:11.072: RT: delete subnet route to 10.0.0.22/32
14:36:11.072: RT: NET-RED 10.0.0.22/32
14:36:11.072: RT: Try lookup less specific 10.0.0.22/32, default 1
14:36:11.072: RT: Failed found subnet on less specific
14:36:11.072: RT: return default 0.0.0.0/0
14:36:11.072: %BGP-5-ADJCHANGE: neighbor 10.0.0.22 Down Route to peer lost
```
