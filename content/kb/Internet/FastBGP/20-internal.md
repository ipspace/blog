---
kb_section: FastBGP
minimal_sidebar: true
pre_scroll: true
title: Internal Neighbor Loss Detection
date: 2008-03-01 08:00:00+0100
---
The detection of IBGP neighbor loss has always been a major pain, as you had to rely on tweaking BGP timers. Similar to regular BGP update packets, BGP keepalive messages are exchanged across the reliable TCP connection between the BGP peers; reduced *keepalive* and *holdtime* values thus always result in increased CPU utilization.

IOS releases 12.0S and 12.3T addressed this deficiency with the *BGP Support for Fast Peering Deactivation*. The idea is simple: as soon as the BGP peer's IP address disappears from the IP routing table, the BGP session with the peer is deactivated, resulting in immediate convergence. The fast peering deactivation is configured with the **neighbor fall-over** router configuration command.

For example, fast peering deactivation of the IBGP sessions on the POP router in the sample network displayed in Figure 1 is configured with two **neighbor** commands highlighted in Listing 3.

{{<figure src="/kb/Internet/FastBGP/NetworkDiagram.jpg" caption="Figure 1: Sample network">}}

{{<cc>}}Listing 3: Fast peering deactivation configured on the POP router{{</cc>}}
```
router bgp 65000
 neighbor 10.0.0.21 remote-as 65000
 neighbor 10.0.0.21 update-source Loopback0
 neighbor 10.0.0.21 fall-over
 neighbor 10.0.0.22 remote-as 65000
 neighbor 10.0.0.22 update-source Loopback0
 neighbor 10.0.0.22 fall-over
```

Alternatively, you could use the [BGP peer session templates](/2008/01/bgp-essentials-peer-session-templates/), resulting in a very concise IBGP configuration displayed in Listing 4.

{{<cc>}}Listing 4: BGP peer session template significantly reduces BGP configuration{{</cc>}}
```
router bgp 65000
 template peer-session IBGP
  remote-as 65000
  update-source Loopback0
  fall-over
 !
 neighbor 10.0.0.21 inherit peer-session IBGP
 neighbor 10.0.0.22 inherit peer-session IBGP
```

With the fast session deactivation configured on the POP router, the IBGP session is terminated as soon as the IP route toward the IBGP peer is lost (Listing 5).

{{<note info>}}

**Debugging hint:** When an extended IP access-list is used to debug the IP routing table, you can match the IP address as well as the subnet mask. The **access-list 199** in Listing 5 is used to match only the host routes within the 10.0.0.0/8 address space.

{{</note>}}

{{<cc>}}Listing 5: IBGP session is terminated as soon as the IP route to the IBGP peer is lost{{</cc>}}
```
POP#show debug
IP routing:
  IP routing debugging is on for access list 199
POP#show access-list 199
Extended IP access list 199
    10 permit ip 10.0.0.0 0.255.255.255 host 255.255.255.255 (90 matches)
POP#
13:25:52.126: RT: del 10.0.0.22/32 via 10.0.2.1, ospf metric [110/129]
13:25:52.126: RT: delete subnet route to 10.0.0.22/32
13:25:52.126: RT: NET-RED 10.0.0.22/32
13:25:52.126: RT: Try lookup less specific 10.0.0.22/32, default 1
13:25:52.126: RT: Failed found subnet on less specific
13:25:52.126: RT: return NULL
13:25:52.130: %BGP-5-ADJCHANGE: neighbor 10.0.0.22 Down Route to peer lost
```

Obviously, you should use the fast session deactivation only if you're running a fast-converging interior routing protocol (IGP), for example OSPF, IS-IS or EIGRP. Your IGP should be able to find an alternate route to the BGP peer (if one exists) immediately. If there is even a slight interruption between the moment the original route to the BGP peer is lost and the moment an alternate route is inserted in the IP routing table, the BGP session would already be disconnected (there is no hold-down or delay in BGP session deactivation).

{{<note update>}}
**2026-12-19**: That behavior has changed in subsequent Cisco IOS releases; see the [What Exactly Happens After a Link Failure?](/2020/12/what-happens-after-link-failure/) blog post for more details.
{{</note>}}
