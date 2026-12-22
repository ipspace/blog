---
url: /2014/01/pa-pi-or-ula-ipv6-address-space-it/
title: "PA, PI or ULA IPv6 Address Space? It Depends"
date: "2014-01-22T06:53:00.000+01:00"
tags: [ IPv6, Internet ]
---
Having "[do we need ULA](https://twitter.com/ehorley/status/423207351890374656)" [blogologs](https://www.urbandictionary.com/define.php?term=Blogolog) with Ed Horley is great ... and the best part of them is that we're both right (aka: It Depends). OK, let's try to quantify that last part.
<!--more-->
**Service providers** have their own IPv6 address space. [Using ULA is counterproductive](/2013/11/dont-use-ula-addresses-in-service/).

**Residential customers** don't need Provider Independent (PI) space or Unique Local Addresses (ULA). Getting something between /64 and /48 delegated to their CPE router via DHCPv6 is more than good enough.

**Large enterprises** should get their own PI IPv6 address space. If they implement Internet access through a central site or through proxy servers (per-site proxy or a central proxy), they could easily use their PI space throughout the network.

The challenges start when an organization with PI space wants to implement local (per-site) Internet connectivity -- they have to ensure that the ISP providing connectivity to a remote site advertises the site's PI prefix to the Internet.

{{<figure src="/2014/01/s1600-IPv6_Internet_Exit.png">}}

As always, there are numerous ways of achieving that goal:

- Use BGP to advertise the PI prefix to the ISP. Works all the time, but tends to get expensive (not many ISPs offer BGP connectivity on low-cost DSL connections);
- Persuade the ISP to configure static routing toward the PI prefix. Some ISPs offer a standard product that does that; trying to persuade an ISP without such a product to configure static routing might turn into a nightmare;
- Get a Provider Assigned (PA) prefix (static or dynamic) from the ISP and do NPT66 for the Internet traffic;
- Use a proxy server with PI inside address and PA outside address to access the Internet (functionally identical to NAT66, but on a transport or application layer);
- Get a PA prefix from the ISP, configure IPv6 source address selection on all hosts on the remote site, and [pray that it works for every possible operating system](/2014/01/source-ipv6-address-selection-saves-day/#c3839106864922266935). Good luck with that.
- Use ULA (ULA-versus-GUA source IPv6 address selection policy usually works).

**Smaller companies** with internal servers and cheap Internet connectivity using PA address space should either migrate their servers to the cloud or use ULA for internal communication. They could also believe that the IPv6 renumbering magic works ... and a consultant or two will be paid quite handsomely when they have to switch ISPs and change all firewall rules, packet filters, and who knows how many server configuration files.

### More IPv6 Information

Check out my [IPv6 webinars](https://www.ipspace.net/IPv6) page.
