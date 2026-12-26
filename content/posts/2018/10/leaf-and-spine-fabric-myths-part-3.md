---
date: 2018-10-18T07:52:00.000+02:00
tags: [ bridging, data center, fabric, IP routing ]
title: Leaf-and-Spine Fabric Myths (Part 3)
url: /2018/10/leaf-and-spine-fabric-myths-part-3/
---
Evil CCIE concluded his [long list of leaf-and-spine fabric myths](/2018/06/is-ebgp-really-better-than-ospf-in-leaf/#c4430946733793890437) (more in [part 1](/2018/10/leaf-and-spine-fabric-myths-part-1/) and [part 2](/2018/10/leaf-and-spine-fabric-myths-part-2/)) with a layer-2 fabric myth:

> Layer 2 Fabrics can't be extended beyond 2 Spine switches. I had a long argument with a $vendor guys on this. They don't even count SPB as Layer 2 fabric and so forth.

The root cause of this myth is the lack of understanding of what *layer-2*, *layer-3*, *bridging* and *routing* mean. You might want to revisit a few of my very old blog posts before moving on: [part 1](/2010/07/bridging-and-routing-is-there/), [part 2](/2010/07/bridging-and-routing-part-ii/), [what is switching](/2011/02/how-did-we-ever-get-into-this-switching/), [layer-3 switches and routers](/2012/08/is-layer-3-switch-more-than-router/).
<!--more-->
Ready? Let's go...

A **bridged** fabric relying on STP cannot have alternate paths between edge nodes (STP would block all but one of them). The usual trick to use is to make all spine switches appear as a single bridge to leaf switches using Link Aggregation (LAG) with LACP.

LACP was designed to be used between *a pair of adjacent devices*. To make it work across all spine switches, you need [multi-chassis LAG (MLAG)](/2010/10/multi-chassis-link-aggregation-basics/). Vendors using [independent control planes on spine switches](/kb/DCFabric/) usually don't support more than two switches in an MLAG cluster, resulting in the *two spines per fabric* myth. Vendors using a centralized control plane (= [stackable switches](/2012/11/stackable-data-center-switches-do-math/)) like HP IRF or Juniper Virtual Chassis don't have that limitation; a clear indication of how myopic some $vendor engineers can be.

Even more, some fabric solutions support LAG across more than two switches even when using independent control planes. The late Brocade was the first one I'm aware of; Juniper might be able to do something similar in EVPN deployments.

A **routed** fabric doesn't have the same limitations, as it relies on a routing protocol to find alternate paths, and (if needed) on various extensions to traditional routing protocols to prevent flooding loops.

A routed fabric could work on layer-3 (IP) and use an overlay technology (for example, VXLAN) to transport layer-2 frames across the fabric, or on layer-2 (routing based on MAC addresses) using a standard (TRILL, SPB) or proprietary (FabricPath, VCS Fabric) technology.

I covered all of these options in the [layer-2 fabrics](https://my.ipspace.net/bin/list?id=Clos#L2_FABRIC) section of the [Leaf-and-Spine Fabric Architectures webinar](https://www.ipspace.net/Leaf-and-Spine_Fabric_Architectures) and the [fabric architectures](https://my.ipspace.net/bin/list?id=DCFabric#ARCHITECTURES) part of the [Data Center Fabric Architectures webinar](https://www.ipspace.net/Data_Center_Fabrics).
