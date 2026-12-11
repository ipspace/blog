---
date: 2016-02-09 08:41:00.001000+01:00
dcbgp_tag: design
series: dcbgp
tags: [ design, data center, fabric, BGP ]
title: Using BGP in Data Center Fabrics
url: /2016/02/using-bgp-in-data-center-fabrics/
---
While the large data centers increasingly use BGP as the routing protocol within their fabrics, the enterprise engineers tend to shy away from that idea because they think BGP is too complex/scary/hard-to-configure/obsolete/unknown/whatever.

It's time to fix that.
<!--more-->
A few reality checks first:

- Regardless of what pundits claim on podcasts, BGP is alive and well. After all, the Internet is still working;
- BGP tends to get very complex when you have to start playing with the routing policies. No need to do that in a data center environment -- all you need is propagation of routing information;
- While BGP sessions have to be configured, that's not necessarily a bad idea. After all, you want to know what's going on in your fabric, right?
- Traditional BGP implementations were very slow because it's a bad idea to get widespread oscillations across world-wide network. However, you can get convergence times comparable to OSPF or IS-IS with a bit of tuning and BFD magic;
- BGP configuration might be longer than a similar OSPF configuration, but that's easily solved with network automation.

Furthermore, vendors like Cumulus Networks did a [great job simplifying BGP configurations](/2015/02/bgp-configuration-made-simple-with/) to the bare minimum necessary to make it work in a data center fabric.

Dinesh Dutt and myself will talk about that later today in a free webinar organized by Cumulus Networks, and in an [update session](https://www.ipspace.net/Leaf-and-Spine_Fabric_Designs) of my Leaf-and-Spine Fabrics webinar on March 3rd.

### More Information

Read the [IETF draft authored by Petr Lapukhov](https://tools.ietf.org/html/draft-ietf-rtgwg-bgp-routing-large-dc) if you want to know more about using BGP in large data center fabrics. I also mentioned his design in [BGP-Based SDN Solutions](https://www.ipspace.net/BGP-Based_SDN_Solutions) webinar.
