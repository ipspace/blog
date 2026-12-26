---
kb_section: DCFabric
minimal_sidebar: true
title: "Independent Devices"
url: /kb/DCFabric/20-independent/
---
**Summary**: Each device has its own independent management, control, and data planes.

Each switch operates independently and remains a separate management and configuration entity. This approach has been used for decades in building the global Internet and thus has proven scalability. It also has well-known drawbacks (a large number of managed devices) and usually requires thorough design to scale well.
<!--more-->
A business-as-usual approach using Spanning Tree Protocol (STP) does not work well with large layer-2 domains commonly deployed in virtualized data centers. A data center fabric using independent devices has to replace STP with a more scalable alternative. Solutions using exclusively layer-2 technologies include standard technologies (TRILL and SPB -- 802.1aq); Cisco’s FabricPath and Brocade’s VCS are proprietary alternatives. Recently vendors focused on MAC-over-IP transport using VXLAN encapsulation and a proprietary or standard EVPN-based control plane.

As long as access-layer switches use STP to discover forwarding loops, the data center fabric must support multi-chassis link aggregation ([MLAG](/tag/link-aggregation/)) to optimize bandwidth utilization.

**Examples**:

- Cisco’s Nexus switches (including 3000, 5500, 7x00 and 9000 series)
- Arista EOS
- Juniper switches when not configured as a Virtual Chassis or Virtual Chassis Fabric
- Brocade’s VCS fabric
- Dell switches
- Switches running Cumulus Linux

**More information:**

- [STP integration in TRILL- or FabricPath-based fabrics](/2011/03/trillfabric-path-stp-integration/)
- [STP integration with Brocade’s VCS fabric](/2011/05/ignoring-stp-be-careful-be-very-careful/)
- [Brocade’s VCS uses TRILL data plane and proprietary control plane](/2011/03/dont-lie-about-proprietary-protocols/)
- [Load balancing in Brocade’s VCS fabric](/2011/04/brocade-vcs-fabric-has-almost-perfect/)
