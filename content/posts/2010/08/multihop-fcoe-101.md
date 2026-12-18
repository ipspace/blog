---
date: 2010-08-30 07:19:00.018000+02:00
tags: [ DCB, data center, SAN, workshop, FCoE ]
title: Multihop FCoE 101
url: /2010/08/multihop-fcoe-101/
---
The FCoE confusion spread by networking vendors has reached new heights with contradictory claims that you [need TRILL to run multihop FCoE (or maybe you don't)](https://web.archive.org/web/20151231003113/http://www.channelregister.co.uk/2010/08/10/fcoe_trill/) (archived) and that [you don't need congestion control specified in 802.1Qau standard (or maybe you do)](https://web.archive.org/web/20100826051903/http://blogs.cisco.com/datacenter/comments/when_are_fcoe_standards_done/#comments) (archived). Allow me to add to your confusion: they are all correct ... depending on how you implement FCoE.
<!--more-->
Before going into details, you need to know some FC and FCoE port terminology:

| FC/FCoE term | Translated into plain English                                                                              |
|--------------|------------------------------------------------------------------------------------------------------------|
| N_Port       | Fibre Channel port on a server or storage                                                                  |
| F_Port       | Fibre Channel port on a switch                                                                             |
| E_Port       | FC port on a switch that can be used to interconnect switches                                              |
| Domain       | FC switch                                                                                                  |
| VN_Port      | Virtual N_Port. Created on a FCoE node (server or storage) to enable FCoE communication with a FCoE switch |
| VF_Port      | Virtual F_port on a switch, created as needed to establish connection with an end-node (N_Port)            |
| VE_Port      | Virtual E_port, created on an FCoE switch to link it with another FCoE switch                              |
{.fmtTable}

In the simplest FCoE topology, a server with CNA (converged network adapter; a card that can send both Ethernet and FCoE traffic over the same gigabit Ethernet uplink) is connected to an FCoE-enabled switch, which has a direct connection into the legacy FC network.

{{<figure src="/2010/08/s1600-FCoE+101+SingleHop.png">}}

The muddy waters start to appear when you have to insert intermediate switches between the servers (VN_ports) and legacy FC fabric. HP and NetApp work with the assumption that the intermediate switches don't run FC protocol stack and only support Data Center Bridging (DCB) standards. Congestion control becomes mandatory in large networks and network stability is of paramount importance (thus NetApp's recommendation to use TRILL).

{{<figure src="/2010/08/s1600-FCoE+101+MH+DCB.png">}}

Cisco, on the other hand, is pushing another design: every intermediate switch is a full-blown FC switch, running full FC protocol stack and participating in FSPF (FC routing). In this case, you don't need congestion control (congestion is handled by the FC protocol stack) and you totally bypass bridging, so you don't care whether bridging uses spanning tree, TRILL or something else.

{{<figure src="/2010/08/s1600-FCoE+101+fullFC.png">}}

The truly confusing part of the whole story: both designs (and any combination of them) are valid according to the FC-BB-5 standard; I'll try to point out some of their benefits and drawbacks in future posts. [FIP snooping and NPIV/VNP_ports in FCoE environment are covered in the next post](/2010/09/multihop-fcoe-102-vnport-proxy-and-fip/).

If you liked this explanation and would like to get a more thorough introduction to new LAN, storage and server virtualization technologies, watch my [Data Center 3.0 for Networking Engineers](https://www.ipspace.net/DC30) webinar.
