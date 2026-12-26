---
kb_section: DCFabric
minimal_sidebar: true
title: "Hybrid Architectures"
url: /kb/DCFabric/50-hybrid/
---
Some implementations appear to be using one of the architectures from the outside but actually use a different architecture internally. For example, the stackable switches from Juniper use VCCP (an IS-IS-like protocol) internally to distribute MAC address reachability information.
<!--more-->
A stack of Juniper switches is thus a combination of independent devices (linecard protocols like LACP are run locally) and a centralized control- and management plane (routing protocols are run on one switch in the cluster). A similar approach was also used in Juniper’s QFabric architecture.

## More Information

- [Finally: Juniper Supports a Leaf-and-Spine Virtual Chassis](/2013/11/finally-juniper-supports-leaf-and-spine/) describes how the Junos Virtual Chassis grew from a stack of switches into a leaf-and-spine fabric.
- The QFabric series starts with [QFabric Part 1 -- Hardware Architecture](/2011/09/qfabric-part-1-hardware-architecture/), and continues with the [control plane](/2011/09/qfabric-part-2-control-plane-overview/), [forwarding](/2011/09/qfabric-part-3-forwarding/), and [Spanning Tree Protocol](/2011/10/qfabric-part-4-spanning-tree-protocol/) details.
- [QFabric Behind the Curtain: I Was Spot-On](/2012/09/qfabric-behind-curtain-i-was-spot-on/) compares my predictions with what a test QFabric environment revealed.
