---
bgp-config_tag: policy
date: 2014-11-28 11:18:00+01:00
series: bgp-config
tags: [ Internet, BGP ]
title: Can You AS-Prepend a Single Host Route?
url: /2014/11/can-you-as-prepend-single-host-route/
---
Someone recently sent me this question:

> Is it possible to prepend one IP address from a public IPv4 segment?

I don't want to know what [crazy stunt](/2013/08/temper-your-macgyver-streak/) this engineer was forced to pull off, but just in case you land in a similar quandary here's how you shoelace yourself out of it.
<!--more-->
{{<note warn>}}Before going into details, do remember that even if you know how to do something, it's sometimes not recommended (or wise or safe) to do it. You've been warned.{{</note>}}

- You can apply [BGP AS-path prepending](/2008/02/bgp-essentials-as-path-prepending/) to a route that's present in the router's BGP table. To be able to prepend a host prefix, we have to get the host prefix into the BGP table first.
- To get an IP prefix into the BGP table, it has to be present in the IP routing table first. After you get the IP prefix into the IP routing table you can [use **network** statement or **redistribute** command](/2011/08/road-to-complex-designs-is-paved-with/) to insert it into the BGP table.
- There are numerous tricks to get a host route into the IP routing table. You could configure a loopback interface on the server and run OSPF with it, use a static route that points to another IP address on that same server (probably even to the same IP address if you specify outgoing interface in the IP static route), use Route Health Injection on a load balancer, or try your luck at internetworking archeology and dig out [mobile ARP](/2012/08/mobile-arp-in-enterprise-networks/).

{{<note info>}}Enterasys has a [fully supported feature](/2013/08/enterasys-host-routing-optimal-l3/) similar to mobile ARP on their data center switches.{{</note>}}

- Now that you managed to get the host route into the BGP table, create a prefix list to match it, and [use the prefix list in a route-map](/2011/10/bgp-and-route-maps/) to do all the prepending you want to do.

Oh, and don't forget that most ISPs won't be too happy to see your /32 in their BGP table, so talk with your ISP first, and make sure you [tag the host route with **no-export** community](/2012/10/setting-no-export-bgp-community/) so you don't pollute the global Internet with your tricks.

{{<note>}}MPLS/VPN networks are a different story, MPLS/VPN providers care only about the number of routes you insert into the VPN. Find out the maximum and have a party ;){{</note>}}
