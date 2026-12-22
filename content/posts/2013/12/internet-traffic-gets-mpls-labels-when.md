---
url: /2013/12/internet-traffic-gets-mpls-labels-when/
title: "Internet Traffic Gets MPLS Labels When You Deploy MPLS/VPN"
date: "2013-12-10T07:37:00.000+01:00"
tags: [ Internet, LDP, MPLS VPN ]
---
A good friend of mine sent me an interesting question:

> When I configure **mpls ip** on an interface, will all packets on that interface be labeled, or just the MPLS/VPN packets received through VRFs? I always assumed that stuff in the global routing table just got forwarded as IP packets without any labels.

Well, that's not how MPLS works (at least not in its default incarnation on Cisco IOS).
<!--more-->
When you configure **mpls ip** on an interface, you enable two independent mechanisms:

- LDP is started on the interface, allowing the router to establish LDP adjacencies and exchange labels across that interface;
- MPLS is enabled in the data plane, allowing the router to receive labeled packets through the interface.

{{<note>}}
[Junos has two independent commands](/2011/11/junos-versus-cisco-ios-mpls-and-ldp/), one to enable LDP, another one to enable MPLS on an interface -- a fantastic brain scrambler if you're too IOS-intoxicated.
{{</note>}}

Regardless of the label distribution mechanism, Cisco IOS installs prefix-to-label mappings in the CEF table. That information is used to compose the MPLS label stack used by MPLS/VPN (with the top label in the stack pointing toward the BGP next hop) as well as for regular packet forwarding. No wonder you'll see labels on packets forwarded through the global [forwarding (CEF) table](/2010/09/ribs-and-fibs/).

{{<note info>}}
If all this sounds like Latin, check out my [MPLS/VPN webinar](https://www.ipspace.net/Enterprise_MPLS_VPN_Deployment) or Cisco Press [MPLS/VPN books](/2007/06/using-mpls-vpn-books-to-study-for-ccip/).
{{</note>}}

### Is There a Workaround?

Whenever there's a challenge, there's a kludge. This is what you can do:

- Use different BGP next hops for VPNv4 (MPLS/VPN) routes and IPv4 routes, and advertise labels only for VPNv4 next hops.
- Run an IP-only core network without MPLS and [transport MPLS/VPN traffic across mGRE tunnels](/2011/01/mplsvpn-over-mgre-strikes-again/).

Me, I wouldn't bother. I prefer having a [BGP-free MPLS core](/2012/01/bgp-free-service-provider-core-in/) (although I have to admit [an IP-only core](/2013/11/deutsche-telekom-terastream-designed/) has its advantages).
