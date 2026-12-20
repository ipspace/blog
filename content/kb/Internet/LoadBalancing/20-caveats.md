---
kb_section: LoadBalancing
minimal_sidebar: true
pre_scroll: true
title: Load-Balancing Caveats
date: 2006-11-01 08:00:00+0100
---
Before moving to the advanced scenario deploying MPLS traffic engineering, it's worth revisiting the major Cisco IOS load-balancing caveats that apply even to a perfectly symmetrical scenario from the previous section:

* Without Cisco Express Forwarding (CEF), load-balancing is performed based on *destination prefix* only. In the scenario from Figure 2, destination-only load-balancing is useless, as there is a single destination prefix.
* By default, CEF (enabled with **ip cef** global configuration command) performs *source-destination pair* based load-balancing. Source and destination IP addresses are [hashed together in a 4-bit value](/2006/10/cef-per-destination-load-sharing/) that is used to [select one of the potential outgoing paths](/2006/10/cef-load-sharing-details/). This guarantees that all the traffic between a pair of IP hosts will flow over the same path.
* You can configure *per-packet CEF load-balancing* with the **ip load-sharing per-packet** interface configuration command.

{{<note>}}

Configuring per-packet load-balancing over high-speed WAN links will *reduce* the session throughput due to varying TCP transmission delay.

{{</note>}}

* In all designs where the router might route the packet back to the incoming interface (in our scenario, A1 would send half the packets back on the Ethernet LAN toward A2), you *have to* disable IP redirects with **no ip redirects** interface configuration command.

{{<note>}}

If you don't disable IP redirects when using CEF, all packets routed to the same interface will be sent to a slower switching method (fast switching or process switching).

{{</note>}}

* If you're not using CEF switching, make sure all packets are fast-switched with the **ip route-cache same-interface** interface configuration command.

{{<note update>}}
**2026-12-20**: The above recommendations are obviously platform- and software-release-specific. Check with your vendor and software release notes before relying on any particular implementation detail.
{{</note>}}
