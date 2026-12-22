---
date: 2012-10-16T07:16:00.000+02:00
tags: [ data center, Internet, IP routing, WAN ]
title: Is Layer-3 DCI Safe?
url: /2012/10/is-layer-3-dci-safe/
---
One of my readers sent me a great question:

> I agree with you that L2 DCI is like driving without a seat belt. But is L3 DCI safer in case of DCI link failure? Let's say you have your own AS and PI addresses in use. Your AS spans multiple sites, and there are external BGP peers on each site. What happens if the L3 DCI breaks? How will that impact your services?

Simple answer: while L3 DCI is orders of magnitude safer than L2 DCI, it will [eventually fail](/2012/10/if-something-can-fail-it-will/), and you have to plan for that.
<!--more-->
### External IP Routing

If you advertise a single provider-independent (PI) prefix into the Internet from both data centers, and the DCI link fails, you're no better off than with an L2 DCI design -- some of your traffic will arrive at the wrong location and will be dropped.

{{<figure src="/2012/10/s1600-L3DCI_Failure.png">}}

You should always advertise:

- A data-center-specific prefix from each data center to ensure each data center can operate on its own;
- An aggregate prefix from both data centers to ensure a data center isn't totally isolated if its Internet uplink fails while the DCI link is still up.

{{<figure src="/2012/10/s1600-L3DCI_Specific.png">}}

{{<note info>}}If you can't aggregate the data center prefixes, advertise the prefix belonging to the remote data center with a higher MED, [longer AS-path](/2008/02/bgp-essentials-as-path-prepending/), or an ISP-specific backup path [BGP communities](/2008/02/bgp-essentials-bgp-communities/).{{</note>}}

### Too-Specific Prefixes

Sometimes you cannot advertise a more-specific prefix. You might have a single /24 IPv4 prefix or a single /48 IPv6 prefix. The IPv6 case is easily solved: go and ask for another prefix; it's not like we're running short on IPv6 prefixes. In the IPv4 case, you're limited to kludges:

**Advertise /25s to your ISP**. Split the /24 prefix into two /25s. Advertise the /24 and one of the /25s from each data center. Your ISP has to be willing to accept the /25s (usually they are filtered), and you should advertise them with the **no-export** BGP community so they're not leaked into the wider Internet.

{{<note warn>}}
This trick works well if you use the same ISPs in both data centers. You can have connections to multiple ISPs in each data center, but each ISP has to be present in all data centers.
{{</note>}}

**Build a backup DCI link over the Internet.** An IP VPN tunnel across the Internet could provide last-resort connectivity between data centers if the DCI link fails.

If you decide to go down this route, don't use the backup DCI link for regular inter-DC traffic (example: storage replication). Use it solely for emergency purposes like shunting the inbound traffic toward the target data center/server.

### Don't Forget the Applications

Perfect external routing design won't help you if your application developers decided to spread a single service across multiple data centers. They ([RFC 2119](https://tools.ietf.org/html/rfc2119)) MUST understand that each mission-critical service MUST be self-contained with no inter-DC dependencies.

A simple bad practice example: you're offering IaaS cloud services implemented with vCloud Director, and you're running a single vCloud Director instance in one of the data centers (yes, it is supported). If the DCI link fails, you'll experience a control-plane failure like the one [Amazon had in July 2012](http://www.somic.org/2012/07/05/applying-5-whys-to-amazon-ec2-outage/).

### More Information

Numerous L2 and L3 DCI designs are described in my [Data Center Interconnects](https://www.ipspace.net/Data_Center_Interconnects) webinar.

You might find similar topics in the [ExpertExpress case studies](https://www.ipspace.net/ExpertExpress_Case_Studies), in particular in [*External Routing with Layer-2 DCI*](https://my.ipspace.net/bin/get/ExpressSample/External%20Routing%20with%20Layer-2%20DCI.pdf?doccode=ExpressSample).
