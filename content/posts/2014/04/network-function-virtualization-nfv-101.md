---
date: 2014-04-11T07:32:00.000+02:00
tags: [ SDN, workshop, cloud ]
title: Network Function Virtualization (NFV) 101
url: /2014/04/network-function-virtualization-nfv-101/
---
When I first heard about NFV, I thought it was just another [steaming pile of hype](/2011/03/open-networking-foundation-fabric/) designed to push the appliance vendors to offer their solutions in VM format. After all, we're past the hard technical challenges: [most appliances deserve to have an Intel Inside sticker](/2013/05/dedicated-hardware-in-network-services/), [performance problems have been addressed](/2013/04/virtual-appliance-performance-is/) (see [Intel DPDK](https://web.archive.org/web/20160313045639/https://01.org/sites/default/files/downloads/intel_dpdk_vswitch_040_gsg.pdf) (archived), [6WIND](/2012/02/6wind-solving-virtual-appliance/), [PF_ring](https://web.archive.org/web/20140524071857/http://www.ntop.org/products/pf_ring/) (archived) and [Snabb Switch](http://www.snabb.co/)), so what's stopping us from deploying NFV apart from stubborn vendors who want to sell hardware, not licenses?
<!--more-->
As I explained in the [Network Function Virtualization](https://my.ipspace.net/bin/get?watch=yes&id=5%20-%20Network%20Function%20Virtualization.mp4) part of my [SDN, OpenFlow and NFV for the Skeptics](https://www.ipspace.net/SDN,_NFV_and_OpenFlow_for_Skeptics) webinar, things are never as simple as they look:

- It's pretty easy to offer existing appliances in VM format. Most load balancer and firewall vendors got the message, and some of the software-only solutions have [impressive performance](https://www.f5.com/pdf/products/big-ip-virtual-editions-datasheet.pdf).
- [Building a cloud environment](https://www.ipspace.net/Designing_Private_Cloud_Infrastructure) that will allow you to deploy these appliances on demand is a no-brainer. If you're new to this game, buy a solution from VMware or Microsoft; if you have more experience, build your own open-source solution with OpenStack or CloudStack (like most service providers are doing).
- The real problem is the orchestration: mapping a new service request into VMs that have to be spun up, provisioning and configuration of those VMs, and service integration (inserting service VMs into the forwarding path).

As always, you could hack together your own solution to solve these challenges or engage a vendor offering an extensible service provisioning framework. If you read [my posts](/2013/05/tail-f-network-control-system-first/) on [Tail-f's NCS](https://web.archive.org/web/20140226214804/http://www.tail-f.com/networking-field-day-7-san-jose-ca/) (archived), you probably already know what [many NFV pilots](/2013/11/terastream-part-2-lightweight-4over6/) use as their orchestration solution.

{{<jump>}}
[Watch the NFV 101 video](https://my.ipspace.net/bin/get?watch=yes&id=5%20-%20Network%20Function%20Virtualization.mp4)
{{</jump>}}
