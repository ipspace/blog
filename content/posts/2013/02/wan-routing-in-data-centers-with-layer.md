---
date: 2013-02-20 06:54:00+01:00
ospf_tag: areas
tags: [ OSPF, data center, workshop, Internet, BGP ]
bgp_tag: other
title: WAN Routing in Data Centers with Layer-2 DCI
url: /2013/02/wan-routing-in-data-centers-with-layer/
---
A while ago I got an interesting question:

> Let's say that due to circumstances outside of your control, you must have stretched data center subnets... What is the best method to get these subnets into OSPF? Should they share a common area at each data center or should each data center utilize a separate area for the same subnet?

Assuming someone hasn't sprinkled the application willy-nilly across the two data centers, it's best if the data center edge routers advertise subnets used by the applications as type-2 external routes, ensuring one data center is always the primary entry point for a specific subnet. Getting the same results with BGP routing in Internet is a much tougher challenge.
<!--more-->
{{<jump>}}
[Read the case study](https://www.ipspace.net/External_Routing_with_Layer-2_Data_Center_Interconnect_(DCI))
{{</jump>}}
