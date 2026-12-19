---
kb_section: FastBGP
minimal_sidebar: true
pre_scroll: true
title: EBGP Fast Session Deactivation
date: 2008-03-01 08:00:00+0100
---
BGP fast session deactivation works on all BGP sessions. You can use it to quickly detect failures of EBGP sessions established between loopback interfaces of EBGP peers (a common scenario used to implement simple EBGP load sharing) or to detect EBGP neighbor loss when you had to disable fast external fall-over.

{{<note>}}

Fast external fall-over is a global setting, whereas the fast session deactivation is configured per-neighbor. You can thus disable fast external fall-over with the **no bgp fast-external-fallover** router configuration command and retain the quick response to interface failures for a selected subset of EBGP neighbors (configured with the **neighbor fall-over** router configuration command).

{{</note>}}

The EBGP fast session deactivation is identical to the IBGP case; the configuration command to use is **neighbor fall-over**. You can even reflect the rule that the BGP peer has to be directly connected with a **route-map** that matches only connected subnets. The relevant parts of the X1's configuration are included in Listing 11.

{{<cc>}}Listing 11: Fast EBGP session deactivation configured on X1{{</cc>}}
```
router bgp 65000
 neighbor 192.168.1.5 remote-as 65100
 neighbor 192.168.1.5 fall-over route-map Connected
!
route-map Connected permit 10
 match source-protocol connected
```
