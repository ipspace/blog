---
date: 2010-03-16 06:54:00.001000+01:00
more_blurb: true
tags: [ IPv6 ]
title: 'More Details: Seven IPv6 Myths'
url: /2010/03/more-details-seven-ipv6-myths/
lastmod: 2026-12-18 08:00:00
---
Two weeks ago I [listed six IPv6 myths](/2010/02/ipv6-myths/), asking you to add your own favorites. Obviously the [MythBusters](http://en.wikipedia.org/wiki/MythBusters) are not reading my blog, and everyone else decided to focus on a single provocative sentence (got you!) and expressed strong feelings about NAT being (or not being) a security feature.

I've described the myths including the mobility myth to get their number [up to the nearest magic number](https://en.wikipedia.org/wiki/The_Magical_Number_Seven,_Plus_or_Minus_Two)) in more detail in the following article, originally published by SearchTelecom.
<!--more-->

{{<st_rescue year="2010" title="Seven IPv6 networking myths that don't match reality">}}

With the looming IPv4 address exhaustion expected to take place around the time the Mayan calendar runs out, IPv6 networking has started to attract the serious attention of the network masses. When people consider unknown technologies, a number of myths usually arise, most of them completely unfounded. IPv6 networking is no exception. Its evangelists and detractors have been propagating numerous "facts" that might have had some basis in reality a while ago but evolved into pure myths as they spread around the Internet. Let's take a look.

#### IPv6 Networking Provides Service/Location Separation

**Reality: Totally bogus.**

A [broken protocol stack](/2009/08/what-went-wrong-tcpip-lacks-session/) and a [broken reference implementation](/2009/08/what-went-wrong-socket-api/) are among the biggest issues the Internet is facing today. Both require an application to take a service name, translate it into a network address, and establish a connection to that address. Burdened with a [transport protocol (TCP) that still lives in the dial-up world](/2009/10/what-went-wrong-tcp-lives-in-dial-up/), the applications simply cannot cope with a service that is available on multiple network locations.

The IPv6 networking protocol could have solved this problem if its architects hadn't limited themselves to the single goal of extending address length. In its current incarnation, IPv6 gives us a longer address and nothing more.

#### IPv6 Will Simplify Multihoming

**Reality: Missed opportunity.**

The designers of IPv6 took multihoming seriously and developed a protocol in which a single host can easily acquire multiple IPv6 addresses, even from address spaces belonging to multiple upstream service providers. Unfortunately, they've never tested their theories in real life. Having multiple IPv6 addresses does not help if the upper layers cannot use them efficiently (*see previous myth*).

Technologies that could support efficient multihoming with IPv6 are already available (SHIM and SCTP, for example) but [not widely used](/2009/08/what-went-wrong-sctp/) because it's easier for everyone to grab a provider-independent (PI) chunk of address space and [pollute the global Internet routing tables](/2009/06/internet-anarchy-ill-advertise-whatever/).

Without an extra layer between the IPv6 addresses and the applications, the multihoming of e-commerce servers in the IPv6 world remains identical to IPv4 multihoming, and [providing resilience to smaller client sites](/kb/Internet/MH_SOHO/) actually gets harder because IPv6 does not have Network Address Translation (NAT).

#### IPv6 Will Reduce IP Routing Tables and BGP Problems

**Reality: Missed opportunity.**

The architects of IPv6 envisioned a strictly hierarchical address space in which every service provider would get huge amounts of address space and advertise only a few prefixes into the global routing tables. Unfortunately, they've never considered the high-availability requirements of e-commerce.

IPv4's impending exhaustion: Are you worried about telecom's "Mad Max" moment?\
The move toward IPv6 networking: Issues and actions

The Internet Engineering Task Force (IETF) had 15 years to address multihoming issues but failed to do so (*see the previous myth*). The only solution available to anyone who wants to be somewhat independent of a single service provider is to get a chunk of PI address space, run the Border Gateway Protocol (BGP) and advertise the PI prefix to the global Internet. If anything, the routing tables will grow exponentially with the introduction of IPv6, as everyone will try to get PI address space.

BGP will fare even worse. Not only will the size of the IPv6 global routing table increase, IPv6 BGP tables use more space (and more bandwidth) than the corresponding IPv4 BGP tables. Last but not least, you should also consider what happens in the IPv6 transition period, when the routers will have to carry both IPv4 and IPv6 prefixes for the same set of end-user equipment.

#### IPv6 Has Better Quality of Service (QoS)

**Reality: Obsolete.**

IPv6 packet headers have a *flow* field designed to identify individual flows, which might be useful on low-speed links. On a decently fast link, you're forced to use class-based QoS (DiffServ), which uses the DSCP field in the packet header, as the flow-based QoS (*IntServ*) does not scale. DSCP field is available in both IPv4 and IPv6 headers.

#### IPv6 Has Better Security

**Reality: Not true.**

IPSec might be better integrated in IPv6 headers, but there's nothing you can do with IPv6 IPSec that you cannot do with IPv4 IPSec.

#### IPv6 Is Required for Mobility

**Reality: No longer true.**

When IPv6 was designed, IPv4 did not provide any IP mobility features. The lack of IPv6 networking deployment has prompted the development of IPv4 mobility solutions. Today, it's not hard to implement IPv4-based mobility. It is true, however, that the explosive growth of mobile devices requires enormous amounts of address space that cannot be provided with IPv4 addresses.

#### Residential IPv6 Is Less Secure Because It Does Not Require NAT

**Reality: Ignorance.**

Some engineers think that the NAT commonly used in residential CPE devices provides extra security owing to obfuscation of actual IP addresses of the hosts behind the CPE device. Enterprise-grade NAT implementations (available, for example, in Cisco IOS) provide security somewhat equivalent to stateful packet inspection, but consumer-grade NAT available in most CPE devices does not.

Scanning the IPv6 address space looking for vulnerable hosts (a common hacker pastime) is totally useless in the IPv6 networking world. Using the current best practices, each consumer will get the equivalent of a billion's worth of today's Internet addresses. Even if your workstation sits behind an unprotected CPE, finding it from afar would be quite a feat.

Furthermore, every modern operating system contains basic firewall capabilities (for example, the ability to block unwanted incoming sessions) that to some degree augment the functionality provided by CPE devices.

Last but not least, if residential security becomes an issue, the market will force even the low-cost CPE vendors to implement some basic filters to protect the end users.
