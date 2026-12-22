---
date: 2013-08-09T07:13:00.000+02:00
tags: [ data center, workshop, ARP, fabric, IP routing ]
title: Optimal Layer-3 Forwarding with Active/Active VRRP (Enterasys Fabric Routing)
url: /2013/08/optimal-layer-3-forwarding-with/
---
Enterasys implemented [optimal layer-3 forwarding](/2012/05/does-optimal-l3-forwarding-matter-in/) with an interesting trick: they support VRRP like any other switch vendor, but allow you to make all members of a VRRP group active forwarders regardless of their status.

Apart from a slightly more synchronized behavior, their implementation doesn't differ much from [Arista's Virtual ARP](/2013/05/optimal-l3-forwarding-with-varp-and/), and thus shares the same [design and deployment caveats](/2013/06/arista-eos-virtual-arp-varp-behind/).

For more information, watch the [Fabric Routing](https://my.ipspace.net/bin/get?watch=yes&id=2.2%20-%20Fabric%20Routing.mp4) video from the [Enterasys Robust Data Center Interconnect Solutions](https://my.ipspace.net/bin/list?id=Enterasys) webinar.
<!--more-->
{{<jump>}}
[Watch the video](https://my.ipspace.net/bin/get?watch=yes&id=2.2%20-%20Fabric%20Routing.mp4)
{{</jump>}}
