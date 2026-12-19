---
kb_section: OSPFDefault
minimal_sidebar: true
pre_scroll: true
title: Summary
date: 2008-07-01 08:00:00+0200
---
Default routing in OSPF is no less complex than other features of this lovely routing protocol. Unlike many other routing protocols, the default route (IP prefix 0.0.0.0/0) cannot be redistributed into OSPF, but rather has to be configured manually with the **default-information originate** router configuration command.

An AS boundary router (ASBR) can advertise the OSPF default route unconditionally (even if it has no default route), based on the presence of the default route in the IP routing table (equivalent to redistributing the default route into OSPF), or based on the presence of a major network in the IP routing table.

Stub areas and NSSA areas have their own default routes independent of the network-wide default routes. (Network-wide default routes are always advertised as external routes, and thus by definition are prohibited from entering stub or NSSA areas.) Area border routers (ABRs) advertise inter-area default routes in stub areas and might advertise NSSA external (type-7) or inter-area default routes in NSSA areas.

The advertisement of a default route into NSSA areas has to be configured manually and is mandatory for proper operation of an OSPF network; routers within an NSSA area are unable to reach external destinations without an NSSA default route.

## More to Explore

* [Install default route with PPP](/2007/11/install-default-route-with-ppp/)
* [DHCP-based static routes](/2007/08/dhcp-based-static-routes/)
* [DHCP response sets the default route](/2007/06/dhcp-response-sets-default-route/)
* [Track the DHCP default route](/2008/03/track-dhcp-default-route/)
* [OSPF default route based on IP SLA](/2008/01/ospf-default-route-based-on-ip-sla/)
* [BGP default route advertising](/2007/11/bgp-default-route/)
* [More OSPF hints and tips](/tag/ospf/)

## Get Hands-On Experience

There are no OSPF lab exercises, but the [Multilevel IS-IS Deployments](https://isis.bgplabs.net/advanced/1-multilevel/) exercise shows you how IS-IS level-1 routers get the default route from the level-1-2 routers (the IS-IS equivalent of the default route in an OSPF stub area).