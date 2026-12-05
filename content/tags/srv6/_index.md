---
title: SRv6
description: "Segment Routing over IPv6 (SRv6): a solution in search of a problem? Why it makes little sense and how it compares with SR-MPLS."
page_title: Segment Routing over IPv6 (SRv6)
minimal_sidebar: true
layout: custom
sidebar_box: sw
---
Segment Routing over IPv6 (SRv6) is mostly a solution in search of a problem, reimplementing source routing with various forms of IPv6 extension headers. Not surprisingly, its vocal proponents sell it as the ultimate solution to all networking problems.

{{<figure src="/images/srv6-white.png">}}

### {{<plushy confused>}}Is It Useful?

Is it useful to have yet another tunneling mechanism with source routing capabilities? Here are a few thoughts:

{{<series-listing tag="intro">}}

### {{<plushy angry>}}No, It Is Not

Quite a few people (myself included) came to the conclusion that SRv6 makes little sense:

{{<series-listing tag="rant">}}

### {{<plushy idea>}}SRv6 Configuration Tips

Here's what I figured out when developing _netlab_ SRv6 configuration templates:

{{<series-listing tag="config" weight="yes">}}

### Potential Use Cases

A few people (besides vendor Distinguished Marketing Engineers) have proposed potentially interesting SRv6 use cases:

{{<series-listing tag="use">}}

Still want to try out SRv6? 

{{<series-listing tag="lab">}}

### {{<plushy master>}}More Information

* We [implemented SRv6 in _netlab_](https://netlab.tools/module/srv6/). You can try it out on Cisco IOS XE, Cisco IOS XR, FRRouting, Junos, and Nokia SR Linux.
* Browse [_netlab_ SRv6 integration tests](https://github.com/ipspace/netlab/tree/dev/tests/integration/srv6) and [SRv6 examples](https://github.com/ipspace/srv6-examples) for sample lab topologies.
* Watch the [Segment Routing Introduction](https://my.ipspace.net/bin/list?id=SR101) videos by [Jeff Tantsura](https://datatracker.ietf.org/person/jefftant.ietf@gmail.com)
* [Tiziano Tofoni](https://www.linkedin.com/in/tiziano-tofoni-1361759/) covered SRv6 basics in his [ITNOG10 workshop presentation](https://www.itnog.it/itnog10/files/TRaining_Segment%20Routing%20ITNOG%202026%20april%2020_signed.pdf)
* [@eldananivas](https://github.com/eldaninavas) collected numerous SRv6-related links into an [open-source SRv6 knowledge base](https://srv6.md/).

{{<series-listing title="Blog Posts I Forgot to Categorize" notag="yes">}}
