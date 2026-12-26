---
kb_section: DCFabric
minimal_sidebar: true
title: "Centralized Control Plane"
url: /kb/DCFabric/30-centralized/
---
**Summary**: These solutions use a single (usually redundant) management and control plane. Each device has an independent data plane managed by the single centralized control plane.

In this architecture (sometimes known as [stacking on steroids](/2010/10/multi-chassis-link-aggregation-stacking/)), numerous switches form a cluster collective and elect a single control plane (or [outsource the control plane functions to an external device](/2010/11/multi-chassis-link-aggregation-mlag/)) that controls the whole cluster. The cluster of devices appears as a single control- and management-plane entity to the outside world. It’s managed as a single device, has a single configuration, a single instance of STP and one set of routing adjacencies with the outside world.
<!--more-->
**Examples**: stackable switches, Juniper’s virtual chassis, HP’s IRF, Cisco’s VSS, well-implemented OpenFlow controllers like Big Cloud Fabric

The switch cluster architectures cannot cope well with splits from the central brains. Cisco’s VSS reloads the primary switch when it detects a split-brain scenario; HP’s IRF and Juniper’s virtual chassis disable the switches that lose cluster quorum.

While vendors like to talk about all-encompassing fabrics, the current implementations [usually limit the number of high-end devices in the cluster to two or four](/2010/10/multi-chassis-link-aggregation-stacking/) (Cisco’s VSS and [HP’s IRF](/2011/01/intelligent-redundant-framework-irf/)).

Furthermore, most implementations of this architecture still limit the switch clusters to devices of the same type (exception: Juniper Virtual Chassis and Virtual Chassis Fabric can use different switch models in the same fabric).

As you cannot combine access- and core-layer switches into the same fabric, you still need MLAG between the access and the core layer.

At the moment, all centralized control plane implementations (including OpenFlow controller-based ones) are either proprietary or use non-standard protocol extensions implemented by a single vendor.

**More information:**

- [Multi-chassis link aggregation with Borg architecture](/2010/10/multi-chassis-link-aggregation-stacking/) (also describes the split brain problems)
- [Analysis of HP’s IRF](/2011/01/intelligent-redundant-framework-irf/)
- [Analysis of Juniper’s Virtual Chassis with XRE200 control engine](/2010/11/multi-chassis-link-aggregation-mlag/)
