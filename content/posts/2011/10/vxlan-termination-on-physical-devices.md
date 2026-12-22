---
date: 2011-10-10T07:21:00.000+02:00
tags: [ VXLAN, switching, data center, workshop, overlay networks, virtualization ]
title: VXLAN Termination on Physical Devices
url: /2011/10/vxlan-termination-on-physical-devices/
---
Every time I'm discussing the VXLAN technology with a fellow networking engineer, I inevitably get the question "How will I connect this to the outside world?" Let's assume you want to build a pretty typical 3-tier application architecture (next diagram) using VXLAN-based virtual subnets and you already have firewalls and load balancers -- can you use them?

{{<note warn>}}
The product information in this blog post is outdated - Arista, Brocade, Cisco, Dell, F5, HP and Juniper are all shipping hardware VXLAN gateways ([this post](/2015/09/vxlan-hardware-gateway-overview/) has more up-to-date information). The concepts explained in the following text are still valid; however, I would encourage you to read [other VXLAN-related posts](/tag/vxlan/) on this website or watch the [VXLAN webinar](http://www.ipspace.net/VXLAN_Technical_Deep_Dive) to get a more recent picture.
{{</note>}}
<!--more-->
{{<figure src="/2011/10/s1600-vXLAN-Typical-Architecture.png">}}

The only product supporting VXLAN Tunnel End Point (VTEP) in the near future is the Nexus 1000V virtual switch; the only devices you can connect to a VXLAN segment are thus Ethernet interface cards in virtual machines. If you want to use a router, firewall or load balancer (sometimes lovingly called *application delivery controller*) between two VXLAN segments or between a VXLAN segment and the outside world (for example, a VLAN), you have to use a VM version of the layer-3 device. That's not necessarily a good idea; [virtual networking appliances have numerous performance drawbacks](/2011/04/virtual-network-appliances-benefits-and/) and consume way more CPU cycles than needed ... but if you're a cloud provider billing your customers by VM instances or CPU cycles, you might not care too much.

The virtual networking appliances also introduce extra hops and unpredictable traffic flows into your network, as they can freely move around the data center at the whim of workload balancers like VMware's DRS. A clean network design (left) is thus quickly morphed into a total spaghetti mess (right):

{{<figure src="/2011/10/s1600-VXLAN-Virtual-to-Physical.png">}}

Cisco doesn't have any L3 VM-based product, and the only thing you can get from VMware is vShield Edge -- a dumbed-down Linux with a fancy GUI. If you're absolutely keen on deploying VXLAN, that shouldn't stop you; there are numerous VM-based products, including the BIG-IP load balancer from F5 and Vyatta's routers. Worst case, you can turn a standard Linux VM into a usable router, firewall, or NAT device by removing less functionality from it than VMware did. Not that I would necessarily like doing that, but it's one of the few options we have at the moment.

### Next Steps?

Someone will have to implement VXLAN on physical devices sooner or later; running networking functions in VMs is simply too slow and too expensive. While I don't have any firm information (not even roadmaps), do keep in mind Ken Duda's enthusiasm during the [VXLAN Packet Pushers podcast](https://web.archive.org/web/20111109101546/http://packetpushers.net/show-66-vxlan-nvgre-ken-duda/) (archived) (and remember that both Arista and Broadcom appear in the author list of VXLAN and NVGRE drafts).

### How Could You Do It?

**Layer-3 termination** of VXLAN segments is actually pretty easy (from the architectural and control plane perspective):

- VMs attached to a VXLAN segment are configured with the default gateway's IP address (intra-VXLAN subnet logical IP address of the physical termination device);
- A VM sending an IP packet to an off-subnet destination has to send it to the default gateway's IP address and performs an ARP request;
- One or more layer-3 VXLAN termination devices respond to the ARP request sent in the VXLAN encapsulation and the Nexus 1000V switch in the hypervisor running the VM remembers the RouterVXLANMAC-to-RouterPhysicalIP address mapping;
- When the VM sends an IP packet to the default gateway's MAC address, the Nexus 1000V switch forwards the IP-in-MAC frame to the nearest RouterPhysicalIP address.

No broadcast or flooding is involved in the layer-3 termination, so you could easily use the same physical IP address and the same VXLAN MAC address on multiple routers (anycast) and achieve instant redundancy without first-hop redundancy protocols like HSRP or VRRP.

**Layer-2 extension** of VXLAN segments into VLANs (when you might need to connect VXLAN-based hosts to an external firewall) is a bit tougher. As you're bridging between VXLAN and an 802.1Q VLAN, you have to ensure that you don't create a forwarding loop.

You could configure the VXLAN layer-2 extension (bridging) on multiple physical switches and run STP over VXLAN ... but I hope we'll never see that implemented. It would be way better to use IP functionality to select the VXLAN-to-VLAN forwarder. You could, for example, run VRRP between redundant VXLAN-to-VLAN bridges and use the VRRP IP address as the VXLAN physical IP address of the bridge (all off-VXLAN MAC addresses would appear as being reachable via that IP address to other VTEPs). The VRRP functionality would also control the VXLAN-to-VLAN forwarding -- only the active VRRP gateway would perform the L2 forwarding. You could still use a minimal subset of STP to prevent forwarding loops, but I wouldn't use it as the main convergence mechanism.

### Summary

VXLAN is a great concept that gives you clean separation between virtual networks and physical IP-based transport infrastructure, but we need VXLAN termination in physical devices (switches, potentially also firewalls and load balancers) before we can start considering large-scale deployments. Till then, it will remain an interesting proof-of-concept tool or a niche product used by infrastructure cloud providers.

### More Information

The concepts and challenges of virtualized networking are described in the [Introduction to Virtualized Networking](https://www.ipspace.net/VMintro) webinar. For more details, check out my [Data Center 3.0 for Networking Engineers](https://www.ipspace.net/Data_Center_3.0_for_Networking_Engineers) and [VMware Networking Deep Dive](https://www.ipspace.net/VMnet) webinars.
