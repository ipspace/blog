---
kb_section: GracefulShutdown
minimal_sidebar: true
pre_scroll: true
title: Summary
date: 2007-12-01 08:00:00+0100
---
If you're aiming at achieving very high service availability, you should address all the weak spots that could increase the network downtime, one of them being abrupt router shutdown that disrupts routing protocols and causes packet loss during the network convergence phase.

The OSPF stub router advertisement described in RFC 3137 and implemented in IOS release 12.2(4)T helps you improve the service availability by rerouting the traffic around the router that you plan to shut down. The default action, configured with the **max-metric router-lsa** router configuration command, increases the inbound link costs advertised by the router in its LSA, resulting in increased path costs whenever the router appears as a transit router in the OSPF topology graph. The minimum-cost SPF tree computed by other routers should thus exclude the stub router if there is an alternate OSPF path to the destination. However, the OSPF stub router advertisement will not remove an OSPF path from the IP routing table; therefore you cannot use this feature to install backup routes learnt from another routing protocol or through floating static route configuration.

If your network design includes stub networks with multiple OSPF routers attached to them (for example, external IP subnets announced into OSPF as stub networks), you should use the **include-stub** option of the **max-metric router-lsa** configuration command to ensure the cost increase (and resulting topology change) of the stub networks.

Following the increase in link and (optionally) stub network costs, all routers in all the affected OSPF areas (all areas to which the router undergoing shutdown is attached) recalculate the OSPF topology. The increased link costs could lead to increased inter-area route costs (if the router on which you've configured **max-metric router-lsa** is an area border router), resulting in flooding of all inter-area LSAs.

If multiple AS boundary routers insert the same external IP prefix into the OSPF domain, you should use the **max-metric router-lsa external-lsa** configuration command on them. On the other hand, if an AS boundary router redistributes a large number of external IP routes into the OSPF topology, you should try to avoid using the **external-lsa** option, as it causes changes and flooding of all external LSAs advertised by the affected router.

## More to Explore

* [OSPF Stub Router Advertisement RFC](https://www.ietf.org/rfc/rfc3137.txt)
* [OSPF default route design scenarios](/2007/06/ospf-default-route-design-scenarios/)
* [OSPF conditional default route sample configuration](/2007/08/conditional-ospf-default-route-tested/)
* [How to disable the reload command](/2007/03/can-you-disable-reload-command/)
* [More OSPF tips](/tag/ospf/)
* [More Embedded Event Manager tips](/tag/eem/)

## Get Hands-On Experience

You can practice the same approach (shifting the traffic away from a device or a link before the maintenance) with other routing protocols in these free lab exercises:

* [Drain Traffic Before Node Maintenance](https://isis.bgplabs.net/feature/5-drain/) ([IS-IS labs](https://isis.bgplabs.net/))
* [BGP Graceful Shutdown](https://bgplabs.net/challenge/03-graceful-shutdown/) ([BGP labs](https://bgplabs.net/))
