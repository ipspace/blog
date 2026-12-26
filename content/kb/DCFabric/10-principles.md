---
kb_section: DCFabric
minimal_sidebar: true
title: "The Principles"
url: /kb/DCFabric/10-principles/
---
Every forwarding device has three “planes”:
<!--more-->
**Management plane** interacts with the network operator (usually via CLI or web interface), network management systems (usually via SNMP), and other external entities (sometimes using NETCONF or other XML- or REST-based API). Management plane software configures the device and keeps track of current and saved device configuration.

The **Control plane** runs control protocols (LACP, LLDP, CDP, STP, ARP/ND, OSPF, BGP ...), exchanges network topology and reachability information with adjacent devices and uses the exchanged information (or information gleaned from the forwarded packets) to build *forwarding tables*, which are used to forward the frames/packets traversing the device.

**Data (forwarding)** plane uses the forwarding tables to forward layer-2 frames or layer-3 datagrams. The data plane might send packets it cannot process to the control plane (example: IP datagrams violating access lists) or extract information from forwarded packets and send that information to the control plane (dynamic MAC address learning).

**More information:** See [Management, Control, and Data Planes in Network Devices and Systems](/2013/08/management-control-and-data-planes-in/)

## Impact of Multi-Chassis Link Aggregation

Link Aggregation Group (LAG, defined in 802.3ad and 802.1AX) is a mechanism that allows Ethernet devices to use parallel links deployed for redundancy or load balancing purposes in an active-active configuration (without LAG, STP would disable some of the links). Redundant uplinks are commonly used for server attachments; multiple links between adjacent network devices are often used to increase the available bandwidth.

The 802.1AX standard defines link bundles between two adjacent devices. All networking vendors have implemented proprietary extensions to support *multi-chassis link aggregation* (MLAG).

Every fabric architecture should support MLAG. Architectures using a single control plane support MLAG by definition; all other architectures have to use proprietary mechanisms or standard protocols like ICCP or EVPN between devices terminating a MLAG bundle.

**More information**

- [Multi-chassis Link Aggregation Basics](/2010/10/multi-chassis-link-aggregation-basics/)
- [MLAG and hot potato switching](/2010/12/multi-chassis-link-aggregation-mlag-and/)
- [MLAG and load balancing](/2010/12/mlag-and-load-balancing/)
- More [link-aggregation related blog posts](/tag/link-aggregation/)
