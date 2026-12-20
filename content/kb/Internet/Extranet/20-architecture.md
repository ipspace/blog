---
kb_section: Extranet
minimal_sidebar: true
pre_scroll: true
title: MPLS VPN Architecture
date: 2009-01-07 06:38:00+0100
---
A flexible extranet solution has to satisfy two requirements:

* Existing networks of the extranet participants have to be integrated seamlessly with the extranet routing.
* NAT is inevitable due to widespread use of private IP addresses and resulting address overlap in participants' networks.

{{<note>}}

Even though most MPLS documents claim that you can implement extranets with *overlapping VPN* topology, these texts usually decide to ignore the address overlap issues.

{{</note>}}

You can achieve maximum flexibility if you isolate each extranet participant in an independent routing instance with its own IP routing table and routing protocol. MPLS VPN technology uses the term *virtual routing and forwarding (VRF) table* for a routing instance; you would have to create a VRF for each participant on the extranet (*exCore*) router as shown in Figure 6. The extranet server will be reachable through the global IP routing table.

{{<figure src="/kb/Internet/Extranet/VRFSetup.png" caption="Figure 6: Virtual routing tables on the exCore router">}}

The *exCore* router will also perform all NAT functions needed in the extranet. A global NAT rule will define the translation of outside (server's) addresses. Each VRF will have another rule defining the translation of inside (client's) addresses, as illustrated in Figure 7.

{{<figure src="/kb/Internet/Extranet/VRFNAT.png" caption="Figure 7: Network Address Translation in virtual routing tables on exCore router">}}
