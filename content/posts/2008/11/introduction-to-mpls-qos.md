---
date: 2008-11-17 06:31:00.001000+01:00
tags: [ QoS ]
title: 'MPLS QoS: Implementing the Best Model for Guaranteed Service'
url: /2008/11/introduction-to-mpls-qos/
rescued: 2026-12-18 08:00:00
---
An article I wrote in 2008 provided a high-level overview of the *pipe* and *hose* QoS models in the MPLS VPN environment, including a description of basic DiffServ QoS mechanisms available in an MPLS backbone.
<!--more-->

{{<st_rescue year="2008" title="MPLS QoS: Implementing the best model for guaranteed service">}}

Before you start offering MPLS QoS to your customers, you should carefully evaluate what you can reasonably provide and how the guarantees will fit into your overall service portfolio. There are two basic models of QoS offered by service providers running MPLS-based networks.

1.  **Pipe model -- or site-to-site QoS:** Similar to those offered on Frame Relay or ATM networks, this type of QoS is called the *pipe model* -- as you are providing the quality on a point-to-point virtual pipe linking two sites.
2.  **Hose method QoS:** Alternatively, you can offer QoS guarantees on inbound and outbound traffic for each site. For example, you promise to deliver 10 Mbps of traffic sent by site X regardless of the destination of the traffic. This approach is called the hose model.

Obviously, the hose model is less precise than the pipe model. For example, if a high-speed site sends a 100 Mbps video stream to a low-speed site, most of the traffic will be lost before being delivered to the low-speed site, yet it will do so without violating the QoS guarantees. The hose model is also harder to engineer, as it is more difficult to reliably predict where the traffic will actually go.

With the pipe model, traffic engineering tools similar to those used in Frame Relay or ATM networks can be used to ensure optimum network performance. The hose model cannot be engineered so precisely. Therefore, the hose model should be used for only a relatively small percentage of the overall traffic mix.

The choice of the pipe or hose QoS model depends heavily on the type of VPN service offered. The pipe model is ideal for point-to-point services, including Any Transport over MPLS (AToM), point-to-point VPN services, or hub-and-spoke MPLS VPN services with no direct inter-spoke communication. The hose model is the only viable model for any-to-any service, including full mesh MPLS VPN service, and most Virtual Private LAN (VPLS), Carrier Ethernet, or EVPN services.

### Implementing MPLS QoS

All MPLS QoS implementations use the differentiated services (DiffServ) model. Routers use three bits, called *Experimental* bits for historical reasons, in the MPLS header of each packet transported across the MPLS network to differentiate the traffic. This allows eight traffic classes to be implemented, though one is usually reserved for the default traffic class, leaving only seven actual classes. If you want to offer in-contract/out-of-contract QoS, similar to the DE bit in Frame Relay or the CLP bit in ATM, then only four traffic classes will remain, as one bit is needed for the out-of-contract indication. Four traffic classes should be enough to cover the needs of most service providers.

{{<note update>}}
**2026-12-18**: Some Service Providers are supposedly preferring SRv6 over MPLS encapsulation because the IPv6 header provides more QoS bits and the flow label.
{{</note>}}

The traffic classification is usually performed by the service provider edge routers (PE routers). These routers should measure the compliance of the customer traffic, sort the traffic into MPLS traffic classes, optionally mark the out-of-contract traffic, and drop excess traffic.

The easiest marking algorithm modifies the DiffServ Code Point (DSCP) value in the original IP packets. The packets are then transported across the MPLS network with MPLS experimental bits matching the value of the IP DSCP. This approach is called the *uniform* mode, as the MPLS experimental bits match the IP DSCP value.

In most cases, the customers that care about QoS want to retain their DSCP markings for end-to-end QoS control. To satisfy this request, PE routers have to measure the traffic and set the MPLS Exp bits directly. The MPLS markings are retained from the ingress PE router to the egress PE router, giving this method the name *short pipe* mode.

Advanced customers might want to retain flexibility and decide to set the in-contract/out-of-contract bits themselves like they used to do on Frame Relay or ATM networks. In these designs, the MPLS label-switched path (LSP) has to be extended to the ingress customer edge (CE) router; thus, this method is called *long pipe* mode.

Regardless of the way the MPLS experimental bits were set on the network edge, they can be used to sort packets into output queues with different QoS parameters or to implement selective drop for out-of-contract packets on oversubscribed links.

**Note:** Don't forget that most routers operate in uniform mode, unless configured otherwise, copying IP DSCP values in MPLS experimental bits. As soon as you implement differentiated queuing on your core links, you should mark all the inbound traffic on your network edges with an explicit value of MPLS experimental bits -- otherwise, non-paying customers will be able to hijack your high-priority queues.

### Conclusion

Improving QoS guarantees will help service providers differentiate themselves from their competitors. A few simple planning steps listed below will ensure that service providers are on the right track.

1.  Figure out what customers actually need. Copying competitors' models will not provide any advantage.
2.  Design a QoS offering based on the expected traffic flows of services. 

For example, if a Service Provider offers point-to-point services, the *pipe* model (guaranteeing end-to-end bandwidth or delay) is best. However, if customers want to have full-mesh VPN connectivity, it is better to use the *hose* model, which guarantees inbound and outbound bandwidth on each site.

Once the QoS service definitions have been decided, implementation can be started:

- **Map the QoS service offerings into MPLS traffic classes.** Remember, only three bits are available to mark traffic, and hardware implementation on networking gear might further limit the available choices.
- **Protect yourself.** Before configuring QoS mechanisms in the network core, ensure that regular customers cannot insert high-priority traffic into your network.
- **Configure queues and selective drop of out-of-contract traffic.** Determine in advance what traffic receives priority and what traffic needs to be dropped from your core links. Use the MPLS experimental bits to sort packets into output queues.
- **Configure metering and marking.** All inbound customer traffic should be marked or policed and metered.
