---
kb_section: FastBGP
minimal_sidebar: true
pre_scroll: true
title: Summary
date: 2008-03-01 08:00:00+0100
---
BGP has been considered a slowly converging protocol due to its distance-vector nature, slow propagation of routing updates, and the enormous amount of time it usually takes to detect a BGP neighbor loss. Cisco addressed some of these concerns years ago when the fast fall-over of directly connected EBGP sessions was implemented. However, the detection of peer failures in IBGP or multi-hop EBGP cases was still based solely on BGP hold time, which has a default value of 3 minutes. It was always possible to fine-tune BGP keepalive messages, but the drastic reduction in keepalive and hold timers resulted in increased CPU utilization on routers with a significant number of BGP peers.

IOS release 12.3T introduced support for _fast peering session deactivation_, which terminates a BGP session as soon as the IP address of the BGP peer becomes unreachable. You should use this feature only in fast-converging networks (ideally based on a single routing protocol), as any potential alternate route should replace the primary route toward a BGP peer immediately after the primary path failure has been detected.

The fast peering session deactivation does not work correctly in environments where IGP carries summary or default routes (BGP summary routes are not considered as a viable path toward BGP peers). The _BGP selective address tracking_, introduced in IOS release 12.4(4)T, solves this problem, as it allows you to select the potential routes toward the BGP peer with a route map.

The fast peering session deactivation can be used on IBGP or EBGP sessions, where it effectively replaces the older fail-over mechanism, allowing you to configure different fail-over behavior for each BGP neighbor (the old mechanism was enabled or disabled globally).

## More to Explore

* [Introduction to BGP Session Templates](/2008/01/bgp-essentials-peer-session-templates/)
* [Understanding BGP Session Failures in a Large ISP](https://www.cs.memphis.edu/~lanwang/paper/infocom07-sessionfailure.pdf)
* [More BGP-related tips](/tag/bgp/)

## Get Hands-On Experience

You can practice the BGP features described in this article in these free [BGP labs](https://bgplabs.net/) exercises:

* [Use BGP Timers and BFD to Speed Up BGP Convergence](https://bgplabs.net/basic/7-bfd/)
* [BGP Session Templates](https://bgplabs.net/session/6-templates/)
