---
bgp-sp_tag: ixp
date: 2018-03-28 11:19:00+02:00
series: bgp-sp
tags: [ VXLAN, Internet, WAN, BGP ]
title: Could We Build an IXP on Top of VXLAN Infrastructure?
url: /2018/03/could-we-build-ixp-on-top-of-vxlan/
---
Andy sent me this question:

> I'm currently playing around with BGP & VXLANs and wondering: is there anything preventing from building a virtual IXP with VXLAN? This would be then a large layer 2 network - but why have nobody build this to now, or why do internet exchanges do not provide this?

There was at least one IXP that was running on top of VXLAN. I wanted to do a podcast about it with people who helped them build it in early 2015 but one of them got a gag order.
<!--more-->
In the meantime, several IXPs deployed VXLAN in production including:

- INEX (they also [open-sourced their management software](https://www.ixpmanager.org/)) -- pointer provided by Anonymous, more information from Nick Hillard in the comments;
- [LONAP](https://www.lonap.net/) -- pointer provided by Blake, more information from Will Hargrave in the comments;
- [Equinix](https://chinog.org/wp-content/uploads/2016/05/6.-VXLAN-Deployment-in-IX-Fabrics.pdf) in several metro fabrics.

{{<note info>}}Want to know why you need L2 network to run an IXP? I [wrote about that in 2012](/2012/07/why-do-internet-exchanges-need-layer-2/).{{</note>}}

> This leads me to another topic: IXPs are mostly local, nobody did yet span up one layer 2 VLAN throughout whole America or Europe. I've tried finding some information, but I don't know what I am missing. What prevents somebody from building such a large layer 2 network?

Point-to-point layer-2 networks spanning continents have been a reality since (at least) Frame Relay days, and there's at least one [SP offering L2-over-VXLAN](/2017/06/packet-fabric-on-software-gone-wild/) across US and they might be using EVPN as the control plane. The trick to make these things work is to keep the L2 domain small and to [minimize the impact of potential stupidities or bad hair day](/2012/07/the-difference-between-metro-ethernet/) on either customer network or transport infrastructure.

Large L2 domains spanning continents or countries? It has been tried many times before, and failed miserably every single time. I'm positive someone will try to do it again now that you can [move VMs across the continent](/2015/02/before-talking-about-vmotion-across/).

> Of course, latency may be an issue, but if you have a quite flat design STP should not be your problem ...

How about the fact that a single endpoint could bring down the whole network with a broadcast storm? All it takes is a broken NIC.

Keep in mind that even the regular broadcast caused by ARP gets so damaging in large L2 domains that people like AMS-IX had to deploy [ARP Sponge](https://web.archive.org/web/20170809145440/https://ams-ix.net/technical/specifications-descriptions/controlling-arp-traffic-on-ams-ix-platform) (archived) to limit its damage.

**Long story short**: Friends don't let friends build large layer-2 domains, more so if the said domain spans more than a single site. Or as Ethan Banks said once, [nuked earth is not a nice sight](/2011/09/large-scale-bridging-nuked-earth/).

### Want to Know More?

- Lukas Krattiger and myself will talk about multi-site and multi-pod data center fabrics (and how to build them in a relatively sane way) in another live session of [Leaf-and-Spine Fabric Architectures](https://www.ipspace.net/Leaf-and-Spine_Fabric_Architectures) webinar on March 29{{<sup>}}th{{</sup>}};
- You'll find even more information about data center fabrics in the [Designing and Building Data Center Fabrics](https://www.ipspace.net/Designing_and_Building_Data_Center_Fabrics) online course;
- Dinesh Dutt will talk about EVPN-with-VXLAN details in the second part of [EVPN Technical Deep Dive](https://www.ipspace.net/EVPN_Technical_Deep_Dive) webinar on April 5{{<sup>}}th{{</sup>}}.
