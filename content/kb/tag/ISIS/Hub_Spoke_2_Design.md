---
kb_section: ISIS
minimal_sidebar: true
pre_scroll: true
title: IS-IS on Multi-Access Hub-and-Spoke Subnets
url: /kb/tag/ISIS/Hub_Spoke_Design/
date: "2008-12-04 07:02:00"
tags: [ IS-IS ]
is-is_tag: hub
---
When you configure IS-IS on a multi-access WAN interface (a serial interface configured with Frame Relay encapsulation, an ATM interface, or a multipoint subinterface), it models the WAN interface as a broadcast multi-access LAN network. IS-IS assumes that:

- It can use broadcasts to discover neighbors with the IS-IS hello messages;
- A Designated Intermediate System (DIS) will be elected to represent the IP subnet as a network LSP.

{{<note>}}

Running IS-IS on a multi-access WAN interface is almost identical to running OSPF in broadcast mode.

{{</note>}}

Unlike OSPF operating in broadcast mode, the Cisco IOS implementation of Integrated IS-IS does not assume that all routers connected to the IP subnet can reach each other directly, but computes correct IP next-hops based on actual neighbor adjacencies.

If you want to use IS-IS on a partially meshed WAN network, you have to make sure that:

1.  Broadcasts get propagated across all virtual circuits.
2.  The router that is elected DIS has direct connectivity to all other routers connected to the same subnet.

To satisfy these requirements, use the following configuration steps:

- Configure each Frame Relay PVC manually on the multi-access interface with the **frame-relay map clns** ***dlci*** **broadcast** interface configuration command.

{{<note>}}

You must configure a Frame Relay map for each DLCI you want to use. IS-IS cannot auto-discover new DLCIs.

{{</note>}}

- Increase the DIS election priority of the hub router(s) with the **isis** **priority** ***number*** interface configuration command. Set the DIS election priority on non-hub routers to zero to ensure they can never become DIS.

{{<note warn>}}

Election of a DIS that does not have direct DLCIs to all other routers in the same subnet results in partial connectivity over the WAN subnet.

{{</note>}}

{{<note info>}}

IS-IS generates correct next-hops based on actual IS-IS adjacencies. No extra configuration steps are necessary to establish end-to-end connectivity once the IP routing table is computed.

{{</note>}}

### More Details

- [Missing routes when running IS-IS over hub-and-spoke subnets](/kb/tag/ISIS/Hub_Spoke_Troubleshooting/)
- [IS-IS on hub-and-spoke subnets: sample configuration](/kb/tag/ISIS/Hub_Spoke_Example/)
