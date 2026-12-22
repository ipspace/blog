---
date: 2014-03-13T06:47:00.000+01:00
tags: [ MPLS, data center ]
title: MPLS Requires Custom Silicon. Really?
url: /2014/03/mpls-requires-custom-silicon-really/
---
I heard the following pretty bold statement while listening to [an episode of my favorite podcast](https://packetpushers.net/podcasts/heavy-networking/hn165-running-code-is-what-defines-the-rules/): "Bringing MPLS into the data center is impractical because MPLS requires custom silicon." Really? How about checking the [Intel FM 6000](https://web.archive.org/web/20141023232917/http://www.intel.com/content/www/us/en/switch-silicon/ethernet-switch-fm6000-series-brief.html) (archived) product brief first?

{{<note>}}
Broadcom Trident chipset *supposedly* also supports MPLS. I couldn't verify that because Broadcom considers the capabilities of their hardware highly confidential (but if you know more, do write a comment). Absolutely refreshing for a chipset that you get in [almost every ToR switch you buy](https://web.archive.org/web/20120115214227/http://etherealmind.com/merchant-silicon-vendor-software-rise-lost-opportunity/) (archived).
<!--more-->
### Can We Thus Expect to See MPLS in ToR Switches
{{</note>}}

Not likely for a number of reasons:

- Customers are not asking for MPLS. Most enterprise data center engineers tend to avoid it like the plague, and large cloud providers focus more on overlay networks, obviating the primary need for DC MPLS (although I was told one of the largest web content providers uses MPLS extremely creatively, pulling it all the way down to individual web servers).
- Due to lack of customer requests, MPLS is not the primary focus of merchant silicon vendors. Even though FM 6000 supports MPLS, it needs TCAM to match MPLS labels, wasting precious hardware resources -- the more MPLS labels a switch supports, the fewer ACL or PBR entries it could have.
- The MPLS data plane is easy (how hard is it to swap 32-bit labels?); the tricky part is the MPLS protocol stack (LDP first, then MPLS TE or MPLS/VPN), and not every vendor has one.

I totally agree (as I wrote before) that it's [highly unlikely MPLS will replace overlay virtual networks](/2012/03/mplsvpn-in-data-center-maybe-not-in/) as the next-generation network virtualization technology ([service providers integrating their public cloud with their MPLS/VPN service](/2014/01/interfacing-overlay-virtual-networks/) might be an obvious exception -- or so [Juniper](https://web.archive.org/web/20140317074619/http://opencontrail.org) (archived) and Nuage Networks hope), but please don't claim it's due to lack of merchant silicon support.

### And I Couldn't Resist Mentioning ...

If you need to learn more about MPLS, you will find more information in my [Enterprise MPLS/VPN webinar](https://www.ipspace.net/Enterprise_MPLS_VPN_Deployment) and [MPLS/VPN books](/2007/06/using-mpls-vpn-books-to-study-for-ccip/).
