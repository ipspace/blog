---
bgp-security_tag: rpki
date: 2010-03-12 10:48:00+01:00
series: bgp-security
tags: [ what went wrong, BGP ]
title: Secure BGP
url: /2010/03/secure-bgp/
---
One of the decades-long grudges most people have with BGP is that it's so easy to insert bogus routing information into the Internet if your upstream ISP happens to be a careless idiot (as Google discovered when [Pakistan decided to use blackhole routing for Youtube and leaked the routes](/2008/02/building-customer-resilient-bgp/)). There are two potential solutions that use X.509 certificates to authenticate BGP information: [Secure BGP](https://web.archive.org/web/20100108022418/http://www.net-tech.bbn.com/sbgp/sbgp-index.html) (archived) (which uses optional transitive attributes) authenticates the originator as well as the whole AS-path (using AS-by-AS certificates), while the significantly simpler [Secure Origin BGP](https://web.archive.org/web/20100223092244/http://www.cisco.com/web/about/ac123/ac147/archived_issues/ipj_6-3/securing_bgp_sobgp.html) (archived) (which uses new BGP messages) authenticates only the originator of the routing information.
<!--more-->
However, even though the Secure BGP project got DARPA funding and some of the required tools and a proof-of-concept router code were demonstrated, the interest amongst the Service Providers was nonexistent. To understand this sad fact, consider the two questions [Yakov Rekhter asked in his GoogleTechTalk](https://www.youtube.com/watch?v=HAOVNYSnL7k&feature=player_embedded) (around 39:00): Who is going to bear the cost and who is going to benefit?

The only Internet participants benefitting from the Secure BGP would be the content providers, while the majority of the cost would fall on the ISPs all around the world. No wonder they were not interested.
