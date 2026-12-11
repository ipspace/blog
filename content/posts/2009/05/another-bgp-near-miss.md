---
bgp-security_tag: incidents
date: 2009-05-19 06:59:00.005000+02:00
series: bgp-security
tags: [ BGP ]
title: Another BGP Near-Miss
url: /2009/05/another-bgp-near-miss/
---
A week ago [AS13214 experienced internal problems and started readvertising all BGP routes](https://web.archive.org/web/20100130025718/http://bgpmon.net/blog/?p=191) (archived) (the whole Internet) as part of its autonomous system (AS). A similar incident [occurred last November](https://web.archive.org/web/20090316104134/http://www.renesys.com/blog/2008/11/brazil-leak-if-a-tree-falls-in.shtml) (archived). In both cases, the problem did not spread very far, which indicates that the major ISPs have implemented BGP filters and prefix limits.

One can only hope that every ISP in the world would have done the same. If you're an ISP and you haven't configured the *BGP maximum prefix* feature on your customer BGP sessions yet, please do so ASAP. A good starting point would be a [configuration example provided by Cisco](https://www.cisco.com/en/US/tech/tk365/technologies_configuration_example09186a008010a28a.shtml) (it's also accessible from the [Service Provider Security Best Practices](https://web.archive.org/web/20090401002547/http://tools.cisco.com/security/center/serviceProviders.x?i=76) (archived)).
