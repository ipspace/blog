---
date: 2010-07-23 07:21:00.005000+02:00
more_blurb: true
tags: [ IPv6, workshop, NAT, service providers ]
title: NAT444, DS-Lite, A+P and NAT64 Explained
url: /2010/07/nat444-ds-lite-ap-and-nat64-explained/
rescued: 2026-12-18 08:00:00
---
One of the biggest hurdles Internet Service Providers will face in the near future is access to legacy IPv4 content once we run out of globally routable IPv4 addresses. Although it's easy to offer your content over IPv6 (assuming you have a properly designed network using load balancers from a company that understands the need for IPv6 in Data Center), a lot of the "[long tail](http://en.wikipedia.org/wiki/Long_Tail#Chris_Anderson_and_Clay_Shirky)" content will remain reachable only over IPv4.
<!--more-->
A while ago I [published a presentation I'd delivered at the Slovenian IPv6 summit](https://my.ipspace.net/bin/get/IPv6E101/NAT64%20and%20DNS64%20in%2030%20minutes.pdf?doccode=IPv6E101); a bit later, SearchTelecom.com published my article describing various transition solutions in more detail. 

{{<note update>}}
**2026-12-18**: The situation has improved in the meantime. There are several production-grade translation solutions, and operating system vendors managed to move the client-side translation to end devices with 464XLAT.
{{</note>}}

{{<st_rescue year="2010" title="IPv4 address exhaustion: Making the IPv6 transition work">}}

Whether you choose to believe it or not, public IPv4 address space will be exhausted sometime in the next two years -- unless a miracle happens and the Internet's early adopters return their Class A networks to the public pool, which would delay the inevitable by a few months or years. And what about the transition from IPv4 to IPv6?

So far, the whole Internet ecosystem is successfully ignoring the impending IPv4 address exhaustion catastrophe. Large carriers are slow to deploy IPv6 services since there's no demand for them. Low-end customer premise equipment (CPE) and mobile device makers are [pretending IPv6 does not exist](/2009/12/ipv6-is-not-ready-for-residential/) (as the only mobile devices supporting IPv6 on UMTS are the Symbian-based phones).

And most content providers probably don't even know what IPv6 is. Google and other big content providers are an obvious exception, since they don't want to lose a single visitor. Google will do whatever is necessary, including beginning their IPv6 transition as soon as possible.

Here are the grim facts:

- It will be impossible to get significant amounts of new public IPv4 address space in a few years.
- New devices (and users) will have to use IPv6 to connect to the Internet.
- The very long tail -- the niche strategy of selling a large number of unique items in relatively small quantities -- of the content curve will not be directly accessible to these users.

The result? Even if service providers like Comcast try to be future-oriented, invest heavily in IPv6 and work with vendors to develop the standards and gear needed to deploy IPv6, they are stuck with the need to access IPv4 servers. Dual-stack deployment -- running IPv4 and IPv6 parallel to one another -- would be an ideal solution, if only we weren't approaching public IPv4 address exhaustion.

Faced with this unenviable situation and the total indifference of large parts of the IT industry, the networking experts turned to Network Address Translation (NAT), the tool that saved them 15 years ago, but even here they couldn't agree on a single workable approach.

### Early Solutions to Link IPv4 and IPv6: Nice Try

The need to link the IPv4 and IPv6 worlds was recognized more than a decade ago, resulting in the Internet Engineering Task Force's (IETF) [Stateless IP/ICMP Translation Algorithm](http://www.faqs.org/rfcs/rfc2765.html) (SIIT) RFC 2765 and [Network Address Translation -- Protocol Translation](https://www.ietf.org/rfc/rfc2766.txt) NAT-PT (RFC 2766) protocols. SIIT translates each IPv6 address into a unique IPv4 address, which is clearly useless when you're trying to solve the IPv4 address exhaustion problem.

NAT-PT did not fare any better. It tried to solve too many problems at once and failed miserably in solving any of them satisfactorily. It was rescinded in July 2007 ([RFC 4966](https://www.rfc-editor.org/rfc/rfc4966.txt)) and deemed an historic, yet defunct, document. But it's still the only translation mechanism between IPv6 and IPv4 implemented in production-grade equipment (including, among others, Juniper NetScreen and Cisco IOS devices, although NAT-PT on Cisco IOS has had [a bit of a performance problem lately](/2010/01/nat-pt-is-totally-broken-in-late-ios/)).

{{<st_rescue year="2010" title="IPv4 to IPv6 translation: Comparing network-ready routing solutions">}}

### IPv4 to IPv6 Translation: Comparing Network-Ready Routing Solutions

Landline residential Internet users have always received a unique public IPv4 address after being connected to the Internet. Mobile operators were frequently using private IP address space and Network Address Translation (NAT) as they initially designed their networks as closed gardens using IP only to access [Wireless Application Protocol (WAP) 1.0](https://en.wikipedia.org/wiki/Wireless_Application_Protocol) content. LSN (see diagram below) addresses the IPv4 address shortage by rolling out large-scale private-IPv4-to-public-IPv4 NAT (thus the NAT44 acronym) to most residential users.

{{<figure src="/2010/07/st-IPv4_LargeScaleNAT_Graphic3.png">}}

#### IPv4 to IPv6 Translation Solutions: NAT444
Mobile users usually get one IP address (public or private) per device (mobile phone or tablet/laptop with 3G adapter). Landline users also get one public IP address, but frequently use CPE devices with NAT to connect their home networks to the Internet (NAT in a CPE device allows them to hide their whole network behind a single public IP address). Combining the existing NAT in CPE devices *with* LSN results in dual NAT within the IPv4 address space (NAT444).\

{{<figure src="/2010/07/st-IPv6_NAT444_Graphic1.png">}}

A single NAT operation is bad enough if you're trying to set up a peer-to-peer (P2P) session (which could be anything from a Skype call to file sharing) or configure a public server on your home network. NAT444 makes these operations even more complex, so it's fervently hated by everyone but the carriers planning to use it.

#### IPv4 to IPv6 Translation Solutions: DS-Lite
The DS-Lite (see graph below) proposal removes the NAT in CPE, turning CPE into an IP-aware bridge (Basic Broadband Building Block, or B4) that forwards IP packets with private IPv4 addresses to the central LSN device (Address Family Translation Router, or AFTR). IPv6 is used as the transport mechanism between B4 and AFTR and for the native IPv6 connectivity. NAT is performed on the AFTR box, making it almost impossible to deploy a publicly reachable server behind B4.

{{<figure src="/2010/07/st-IPv6_DS-Lite_Graphic4.png">}}

**DS-Lite availability**: The DS-Lite technology is favored by Comcast, which has already started field trials of various IPv6 solutions (Comcast needs to deploy IPv6 in its access network anyway to manage DOCSIS 2.0/3.0 cable modems). The AFTR solution by A10 Networks was tested by Comcast. ISC has developed an open-source AFTR solution in concert with Comcast.

#### IPv4 to IPv6 Translation Solutions: The A+P Proposal

All NAT solutions rely on a simple fact: More than 65,000 TCP and UDP sessions can be created from a single IP address, but a typical IP host rarely uses more than a few hundred of them. Traditional NAT devices dynamically allocate TCP and UDP port numbers belonging to the same pool of public IP addresses for outgoing TCP or UDP sessions coming from numerous private IP addresses. The A+P proposal changes the rules and assigns static ranges of TCP/UDP ports to residential Internet users. As in today's Internet, the CPE device performs the NAT function, giving the power users more control over NAT and TCP/UDP port allocation. Similar to DS-Lite, IPv6 is used as the transport between CPE devices and AFTR.

{{<figure src="/2010/07/st-IPv6_AP_Graphic2.png">}}

#### NAT64: A Workable IPv4 to IPv6 Translation Solution

This is the only solution encouraging unconditional migration to IPv6 (all the others can prolong the IPv4 pains indefinitely or even avoid end-user migration to IPv6). NAT64 takes the good parts of NAT-PT and enables IPv6-only clients to access IPv4-only servers. It also [solves several glitches of NAT-PT](/2010/06/is-nat64-subset-of-nat-pt/) and makes the NAT functionality more predictable and aligned with the modern understanding of NAT requirements as specified by the [BEHAVE IETF working group](https://datatracker.ietf.org/wg/behave/charter/).

{{<figure src="/2010/07/st-IPv6_NAT64_Graphic5.png">}}

#### Which IPv4 to IPv6 Translation Solution Is Best?

Theoretically, NAT64 should be the preferred solution because it forces IPv6 deployment on the new clients and thus nudges the carriers and CPE equipment manufacturers in the right direction. Unfortunately, most of the DSL or mobile carriers that cannot force the CPE equipment vendors to manufacture custom-designed boxes will probably have to opt for one of the other solutions. This is primarily because of the lack of IPv6 support on low-cost DSL and mobile devices (IPv6 is an integral part of the cable industry's DOCSIS 3.0 and DOCSIS 2.0 + IPv6 standards).
