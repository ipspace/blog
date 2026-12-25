---
date: 2011-05-05T06:59:00.002+02:00
tags: [ switching, data center, vMotion, virtualization ]
title: Edge Virtual Bridging (EVB; 802.1Qbg) Eases VLAN Configuration Pains
url: /2011/05/edge-virtual-bridging-evb-8021qbg-eases/
---
{{<note update>}}
2021-01-03
: IBM implemented EVB in Linux bridge, and Juniper added EVB support to Junos, but I haven't seen (or heard of) a single EVB implementation since I wrote this blog post almost 9 years ago.

2026-12-25
: EVB is effectively dead. I haven’t heard about it for years.
{{</note>}}

**Challenge**: If you want to deploy virtual machines belonging to different security zones within the same physical host, you have to isolate them. [VLANs are the most common approach](/2010/07/server-virtualization-has-totally/). If you want to migrate a running VM from one host to another while preserving its user sessions, you [usually have to rely on bridging](/2010/09/vmotion-elephant-in-data-center-room/). The set of VLANs needed on a trunk link between the hypervisor host and access switch is thus unpredictable (more information in my [VMware Networking Deep Dive](https://www.ipspace.net/VMnet) webinar)
<!--more-->
**Solution#1 (painful)**: Configure all possible VLANs on the trunk link. [Stretched VLANs](/2011/03/live-migration-long-distance-bridging/) spanning the whole data center are an ideal ingredient of a major meltdown.

**Solution #2 (proprietary)**: Buy access switches that can download VLAN information from vCenter (example: [Arista with VM Tracer](http://www.aristanetworks.com/en/products/eos/vmtracer)).

**Solution #3 (proprietary/future standard)**: Use Cisco UCS system with VN-Tag (precursor to 802.1Qbh). UCS manager downloads VLAN information from vCenter and applies it to dynamic virtual ports connected to vNICs.

**Solution #4 (future)**: Use Edge Virtual Bridging

The emerging Edge Virtual Bridging (EVB; 802.1Qbg) standard addresses numerous networking-related challenges introduced by server virtualization. Today we'll focus on EVB's easiest component: VM provisioning and Virtual Station Interface (VSI) Discovery and Configuration Protocol (VDP).

Before we can start the journey, you have to scrap all the vNetworking terminology you've acquired from VMware or anyone else and learn the "standard" terms. The following diagram shows a familiar picture overlaid with weird acronyms

{{<figure src="/2011/05/s1600-EVB_Basics.png">}}

Here's the mapping between EVB acronyms and more familiar VMware-based terminology:

| EVB | Edge Virtual Bridging (the 802.1AQbg standard) |
|-----|-----|
| EVB Station | EVB-capable hypervisor host |
| EVB Bridge | EVB-capable access (ToR/EoR) switch |
| Edge Relay (ER) | vSwitch |
| Uplink Relay Port (URP) | Physical NIC |
| Virtual Station Interface (VSI) | Virtual NIC |
| Edge Relay Port | Port on a vSwitch |
{.fmtTable}

One of the most interesting parts of EVB is the VSI Discovery and Configuration Protocol (VDP). Using VDP, the EVB station (host) can inform the adjacent EVB Bridge (access switch) before a VM is deployed (started or moved). The host can also tell the switch which VLAN the VM needs and which MAC address (or set of MAC addresses) the VM uses. By blasting through the VLAN limits (4K VLANs allowed by 802.1Q), the VDP supports a 4-byte-long Group ID, which can be mapped dynamically into different access VLANs on an as-needed basis (this is a recent addendum to 802.1Qbg and probably allows nice interworking with the I-SID field in PBB/SPB).

{{<note update>}}
**2026-12-25:** Nobody is seriously considering EVB or PBB VLAN extensions in data centers. The industry has converged on VXLAN.
{{</note>}}

VDP uses a two-step configuration process:

- *Pre-associate* phase, where the hypervisor host informs the access switch about its future needs. A hypervisor could use the *pre-associate* phase to book resources (VLANs) on the switch before a VM is dropped into its lap and reject VM migration if the adjacent switch has no resources.
- *Associate* phase, when the host activates the association between a VSI instance (virtual NIC) and a bridge port.

Obviously there's also the *De-associate* message that is used to tell the EVB bridge that the resources used by the VM are no longer needed (it was moved to another host, disconnected from vSwitch/ER or shut down).

### Bad News

If the previous paragraphs sounded like a description of seventh heaven, here's some bad news:

- Numerous vendors have "embraced" EVB and "expressed support," but as far as I know, Force10 is the only one that has announced EVB support in an actual shipping product.
- VMware doesn't seem to be interested ... and [why should they be](/2011/02/vepa-or-vcloud-networking/)? However, most of the EVB functionality (at least the ER part and station-side VDP implementation) has to reside in the hypervisor/vSwitch.
- Open vSwitch seems to be doing a bit better; at least they were ‘discussing the implications of VEPA.

I hope I'm wrong. If that's the case, please correct my errors in the comments ;)
