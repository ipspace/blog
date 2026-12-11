---
bgp-config_tag: show
date: 2009-09-03 10:33:00+02:00
series: bgp-config
tags: [ BGP ]
title: Display the Rejected BGP Routes
url: /2009/09/display-rejected-bgp-routes/
---
Jernej sent me an interesting question: "does Cisco IOS have an equivalent to the Extremeware's **show bgp neighbor *a.b.c.d* rejected-routes** command which displays all routes rejected by inbound filters?"

**Short answer:** it doesn't.
<!--more-->
### Somewhat Longer Explanation

If you want to display routes rejected by an inbound BGP filter, you have to store every route you ever received from the BGP neighbor, increasing the memory consumption of your BGP process. You can do that in Cisco IOS if you configure **neighbor *a.b.c.d* soft-reconfiguration in**.

{{<note warn>}}Configuring per-neighbor inbound soft reconfiguration significantly increases BGP memory consumption. On top of BGP routes inserted in the main BGP table, the BGP process has to store every route received from the BGP neighbor in a neighbor-specific table (two copies of the accepted routes are needed because an inbound **route-map** might have changed the route attributes).{{</note>}}

### Workaround

Use this procedure to find rejected routes:

- Within the BGP process configuration, enter **neighbor *a.b.c.d* soft-reconfiguration in** (this command might clear the BGP session).
- Populate the per-neighbor table with the **clear ip bgp *a.b.c.d* soft in**.
- Display the routes received from the neighbor with the **show ip bgp neighbor *a.b.c.d* received-routes**.
- Display the routes sent by the neighbor and accepted by the inbound BGP filters with the **show ip bgp neighbor *a.b.c.d* routes**.
- Do a *diff* of the two printouts (if you'll write a short Tclsh script that does that, please feel free to send it to me or submit it in the comments).
