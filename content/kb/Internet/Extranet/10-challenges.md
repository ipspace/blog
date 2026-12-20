---
kb_section: Extranet
minimal_sidebar: true
pre_scroll: true
title: Classic Extranet Challenges
date: 2009-01-07 06:38:00+0100
---
Traditional extranets (IP networks implemented between organizations) usually suffer from IP addressing issues caused by widespread use of private IP addressing. Almost all enterprise networks use private IP addresses internally (due to a shortage of public IP addresses, it's impossible to get them for internal use), resulting in frequent address overlaps (for example, many enterprise networks use the IP subnet 10.0.1.0/24). A classic extranet cannot support hosts with overlapping addresses; the organizer of the extranet is thus forced to give an address range to each participant (Figure 4).

{{<figure src="/kb/Internet/Extranet/ClassicExtranetAddressing.png" caption="Figure 4: Centrally enforced private IP addressing in an extranet">}}

In most cases, the extranet participants need access to the extranet services from deep within their networks. While you could invent clever routing schemes in which the IP addresses allocated to each participant would be spread around the network, the most common solution involves NAT between the participant's internal network and the extranet. If the extranet provider uses private IP addresses on the servers offering the extranet services, those addresses might clash with the addresses used in the participant's network, requiring dual NAT configuration (Figure 5).

{{<figure src="/kb/Internet/Extranet/ExtranetCustomerNAT.png" caption="Figure 5: Participant-side NAT in an extranet with centralized private IP addressing">}}
