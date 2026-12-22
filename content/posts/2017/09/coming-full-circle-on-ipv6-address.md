---
url: /2017/09/coming-full-circle-on-ipv6-address/
title: "Coming Full Circle on IPv6 Address Length"
date: "2017-09-26T09:15:00.000+02:00"
tags: [ IPv6 ]
---
In the [Future of Networking with Fred Baker](https://packetpushers.net/podcasts/heavy-networking/hn354-future-networking-fred-baker/), Fred mentioned an interesting IPv6 deployment scenario: give a /64 prefix to every server to support container deployment, and run routing protocols between servers and ToR switches to advertise the /64 prefix to the data center fabric, preferably using link-local addresses.

Let's recap:
<!--more-->
- We just turned 128-bit IPv6 addresses into 64-bit endpoint identifiers.

{{<note info>}}Do I have to mention that the original IPv6 proposal had 64-bit addresses, and they added the extra 64 bits to support IPX-style auto-configuration?{{</note>}}

- An endpoint address is assigned to a node, not to an interface.
- Endpoints use a node-to-router protocol to advertise their endpoint address.
- All routers within a domain advertise individual endpoint addresses.
- Endpoint addresses are summarized into a larger prefix at the routing domain boundary.

Hooray, yet again we [reinvented CLNP](/2015/05/reinventing-clns-with-l3-only-forwarding/). We might have [used it 25 years ago](/2010/12/clnp-and-multihoming-myths/) instead of [inventing a new protocol](https://www.ionary.com/ion-ipv6.html).

Note: in case you're still wondering what this IPv6 thing is all about, check out my [IPv6 content](https://www.ipspace.net/IPv6).
