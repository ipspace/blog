---
url: /2011/10/l2-or-l3-switching-in-campus-networks/
title: "L2 or L3 Switching in Campus Networks?"
date: "2011-10-31T15:04:00.000+01:00"
tags: [ switching, LAN ]
---
Michael sent me an interesting question:

> I work in a rather large enterprise facing a campus network redesign. I am in favor of using a routed access for floor LANs, and make Ethernet segments rather small (L3 switching on access devices). My colleagues seem to like L2 switching to VSS (distribution layer for the floor LANs). OSPF is in use currently in the backbone as the sole routing protocol. So basically I need some additional pros and cons for VSS vs Routed Access. :-)

The follow-up questions confirmed he has L3-capable switches in the access layer connected with redundant links to a pair of Cat6500s:
<!--more-->
{{<figure src="/2011/10/s1600-L2L3Campus_HW.png">}}

### What Are the Options?

There are two fundamental designs Michael could use:

**Layer-3 switching (also known as routing) in the access layer**. VLANs would be terminated at the access-layer switch (no user-to-switch redundancy, thus no HSRP); the links between access and distribution layers would be P2P L3 links (routed interfaces), and every single switch would participate in OSPF routing.

{{<figure src="/2011/10/s1600-L2L3Campus_L2Design.png">}}

**Layer-2 switching (also known as bridging) in the access layer**. VLANs would be terminated at the distribution layer; the access layer switches would run as pure bridges. Half of the uplinks would be blocked due to the spanning tree limitations, unless you aggregate them with multi-chassis link aggregation (MLAG), which requires VSS on the Cat6500. You would still run STP with MLAG to prevent forwarding loops due to configuration or wiring errors.

{{<figure src="/2011/10/s1600-L2L3Campus_L3Design.png">}}

When you configure VSS on Cat6500s, they appear as a single IP device, so yet again you don't need HSRP.

### Which One Is Better?

Both designs have minor benefits and drawbacks. For example, the L3 design is more complex and has larger OSPF areas; the L2 design requires VSS on Cat6500. The major showstopper is usually the requirement for multiple security zones (for example, users in different departments or guest VLANs).

You might be lucky enough to satisfy the security requirements by installing packet filters in every access VLAN, but more often than not you have to implement *path separation* throughout the network -- for example, the guest VLAN traffic should stay separated from internal traffic.

The proper L3 solution to path separation is full-blown MPLS/VPN with label-based forwarding in the L3 part of the network ... but HP seems to be the only vendor with MPLS/VPN support on low-end A-series switches.

Without MPLS/VPN, you're left with the Multi-VRF kludge (assuming your access layer switch supports VRFs -- not all do), where you have to create numerous P2P L3 interfaces (using VLANs) between access and core switches. Do I have to mention that you have to run a separate copy of OSPF in each VRF instance?

{{<figure src="/2011/10/s1600-L2L3Campus_L3Separation.png">}}

Obviously the MultiVRF-based path separation doesn't scale, so it might be easier to go with the L2 design: terminate VLANs on the Cat6500, where you can use centralized packet filters, VRFs and even MPLS/VPN if you need to retain the path separation across the network core.

{{<figure src="/2011/10/s1600-L2L3Campus_L2Separation.png">}}

### Have I Missed Something?

What are your thoughts? Would you prefer L2 or L3 switching in the access network? Do you believe in "route where you must, bridge where you can" or in "route as much as possible"? Write a comment!

### Any Relevant Webinars?

Sure. [Enterprise MPLS/VPN Deployment](https://www.ipspace.net/Enterprise_MPLS_VPN_Deployment) webinar describes the path separation challenges and the potential solutions -- MultiVRF and MPLS/VPN with label-based forwarding. You'll also learn about VRF-aware NAT and DHCP (just in case you need them in your network).

### And What Are Those Crazy Diagrams?

Greg Ferro has persuaded me that iPad-based drawing has a future. I bought a proper pen (doing it with your fingers will get you a kindergarten-grade results), [Penultimate](https://web.archive.org/web/20111010144120/http://itunes.apple.com/us/app/penultimate/id354098826?mt=8) (archived) software (nothing to do with [Penultimate Hop Popping](/2011/07/penultimate-hop-popping-php-demystified/)) and started experimenting. Who know, I just might [learn how to do good napkin drawings](http://www.amazon.com/gp/product/1591843065).
