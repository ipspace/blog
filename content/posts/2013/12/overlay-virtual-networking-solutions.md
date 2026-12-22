---
date: 2013-12-17T07:10:00.000+01:00
tags: [ cloud, overlay networks ]
title: Overlay Virtual Networking Solutions Overview
url: /2013/12/overlay-virtual-networking-solutions/
---
2013 was definitely the year of overlay virtual networks, with every major networking and virtualization vendor launching a new product or adding significant functionality to an existing one. Here's a brief overview of what they're currently offering:
<!--more-->
{{<figure src="/2013/12/s1600-Overlay+Virtual+Networks+Overview.png" caption="Slide taken from [Cloud Computing Networking](https://www.ipspace.net/Cloud_Computing_Networking) webinar">}}

### Notes

- The table includes shipping products with publicly available documentation (VMware NSX is an exception -- they still don't trust us to understand the documentation ... but at least you can [watch the NSX architecture webinar](https://my.ipspace.net/bin/list?id=NSXArch#Videos)).
- One can always implement a gateway between an overlay network and the physical world with a multi-NIC VM. Those solutions aren't listed in the *Gateways* column.
- VMware NSX for multi-hypervisors has bare-metal L2 and L3 gateways; VMware NSX for vSphere has VM-based gateways with in-kernel L2 and L3 packet forwarding.
- Hardware gateways for VMware NSX for multiple hypervisors (using the OVSDB protocol) have been announced, but we haven't seen a GA product yet.
- Multiple vendors have announced hardware NVGRE gateways; no major vendor has shipped one.
- Scalability of Hyper-V depends on the orchestration system. I couldn't find the maximum number of managed hosts supported by SC VMM 2012 -- earlier versions support up to 400 hosts.
- I couldn't find the number of hosts or ports supported by a Contrail controller. Scale-out architecture using controller federation and BGP route reflectors is probably limited by the number of MP-BGP routes supported by the BGP route reflector (the Contrail solution uses one VPNv4 host route per VM IP address).

### More Information

You'll find plenty of details in my [virtualization webinars](https://www.ipspace.net/Roadmap/Virtualization_webinars):

- [Introduction to Virtual Networking](https://www.ipspace.net/Introduction_to_Virtualized_Networking) will give you an overview;
- [Cloud Computing Networking](https://www.ipspace.net/Cloud_Computing_Networking) describes numerous technologies you can use to build virtual networks and their scalability;
- [Virtual Firewalls](https://www.ipspace.net/Virtual_Firewalls) talks about appliance- and NIC-based virtual firewalls;
- [VMware Networking Deep Dive](https://www.ipspace.net/VMware_Networking_Deep_Dive) covers the technical details of vSphere's vSwitch, Nexus 1000V and virtual firewalls (including VSG, vShield App and vGW);
- [Overlay Virtual Networking](https://www.ipspace.net/Overlay_Virtual_Networking) describes emerging technologies that you can use to implement large-scale virtualized environments;
- [VMware NSX Architecture](https://www.ipspace.net/VMware_NSX_Architecture) webinar is a technical deep dive into NSX architecture;
- [VXLAN Technical Deep Dive](https://www.ipspace.net/VXLAN_Technical_Deep_Dive) focuses on VXLAN-based virtual networks and VXLAN gateways.
