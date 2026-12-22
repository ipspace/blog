---
date: 2012-05-14T06:38:00.000+02:00
tags: [ bridging, VXLAN, data center, workshop, scalability, overlay networks, virtualization ]
title: 'Virtual Networks: The Skype Analogy'
url: /2012/05/virtual-networks-skype-analogy/
---
I usually use the "*Nicira is Skype of virtual networking*" analogy when describing the differences between Nicira's NVP and traditional VLAN-based implementations. Cade Metz liked it so much he used it in his [*What Is a Virtual Network? It's Not* *What You Think It Is*](https://web.archive.org/web/20120512030905/http://www.wired.com/wiredenterprise/2012/05/what-is-a-virtual-network/) (archived) article, so I guess a blog post is long overdue.

Before going into more details, you might want to browse through my [Cloud Networking Scalability](https://my.ipspace.net/bin/get?id=Cloud%20Networking%20Scalability%20RIPE64.pdf) presentation (or [watch its recording](https://ripe64.ripe.net/archives/video/29/)) -- the crucial slide is this one:
<!--more-->
{{<figure src="/2012/05/s1600-VNet_Architectures.jpg">}}

### In the Beginning, There Was a Patch Cord

Typical virtualized data centers we're seeing today are no better than [manual service exchanges](https://en.wikipedia.org/wiki/Telephone_exchange#Manual_service_exchanges) using cord pairs to connect the users -- the [hypervisor virtual switches using VLANs to create virtual networks are too simplistic to tell the network what they need](/2011/12/vmware-vswitch-baseline-of-simplicity/), so the networking team has to provision the required VLANs manually.

{{<figure src="https://upload.wikimedia.org/wikipedia/commons/d/dc/Jersey_Telecom_switchboard_and_operator.jpg" caption="Good morning, which VLAN would you like to talk with today? (source: [Wikipedia](https://en.wikipedia.org/wiki/File:JT_Switchboard_770x540.jpg))">}}

{{<note info>}}The [VM-aware networking](/2011/12/vm-aware-networking-improves-iaas-cloud/) is an interesting twist in the story -- the exchange operator is listening to the user traffic and trying to figure out who they want to talk with.{{</note>}}

### Automatic Service Exchanges for Virtual Networks

Following the great example of telephone exchange vendors that heaped tons of complexity into their gear (ensuring hefty margins and pricey support contracts), the networking vendors are trying to persuade you that you should keep the edge (hypervisors) as simple as possible and let the network (= their gear) deal with the complexities of [scaling VLANs and L2 switching](/2012/05/transparent-bridging-aka-l2-switching/).

Does it make sense? Let's see -- to get a somewhat scalable VLAN-based solution, you'd need at least the following components:

- A signaling protocol between the hypervisors and ToR switches that would tell the ToR switches which VLANs the hypervisors need. Examples: [EVB](/2011/05/edge-virtual-bridging-evb-8021qbg-eases/) (802.1Qbg) or [VM-FEX](/2011/08/vm-fex-how-convoluted-can-you-get/).
- Large-scale multipath bridging technology. Examples: [SPB (802.1aq) or TRILL](/2010/08/trill-and-8021aq-are-like-apples-and/).
- VLAN pruning protocol. Examples: MVRP (802.1ak) or VTP pruning. SPB might also offer something similar with service instances.
- VLAN addressing extension, and automatic mapping of hypervisor VLANs into a wider VLAN address space used in the network core. Q-in-Q (802.1ad) or MAC-in-MAC (802.1ah) could be used as the wider address space, and I have yet to see ToR gear performing automatic VLAN provisioning.

It might be just me, but looking at this list, RFC 1925 comes to mind ("with sufficient thrust, pigs fly just fine").

{{<figure src="https://www.whimsie.com/flyingpigsculpture.jpg" caption="What could be better than a flying pig? A brass flying pig! (unfortunately, the folks @ [whimsie.com](https://www.whimsie.com/) no longer make them)">}}

To understand the implications of ever-increasing complexity vendors are throwing at us, go through the [phenomenal presentation Randy Bush gave @ NANOG26](https://archive.nanog.org/meetings/nanog26/presentations/bushcomplex.pdf), in which he compared the complexities of voice switches with those of IP routers. The last slide of the presentation is especially relevant to the virtual networking environment:

> - With enough complexity we strongly suspect we can operate \[whatever environment\] in polynomial time and dollars.
> - We are working on a proof that \[whatever environment\] can be made to be [NP hard](https://en.wikipedia.org/wiki/NP-hard) \[the list of emerging technologies you need to scale bridging is a great move in the right direction\].
> - And then you'll just wonder where your margins went \[sounds familiar, right?\]

### Enter the Skype Era

Going back to the voice world: eventually someone figured out it's way simpler to move the voice processing complexity to the end-devices (VoIP phones) and use a simple and cheap transport (the Internet) between them.

{{<note>}}You don't think VoIP scales better than traditional voice? Just compare the costs of doing a Skype VoIP transatlantic call with the costs of a traditional voice call from two decades ago (the international voice calls became way cheaper in the meantime, partly because most carriers started using VoIP for long-distance trunks). Enough said.{{</note>}}

We can watch the same architectural shift happening in the virtual networking world: [VXLAN](/2011/08/finally-mac-over-ip-based-vcloud/), [NVGRE](/2011/09/nvgre-because-one-standard-just-wouldnt/) and [STT](/2012/03/do-we-really-need-stateless-transport/) are solutions that move the [virtual networking complexity to the hypervisor](/2011/05/complexity-belongs-to-network-edge/), and rely on proven, simple, cheap and reliable IP transport in the network. No wonder the networking companies like you more if you use VLAN-based L2 hypervisor switches (like the Alcatels, Lucents and Nortels of the world preferred you buy stupid phones and costly phone exchanges).

Does that mean that EVB, TRILL, and other similar technologies have no future? Absolutely not. Networking industry made tons of money deploying RSRB, DLSw and CIPs in SNA environments years after it was evident TCP/IP-based solutions (mostly based on Unix-based minicomputers) offer more flexible services for way lower price. Why should it be any different this time?

{{<figure src="https://upload.wikimedia.org/wikipedia/commons/thumb/c/c0/IBM_System360_Mainframe.jpg/330px-IBM_System360_Mainframe.jpg" caption="We made so much money supporting this gear. Let's try to do it again!">}}

### More Details

Watch the [Cloud Computing Networking](https://www.ipspace.net/CloudNet) webinar.
