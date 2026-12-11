---
bgp-vpn_tag: mplsvpn
date: 2016-12-22 07:47:00+01:00
ospf_tag: config
series: bgp-vpn
tags: [ automation, OSPF, BGP, Ansible, MPLS VPN ]
title: Generating OSPF, BGP and MPLS/VPN Configurations from Network Data Model
url: /2016/12/generating-ospf-bgp-and-mplsvpn/
---
Over a month ago I decided to create a lab network to figure out how to solve an [interesting Inter-AS MPLS/VPN routing challenge](/2016/11/optimal-inter-as-routing-challenge/). Instead of configuring half a dozen routers I decided to develop a fully-automated deployment because it will [make my life easier](https://xkcd.com/1319/).

I finally got to a point where OSPF, LDP, BGP (IPv4 and VPNv4) and MPLS/VPN configurations are created, deployed and verified automatically.
<!--more-->
No, I still haven't solved the original problem, but it was more fun developing the [Ansible playbooks](https://github.com/ipspace/MPLS-infrastructure) anyway.

Next step (instead of figuring out the solution to the original problem): multi-vendor support. If anyone wants to contribute Junos configurations please send me a pull request (or an email).

{{<note info>}}Eventually I'll write the documentation (and a lengthy series of blog posts explaining how the whole thing works), for the moment I keep pretending the source code is [self-documenting](/2016/09/source-code-is-not-standards/).{{</note>}}

Want to build a similar solution on your own? You'll learn how to do that in my [Network Automation online course](https://www.ipspace.net/Building_Network_Automation_Solutions).
