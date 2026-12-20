---
kb_section: BGPLoadBalancing
minimal_sidebar: true
pre_scroll: true
title: BGP Link Bandwidth
date: 2007-11-01 08:00:00+0100
---
In the sample network we have been discussing in the previous sections, the inter-AS links between AS 65001 and 65003 have different speeds (Figure 10), but the *POP* router load balances the traffic in a 50:50 ratio between the two *Edge* routers. To achieve unequal-bandwidth load balancing (with traffic sharing proportional to the inter-AS link bandwidth), a new *Link Bandwidth* extended community was defined to influence the load balancing ratio and implemented in IOS releases 12.2T and 12.3.

{{<note>}}

This extended community is defined in Section 7 of the [Extended Communities Internet draft](https://datatracker.ietf.org/doc/html/draft-ramachandra-bgp-ext-communities-08). It appeared years later as a separate [RFC 10005: BGP Link Bandwidth Extended Community](https://www.rfc-editor.org/rfc/rfc10005.html).

{{</note>}}

To use the BGP Link Bandwidth feature, you have to:

1. Configure propagation of extended BGP communities on IBGP sessions with the **neighbor send-community both** router configuration command.

2. Configure the attachment of the new extended community to incoming EBGP routes with the **neighbor dmzlink-bw** router configuration command. The value attached to the received EBGP routes is the bandwidth configured on the interface; you cannot change the *link bandwidth* community with a route-map.

{{<note>}}

The *link bandwidth* extended community is attached to incoming BGP updates. To enforce the proper value of this community after the **neighbor dmzlink-bw** command has been entered or after the interface **bandwidth** has been changed, use the **clear ip bgp *neighbor* soft in** command.

{{</note>}}

3. Configure the link bandwidth-based load sharing on all BGP routers in your AS with the **bgp dmzlink-bw** router configuration command.

In the network in Figure 11 (the example continues from the previous section), you would have to configure community propagation on all IBGP sessions on edge routers as well as mark incoming routes with the *link bandwidth* external community on EBGP sessions. The BGP configuration on the *Edge-2* router is shown in Listing 11.

{{<figure src="/kb/Internet/BGPLoadBalancing/LinkBandwidth.jpg" caption="Figure 11: Unequal bandwidth IBGP load balancing">}}

{{<cc>}}Listing 11: BGP configuration on Edge-2{{</cc>}}
```
router bgp 65001
 no synchronization
 bgp log-neighbor-changes
 neighbor 172.16.0.11 remote-as 65001
 neighbor 172.16.0.11 update-source Loopback0
 neighbor 172.16.0.11 send-community both
 neighbor 172.16.0.12 remote-as 65001
 neighbor 172.16.0.12 update-source Loopback0
 neighbor 172.16.0.12 send-community both
 neighbor 192.168.0.6 remote-as 65003
 neighbor 192.168.0.6 dmzlink-bw
```

When the routes are refreshed across the BGP session between *Edge-2* and the external peer (by clearing the BGP session with the **clear ip bgp** command or requesting route refresh with the **clear ip bgp *neighbor* soft in** command), the external BGP paths are marked with the inter-AS link bandwidth (as configured on the *Edge-2*'s interface with the **bandwidth** command) and propagated to IBGP neighbors in AS 65001.

{{<note>}}

The extended BGP communities draft specifies that the *link bandwidth* should not be propagated outside of the AS (similar to the *local preference* BGP attribute).

{{</note>}}

After the same configuration changes are applied to *Edge-1*, you can inspect the IBGP routes on the *POP* router and verify that the *link bandwidth* has been attached to all routes received from AS 65003 (Listing 12).

{{<cc>}}Listing 12: BGP routes to IP prefix 10.1.2.0/24 on the POP router{{</cc>}}
```
POP#show ip bgp 10.1.2.0
BGP routing table entry for 10.1.2.0/24, version 12
Paths: (2 available, best #1, table Default-IP-Routing-Table)
Multipath: eBGP iBGP
Flag: 0x800
  Not advertised to any peer
  65003 65200 65300
    172.16.1.6 (metric 20) from 172.16.0.12 (172.16.0.12)
      Origin IGP, metric 0, localpref 100, valid, internal, multipath, best
      DMZ-Link Bw 250 kbytes
  65003 65200 65300
    192.168.0.6 (metric 20) from 172.16.0.21 (172.16.0.21)
      Origin IGP, metric 0, localpref 100, valid, internal, multipath
      DMZ-Link Bw 750 kbytes
```

When the BGP routes are copied into the IP routing table on the *POP* router, the traffic share count reflects the ratio of the DMZ bandwidths (Listing 13).

{{<cc>}}Listing 13: Unequal-bandwidth load balancing on the POP router{{</cc>}}
```
POP#show ip route 10.1.2.0
Routing entry for 10.1.2.0 255.255.255.0
  Known via "bgp 65001", distance 200, metric 0
  Tag 65003, type internal
  Last update from 192.168.0.6 00:00:08 ago
  Routing Descriptor Blocks:
    192.168.0.6, from 172.16.0.21, 00:00:08 ago
      Route metric is 0, traffic share count is 3
      AS Hops 3
      Route tag 65003
  * 172.16.1.6, from 172.16.0.12, 00:00:08 ago
      Route metric is 0, traffic share count is 1
      AS Hops 3
      Route tag 65003
```
