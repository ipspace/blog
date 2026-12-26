---
kb_section: DCFabric
minimal_sidebar: true
title: "Flow-Based Forwarding"
url: /kb/DCFabric/40-flow-based/
---
Also known as controller-based fabric, this architecture uses dumb(er) switches that perform packet forwarding based on instructions downloaded from the central controller(s). The instructions might be control-plane driven (L3 routing tables downloaded into the switches) or data-plane driven (5-tuples downloaded into the switches to enable per-flow forwarding).
<!--more-->
The controller-based approach is ideal for protocol- and architecture prototyping (which was claimed to be the primary use case for [OpenFlow](/tag/openflow)), and architectures with hub-and-spoke traffic flow (wireless controllers), but has yet to be seen to scale in large any-to-any networks.

## More Information

- [Forwarding Models in OpenFlow Networks](/2013/10/forwarding-models-in-openflow-networks/) describes the control-plane-driven and flow-driven forwarding models.
- [OpenFlow Fabric Controllers Are Light-Years Away from Wireless Ones](/2013/09/openflow-fabric-controllers-are-light/) explains why wireless controllers aren't a good proxy for fabric controllers.
- [Big Cloud Fabric: Scaling OpenFlow Fabric](/2015/02/big-cloud-fabric-scaling-openflow-fabric/) describes what it took to make a controller-based fabric scale.
- Explore the [OpenFlow Basics](/series/openflow_101/) series for more details.
