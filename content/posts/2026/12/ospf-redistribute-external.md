---
title: "On Redistributing External OSPF Routes"
date: 2026-12-14 08:09:00+0100
tags: [ OSPF ]
ospf_tag: details
---
There must be dozens of CCIE prep documents out there explaining the nitty-gritty details of two-way route redistribution. The easiest way to get it done right with OSPF is to redistribute only *internal* OSPF routes into another routing protocol, as the routes originally coming from the other protocol would be *external* OSPF routes.

Cisco IOS has had that safeguard built in for ages; when you **redistribute** OSPF routes into another protocol, you have to specify *which types of OSPF routes* you want to redistribute, with *internal* being the default.
<!--more-->
Arista EOS developers took the same approach; I figured it out the hard way when writing the _netlab_ EOS [route redistribution](https://netlab.tools/module/routing_protocols/#routing-import) [template](https://github.com/ipspace/netlab/blob/6a790a0fa5e96d3964e6e01034405da76241c594/netsim/ansible/templates/routing/_redistribute.eos.j2). However, while I got it right for OSPF-to-IS-IS redistribution, I messed up OSPF-to-BGP redistribution, and because our integration tests never checked for that particular corner case, the mistake quietly lingered in our codebase for years until [@sdargoeuves](https://github.com/sdargoeuves) reported it. I decided to figure out the extent of the problem and [added external OSPF routes](https://github.com/ipspace/netlab/pull/4298) to the route redistribution integration tests.

All devices passed the modified tests, except Arista EOS (we knew about that), BIRD (no surprise), and Cisco IOS/XE (real surprise; more about that in another blog post). The route redistribution templates on all other devices (see *route import* column in the [BGP support table](https://netlab.tools/module/bgp/#platform-support) for the up-to-date list) worked as expected.

After fixing the EOS and BIRD templates, the next obvious question[^CBP] was: which platforms would *not* redistribute external OSPF routes without additional nerd knobs?

[^CBP]: And the crux of this blog post; sometimes I take the scenic route to get there

I could go through [all the configuration templates](https://github.com/ipspace/netlab/tree/6a790a0fa5e96d3964e6e01034405da76241c594/netsim/ansible/templates/routing) to answer that question, but that would be a waste of time in the brave new AI-powered world. Instead, I asked Claude to create a sample topology, generate device configurations from it, and explain how _netlab_ configures OSPF route redistribution.

>  Please create a per-device summary table describing whether the redistribution of OSPFv2/OSPFv3 routes into BGP, RIP, and IS-IS requires "match internal" or "match external" or an equivalent. Please do that by creating sample topologies and examining generated device configs. Whenever a group of devices (all IOS, all Junos) behave identically, please list just the parent device in the table.

Here are the summary results[^EM]. All other devices use a simple **redistribute ospf** command:

[^EM]: The emoji is mine; I haven't managed to persuade Claude to be that expressive yet.

| Device | BGP | RIP | IS-IS |
|---|:-:|:-:|:-:|
| Cisco IOS | M | M | M |
| Cisco IOS XR | M | – | [🤯](/2025/11/iosxr-redistribute-config-mess/) |
| Arista EOS | M | – | M |
| Cisco ASAv | M | – | – |
| BIRD | E | – | – |
| Junos | P | – | P |
| Nokia SR Linux | P | – | P |
| Nokia SR OS | P | – | P |
{.fmtTable}

**Legend:**:
* **M** = explicit `match internal external` (or equivalent keywords)
* **E** = equivalent policy listing OSPF route types
* **P** = protocol-only policy match

Takeaways:

* Most Cisco devices are careful with OSPF route redistribution (apart from the [XR blunders](/2025/11/iosxr-redistribute-config-mess/))
* Junos and Nokia SR OS/SR Linux use routing policies for route redistribution, and you can match the route *type* in the same policy term that matches the route *protocol*. Alas, without that extra check, they redistribute all OSPF route types.
* BIRD is extra picky -- to redistribute routes, you match on route *source* in its policies, and it has four different route sources for OSPF (intra-area, inter-area, external-1, external-2).
* It seems like everyone else just implemented something to have the route redistribution functionality without much thought about the impact of the default settings.

Thoughts? Comments? I'd love to hear them.
