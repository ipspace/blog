---
date: 2007-12-11 07:43:00.002000+01:00
tags: [ traffic engineering ]
title: "MPLS Traffic Engineering Without a Link State Routing Protocol"
url: /2007/12/mpls-traffic-engineering-without-link/
---
You've probably heard the joke about the honest salesmen: it's not that they're lying; what they know isn't true. I had a similar problem recently: in the "[10 MPLS traffic engineering myths and half truths](/2007/12/ten-mpls-te-myths/)", I wrote "*Half-truth: MPLS TE only works with OSPF and IS-IS routing protocols*." Ivan Kuchin understood that as "You can run MPLS TE without OSPF or IS-IS." Although I haven't written that anywhere, I also thought that was the case ... so let me try to weasel out of this mess.
<!--more-->
I remember being involved in a situation years ago (around the 12.0T release) where someone wanted to use MPLS TE without IS-IS (which was the only supported protocol in those days), and somehow the solution was to set up tunnels using explicit paths, where you have to specify hop-by-hop IP addresses. When you think about it, it makes perfect sense: if you list every IP address in the path, there is no need for constraint-based path calculation (PCALC). However, as it turns out, the later additions to MPLS TE (loose source routing, address exclusion, inter-area MPLS TE, inter-AS MPLS TE) changed the IOS code sufficiently that even the hop-by-hop tunnels cannot be set up without operational OSPF or IS-IS:

- In order to have MPLS TE running on a router, you need an MPLS TE router-id, and you can only specify that in the OSPF or IS-IS routing protocol.
- Even though the hop-by-hop explicit path is static, the router wants to run PCALC for *every hop in the path*. If the next-hop IP address is not in the OSPF topology database, the router will not even try to set up the tunnel.

If you want to run MPLS TE in your network, you thus need to run OSPF or IS-IS, even though you might not want to use them for IP packet forwarding. For example, you could enable one of them only on the links actually used for MPLS TE and set the distance to 255 to prevent their routes from getting into the IP routing table (and I've tested it in the lab before writing this post).
