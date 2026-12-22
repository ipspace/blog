---
date: 2007-12-14T07:06:00.002+01:00
tags: [ MPLS VPN, WAN, LAN ]
title: Making the Case for Layer 2 and Layer 3 VPNs
url: /2007/12/layer-2-or-layer-3-vpn-services/
rescued: 2026-12-18 08:00:00
---
Occasionally someone would try to persuade me that the Layer 2 VPN services are like aspirin (you know, totally harmless, plus it could get rid of all your headaches). OK, that might be true if you take the Layer 2 VPN offering as a pure transport solution and plug in an extra router (sometimes also called a layer-3 switch by marketing people) between the Service Provider's Ethernet (or whatever they give you) and your LAN. But there are people who don't know the details and plug the SP Ethernet straight into their L2 switch … and things might even work for a while … until the whole network collapses.  
<!--more-->
In my opinion, we need both L2 and L3 VPN services, but it's important that they are positioned and deployed correctly. You can read more about my views on this topic in the _Making the case for Layer 2 and Layer 3 VPNs_ article I wrote in 2007.

{{<st_rescue year="2007" title="Making the case for Layer 2 and Layer 3 VPNs">}}

The common wisdom a few years ago was that Frame Relay and ATM were dead and that anyone trying to offer a serious Virtual Private Network (VPN) service should be offering Layer 3 VPNs (usually in the form of an MPLS VPN).

Equipment manufacturers have started promoting Layer 2 VPNs recently, increasing the confusion within some service providers that now have to decide what service to offer to their customers. As always, the right answer is: Listen to your customers, find a solution that matches their expectations, help them get the most out of the solution, and deliver it reliably.

Before the explosion of IP-based VPNs based on Multiprotocol Label Switching (MPLS) or IP Security (IPSec), almost all service providers (excluding the pure Internet Service Providers) were offering Layer 2 virtual circuit services implemented with Frame Relay or ATM technologies. Some providers decided early to climb up the value chain and offer managed router services, effectively providing end-to-end IP connectivity to their customers (most often LAN-to-LAN, but some even provided dial-in access).

For these service providers, the migration to IP-based VPNs was simple, as they already had the necessary IP routing skills and understood the customer environment. The providers that didn't make that early migration needed to make the following realizations:

- Previously they had provided point-to-point transport (bit pipes); now they were providing the very core of the customer's network.
- End-to-end convergence and backup plans were previously the customer's problem; now they were the service provider's responsibility.
- If they wanted to offer IP-based services, they needed to have in-depth IP knowledge in their design, deployment, and operations teams.

Some of the more traditional service providers have ignored these facts and failed miserably. I've seen service providers offering point-to-point IP services (emulating virtual circuits with IP) or supporting only static routes and connected subnets (which also meant they couldn't answer the simple question of how they planned to provide a backup for the primary access link). For these service providers, the newly introduced Layer 2 VPNs seemed like a panacea; they could continue ignoring the IP world and offer what they know best -- Layer 2 services.

Unfortunately, the world is not flat, and Layer 2 services cannot cover the needs of an entire network. This fact has been proven time and again in networks that used wide area network (WAN) bridges 15 years ago (and crashed) or in environments where switches without Layer 3 capabilities were used) to replace routers. To provide a stable, reliable, scalable network, you need both Layer 2 services to provide transport and Layer 3 services to segment the network into manageable isolated chunks.

### Implementing True Service Convergence on a Single Core

On the other hand, there are situations where Layer 2 transport is the only solution. Customers often use legacy equipment that has Frame Relay or ATM uplinks (in some cases, the really old boxes have only an X.25 port), and these needs have to be addressed as well. Some customers still run non-IP protocols in an Ethernet environment.

If you want to implement true convergence of all your services onto a single core infrastructure, your core network should support the transport of public IP, private IP (VPN), as well as a number of legacy Layer 2 WAN and LAN technologies (for example, with Any Transport over MPLS -- AtoM). Unless you decide that your core network will be built with Wavelength Division Multiplexing (WDM), you have to offer IP-based Layer 2 and Layer 3 VPN services (using ATM in the core is simply too expensive when compared to IP-based solutions). Most often, the core technology of choice would be MPLS.

{{<note update>}}
**2026-12-18**: VXLAN and SRv6 encapsulations are viable alternatives to MPLS. Several service providers also offer managed SD-WAN services to implement layer-3 connectivity.
{{</note>}}

Whatever you decide to offer your customers, be honest with them. If you're providing an end-to-end LAN-to-LAN solution, use a Layer 3 service (an MPLS- or IPSec-based VPN). If you decide not to offer a Layer 3 service, but provide a site-to-site Layer 2 transport infrastructure (virtual circuits or bridged LAN-to-LAN traffic), that's fine -- as long as you're not trying to persuade customers that they can plug your LAN cable straight into their Layer 2 switches on every site and have a reliably running network.
