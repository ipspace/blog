---
date: 2010-07-09 19:11:00.001000+02:00
tags: [ MPLS ]
title: "What’s the Difference Between IP and MPLS?"
url: /2010/07/whats-difference-between-ip-and-mpls/
lastmod: 2026-12-18 08:00:00
---
I got this question from the SearchTelecom Ask-the-Expert project, and the engineer asking the question was probably looking for something short and concise. What follows is my attempt to explain the difference in a few paragraphs. Have I missed anything important? Could it be done better?
<!--more-->
{{<st_rescue year="2010" title="What is the difference between MPLS and normal IP?">}}

**Question** (June 28, 2010): *What is the difference between MPLS and normal IP? Why is MPLS faster?*

**Answer:** Usually it takes a good third of a Multiprotocol Label Switching (MPLS) book to answer your question, but I'll try to make it shorter.

IP uses a hop-by-hop destination-only forwarding paradigm. When forwarding IP packets, each router in the path has to look up the packet's destination IP address in the IP routing table and forward the packet to the next-hop router.

MPLS uses a variety of protocols to establish [Label Switched Paths](https://en.wikipedia.org/wiki/Label_Switched_Path) (LSP) across the network. LSPs are almost like Frame Relay or Asynchronous Transfer Mode (ATM) permanent virtual circuits (PVC), with two major differences: they are unidirectional, and they can merge (all LSPs toward the same egress router could merge somewhere in the network). One of the protocols used in MPLS networks is Label Distribution Protocol (LDP), which builds the LSPs based on the IP routing table, making an MPLS network automatically functionally equivalent to a pure IP network.

After the web of LSPs has been established, it can be used to forward IP packets: the first (ingress) router inserts a label (or a stack of them) in front of the IP header and forwards the packet. All the subsequent Label Switch Routers (LSRs) ignore the IP headers and perform packet forwarding based on the labels in front of them. Finally, the egress router removes the label and forwards the original IP packet toward its final destination.

In theory, MPLS forwarding might be marginally faster than IP forwarding (due to simpler label lookup), but I have never seen actual data from a vendor claiming significantly faster MPLS forwarding performance.
