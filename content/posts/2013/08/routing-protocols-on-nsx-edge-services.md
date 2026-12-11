---
date: 2013-08-27 09:27:00+02:00
dcbgp_tag: server
ospf_tag: trust
series: dcbgp
tags: [ OSPF, workshop, BGP, IP routing, overlay networks ]
title: Routing Protocols on NSX Edge Services Router
url: /2013/08/routing-protocols-on-nsx-edge-services/
---
VMware gave me early access to [NSX](/2013/08/what-is-vmware-nsx/) hands-on lab a few days prior to VMworld 2013. The lab was meant to demonstrate the basics of NSX, from VXLAN encapsulation to cross-subnet flooding, but I quickly veered off the beaten path and started playing with routing protocols in NSX Edge appliances.
<!--more-->
I won't bore you with the configuration process. Let's just say that I got [mightily annoyed with the mandatory mouse chasing skills](https://packetpushers.net/wp-content/uploads/2011/06/Clickity-Click-Click.mp3), confirmed every single [CLI-versus-GUI prejudice I ever got](/2013/07/fallacies-of-gui/), but nonetheless managed to get OSPF and BGP running on an NSX Edge appliance. Here's what I configured:

- OSPF routing process with area 0 on the external interface and route redistribution of connected routes into OSPF;
- BGP routing process with an IBGP neighbor and route redistribution of connected routes into BGP.

The fun started after I managed to log into the appliance console. You might find this printout familiar ;)

{{<figure src="/2013/08/s1600-NSX_OSPF_Interface.png">}}

How about this one?

{{<figure src="/2013/08/s1600-NSX_BGP_Single.png">}}

Here's another one to warm your heart:

{{<figure src="/2013/08/s1600-NSX_Show_IP_Route_Single.png">}}

As you can see, they still have plenty of work to do (example: the subnet length is missing in the BGP table printout), but the code is still a few months from being shipped, so I'm positive they'll fix the obvious gotchas in the meantime.

### Moving Beyond a Single Appliance

Time to deploy the second appliance to see whether all this fun stuff actually works (I couldn't add a physical router to a remote lab, could I?). Short summary: it does.

You can see an OSPF neighbor...

{{<figure src="/2013/08/s1600-NSX_OSPF_Neighbor.png">}}

... and a BGP neighbor.

{{<figure src="/2013/08/s1600-NSX_BGP_Neighbor.png">}}

If you wish you can inspect the OSPF database:

{{<figure src="/2013/08/s1600-NSX_OSPF_Database_2.png">}}

NSX Edge OSPF process inserts some funky stuff into the OSPF database (you might want to check how that impacts other OSPF gear before deploying NSX Edge in production environment) and it seems type-5 LSAs are not displayed (probably a bug).

The BGP table has prefixes from both appliances...

{{<figure src="/2013/08/s1600-NSX_BGP_Table_2.png">}}

...and the routing and forwarding tables look OK. The whole thing just might work outside of a lab environment.

{{<figure src="/2013/08/s1600-NSX_RIB_FIB.png">}}

### The Grumpy Perspective

The addition of routing protocols to NSX Edge is a great next step toward [implementing more dynamic networking infrastructure](/2013/06/dynamic-routing-with-virtual-appliances/). Does that mean that I'd use NSX Edge as a router? You must be kidding -- it's a great edge device, with just enough features to integrate with the core routing functionality of your network.

Not unexpectedly, the configuration process really sucks. It takes forever to implement what one could do with 10 CLI commands ... but then you probably wouldn't use NSX Manager GUI but API calls or PowerCLI to configure appliances in large-scale deployments.

Finally, does it make sense to run routing protocols on L4-7 appliances? If you ever spent hours debugging a static route pointing in a wrong direction you know the answer.
