---
url: /2011/04/openflow-11-in-hardware-i-was-wrong/
title: "OpenFlow 1.1 in Hardware: I Was Wrong (Again)"
date: "2011-04-29T07:29:00.001+02:00"
tags: [ SDN, switching, OpenFlow ]
---
Earlier this month [I wrote](/2011/04/what-is-openflow/) "*we'll probably have to wait at least a few years before we'll see a full-blown hardware product implementing OpenFlow 1.1.*" (and probably repeated something along the same lines during the [OpenFlow Packet Pushers podcast](https://packetpushers.net/podcasts/heavy-networking/hn040-upending-networking/)).

I was wrong (and I won't split hairs and claim that an academic proof-of-concept doesn't count). Here it is: [@nbk1](https://twitter.com/nbk1) pointed me to a [100 Gbps switch implementing the latest-and-greatest OpenFlow 1.1](https://web.archive.org/web/20111129123735/http://groups.geni.net/geni/attachment/wiki/GEC10DemoSummary/UQAM-Openflow-Genidemo-Poster_V_1.0.pdf?format=raw) (archived).
<!--more-->
The trick lies in the [NP-4 network processors from EZchip](https://web.archive.org/web/20110502180110/http://www.ezchip.com/p_np4.htm) (archived). These [amazing beasts](https://web.archive.org/web/20140102192344/http://www.ezchip.com/Images/pdf/NP-4_Short_Brief_online.pdf) (archived) are powerful enough to handle the linked tables required by OpenFlow 1.1; the researchers "just" had to implement the OpenFlow API and compile OpenFlow TCAM structures into NP-4 microcode.

I have to admit I'm impressed (and as some people know, [that's not an easy task](https://web.archive.org/web/20110310093044/http://www.douglasgourlay.com/blog/2010/10/on-gestalt-its-netfield-dat/) (archived)). It doesn't matter whether the solution can handle full 100 Gbps or what the pps figures are; they got very far very soon using off-the-shelf hardware, so it shouldn't be impossibly hard to repeat the performance and launch a commercial product. The only question is the price of the NP-4 chipset (including the associated TCAM they were using) -- can someone build a reasonably priced switch out of that hardware?

Along the same lines: would anyone know which vendors/products are using the NP-4 chips? That information might give us some insight into how pricey an NP-4-based switch could be.
