---
kb_section: FastBGP
minimal_sidebar: true
pre_scroll: true
title: Fast External Neighbor Loss Detection
date: 2008-03-01 08:00:00+0100
---
IOS implementation of BGP got the first convergence boost years ago in IOS release 10.0 with the introduction of the *fast external fall-over*: an external BGP (EBGP) session between directly connected EBGP neighbors is disconnected (resulting in route elimination and alternate route selection) as soon as the connected subnet through which the session is established is lost.

You can see the results of this functionality in the logging printout taken from a BGP router (Listing 1): very soon after the interface goes down, the EBGP neighbor is lost as well.

{{<note>}}

The internal BGP (IBGP) or multihop EBGP sessions are not affected by this functionality; they still rely on the BGP hold timer to detect neighbor loss.

{{</note>}}

{{<cc>}}Listing 1: EBGP session is dropped on interface flap{{</cc>}}
```
22:46:28.354: %LINEPROTO-5-UPDOWN: Line protocol on Interface Serial1/2, changed state to down
22:46:29.402: %BGP-5-ADJCHANGE: neighbor 192.168.2.1 Down Interface flap
```

The fast external fall-over functionality is enabled by default; you can disable it globally with the **no bgp fast-external-fallover** router configuration command (for example, if flaky external links continuously disrupt EBGP sessions).

After **no bgp fast-external-fallover** has been configured, the interface flap no longer causes immediate loss of the EBGP session, as illustrated in Listing 2. The EBGP sessions are disconnected only after the BGP hold timer expires (note the 20-second difference between the interface flap and BGP hold timer expiration in Listing 2)[^BT].

[^BT]: If needed, you can fine-tune the BGP timers with the **neighbor *address* timers *keepalive holdtime*** router configuration command; it's best if you use [BGP session template](/2008/01/bgp-essentials-peer-session-templates/) to ensure consistent behavior toward all neighbors.

{{<cc>}}Listing 2: Interface flap no longer causes an EBGP session loss{{</cc>}}
```
23:43:05.702: %LINEPROTO-5-UPDOWN: Line protocol on Interface Serial1/2, changed state to down
23:45:26.650: %BGP-5-ADJCHANGE: neighbor 192.168.2.1 Down BGP Notification sent
23:45:26.654: %BGP-3-NOTIFICATION: sent to neighbor 192.168.2.1 4/0 (hold time expired) 0 bytes
```
