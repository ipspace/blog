---
date: 2010-11-10T08:42:00.001+01:00
tags: [ data center, workshop, LAN, virtualization ]
title: 'vCloud Director: Hand the Network Over to Server Admins'
url: /2010/11/vcloud-director-hand-network-over-to/
rescued: 2026-12-25 08:00:00
---
A few months ago VMware decided to kick away one of the more stubborn obstacles in their way to Data Center domination: the networking team. Their vCloud architecture implements VLANs, NAT, firewalls and a bit of IP routing within the VMware hypervisor and add-on modules ... and just to make sure the networking team has no chance of interfering, they implemented MAC-in-MAC encapsulation, making their cloudy dreamworld totally invisible to the lowly net admins.
<!--more-->
After you vent your initial rage at the stupidity of another unnecessary (politically induced) layer in your Data Center, try to find the silver lining: if the server admins are brave enough to implement VMware vCloud Director Network Isolation technology (VCDNI, the MAC-in-MAC encapsulation), the networking infrastructure becomes exceedingly simple. Once TRILL, FabricPath, or 802.1aq become reality, building a huge Data Center network is a piece of cake.

However, someone will still have to cope with all the complexities of load balancing, firewalling, NATs, or VLANs; just make sure your CIO (and everyone else involved) is well aware that the server team is now responsible for everything beyond point-to-point Layer 2 transport.

You can read more about this "brilliant" idea in the *vCloud Director: Sure, hand the network over to server admins* Fast Packet article my wonderful editor Rivka Little published on SearchNetworking.com (below).

And just in case you'd like to learn more about the real-world Data Center architectures -- there's the [Data Center 3.0 for Networking Engineers](https://www.ipspace.net/DC30) webinar.

{{<st_rescue year="2010" site="SearchNetworking.com" title="vCloud Director: Sure, hand the network over to server admins">}}

VMware has recently launched the vCloud Director product, which gives vSphere administrators -- who are usually server administrators -- the ability to create logical networks, route between them, use Network Address Translation (NAT) and even implement firewalling between the logical segments. The increasing overlap between the responsibilities of a network administrator and virtualization administrators who control vCloud functionality is worrying for some networking engineers, but the implementation details are sure to make some people explode with rage.

According to the VMware vCloud Director Evaluator's Guide, vCloud Director uses three mechanisms to isolate network pools:

- Portgroups within a single physical vSphere server;
- VLANs;
- MAC-in-MAC encapsulation, known as VMware vCloud Director Network Isolation technology (vCDNI).

{{<note update>}}
2026-12-25: vCDNI died a long time ago. The alternative is VMware NSX (or whatever that thing is called today).
{{</note>}}

When using the last mechanism, the vSphere servers implement their own logical layer 2 and layer 3 networks, including NAT and firewalling functionality on top of the bridged data center infrastructure, totally bypassing the networking team.

Not surprisingly, VMware is heavily promoting vCDNI technology, officially because it offers better security and prevents inter-VLAN hopping (that's basically admitting the company's hypervisor-embedded switch is broken enough to allow that ancient attack). But behind the scenes, VMware is telling server administrators that their lives will be easier because they will be able to bypass the network administrators.

Let's step back a bit. I would love to have a layer-3-only data center network, where every server (physical or virtual) would have its own IP address and the only worry I would have would be to provide end-to-end IP transport between the servers and between the servers and the end-users, meeting my SLA and QoS guarantees.

My wish might be fulfilled if I worked for Google or Facebook (they can't play with fancy features because they're too busy growing their networks and keeping them up and running). But in a typical enterprise data center, we were forced to implement today's hodgepodge because:

- Designers of IPv4 chose a 32-bit address length, and everyone chickened out when we wanted to implement IPv6 15 years ago, so we're stuck with NAT;
- Switch vendors decided to charge a premium for layer 3 functionality, even though forwarding IP packets based on host routes should be as cheap as or even cheaper than forwarding layer-2 frames based on MAC addresses;
- We are forced to use load balancers to hide server farms behind a single IP address because we rely on a 30-year-old transport protocol (TCP), there is a [lack of a session layer in TCP/IP](/2009/08/what-went-wrong-tcpip-lacks-session/), and we have a [broken socket API](/2009/08/what-went-wrong-socket-api/);
- Operating system vendors tried to weasel their way around limitations of their platforms by implementing [crazy schemes like Microsoft Network Load Balancing](/2009/08/turn-switch-into-hub-microsoft-way/);
- Some server administrators were unable to secure their platforms, so we had to firewall them ... and because there were enough incidents, we're now forced to use firewalls to be compliant with industry regulations (for example, PCI).

And now a virtualization vendor is trying to persuade people with limited exposure to internetworking issues (I'm positive there are exceptions, but not many server administrators have been building and operating large data center networks) to rebuild the hodgepodge from scratch using untested virtualized components and a GUI. Wish them luck ... and make sure your CIO knows who's taken over the responsibility for the stability and security of the new cloudy infrastructure.
