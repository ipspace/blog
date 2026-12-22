---
date: 2013-01-08T07:25:00.000+01:00
tags: [ link aggregation, data center, workshop, fabric ]
title: Link Aggregation with Stackable Data Center Top-of-Rack Switches
url: /2013/01/link-aggregation-with-stackable-data/
---
Tomas Kubica made [an interesting comment](/2012/11/stackable-data-center-switches-do-math/#c4254865332350305551) on my [*Stackable Data Center Switches*](/2012/11/stackable-data-center-switches-do-math/) blog post: "*Suppose all your servers have 4x 10G port and you bundle them to LACP NIC team \[...\] With this stacking link is not going to be used for your inter-server traffic if all servers have active connections to all nodes of your ToR stack.*" While he's technically correct, the idea of having four 10GE ports on each server just to cater to the whims of stackable switches is somewhat hard to sell.
<!--more-->
However, his comment made me think about the link aggregation behavior between the ToR switches and core (or spine) switches.

I was too tired of writing to write another blog post and decided to [produce a short video](https://my.ipspace.net/bin/get/DCFabric/X1%20-%20Link%20Aggregation%20with%20Stackable%20Data%20Center%20Switches.mp4?doccode=DCFabric).

{{<figure src="/2013/01/s400-Link+Aggregation+with+Stackable+Data+Center+Switches+-+Snapshot.png" link="https://my.ipspace.net/bin/get/DCFabric/X1%20-%20Link%20Aggregation%20with%20Stackable%20Data%20Center%20Switches.mp4?doccode=DCFabric">}}

And here's the summary for [differently-attentive](/2010/03/qppb-in-mpls-vpn/#c6148862803422882475):

- All stackable technologies that present multiple ToR switches as a single LACP/STP/routing entity have the same problem. These technologies include Juniper's Virtual Chassis, HP's IRF and Brocade's VCS fabric.
- There must be a single port channel between the whole stack and the spine layer; otherwise, STP blocks some of the uplinks.
- Flow of northbound traffic is usually optimal.
- Southbound traffic (toward the servers) will arrive at the wrong ToR switch with a probability of (N-1)/N where N = the number of ToR switches in a stack.
- All misdirected southbound traffic will traverse intra-stack links (see the [original blog post](/2012/11/stackable-data-center-switches-do-math/#comments) for details).
- Worst-case scenarios include iSCSI arrays or database servers reachable through the spine layer.

### More Information

You probably know all this by now, but here it is for the newcomers (warmly welcome!):

- You'll find numerous fabric design guidelines in the [Clos Fabrics Explained](https://www.ipspace.net/Clos_fabrics_explained) webinar.
- Port densities and fabric behavior of almost all data center switches available from nine major vendors are described in the [Data Center Fabrics](https://www.ipspace.net/Data_Center_Fabrics) webinar.
