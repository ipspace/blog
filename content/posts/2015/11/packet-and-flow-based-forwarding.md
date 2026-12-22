---
url: /2015/11/packet-and-flow-based-forwarding/
title: "Packet- and Flow-Based Forwarding"
date: "2015-11-30T08:58:00.000+01:00"
tags: [ OpenFlow ]
---
I don't like to correct my friends in public, but if someone says "*I still believe that flow-based technologies will exceed the capabilities of packet-based technologies*" (see [Network Break 53](https://packetpushers.net/podcasts/network-break/nb053-apple-work-openflow-rising/)), it's time to revisit the networking fundamentals.

### What Is a Flow?

According to Wikipedia (but what do they know...):
<!--more-->
> In [packet switching](https://en.wikipedia.org/wiki/Packet_switching) networks, **traffic flow**, **packet flow** or network flow is a sequence of [packets](https://en.wikipedia.org/wiki/Packet_(information_technology)) from a source [computer](https://en.wikipedia.org/wiki/Computer) to a destination, which may be another host, a [multicast](https://en.wikipedia.org/wiki/Multicast) group, or a [broadcast](https://en.wikipedia.org/wiki/Broadcast) domain.

But maybe there's something beyond packet-switching networks? Sure, you have three fundamental options:

- [Frequency-division multiplexing](https://en.wikipedia.org/wiki/Frequency-division_multiplexing) (which includes radio and xWDM)
- [Time-division multiplexing](https://en.wikipedia.org/wiki/Time-division_multiplexing) (SONET, SDH, T1, E1...)
- [Statistical multiplexing](https://en.wikipedia.org/wiki/Statistical_time_division_multiplexing) (cells, frames, packets, datagrams...).

There are no flows (apart from bit streams) in frequency- or time-division multiplexing, so we're left with statistical multiplexing, and if we call whatever we're switching "packet," every non-(F\|T)DM system is a packet-switching system.

### It's All Packet-Based

Every single device operating at layers 2-4 (TDM and FDM work on layer 1) that I've seen in my life does the same thing:

- Receive a packet;
- Inspect the packet header and extract the relevant fields;
- Perform a forwarding table (or TCAM) lookup to find the output port(s);
- Send the packet to output queue(s).

I still haven't seen an OpenFlow-based or any other flow-based system that would do anything fundamentally different.

Flow-based technologies that are envisioned today thus **cannot** exceed the packet-based technologies because every flow-based system switches packets, and I sincerely hope the claim I quoted above wasn't meant to be along the lines of "[*virtual circuit*](https://en.wikipedia.org/wiki/Virtual_circuit) *switching will exceed the capabilities of* [*connectionless*](https://en.wikipedia.org/wiki/Connectionless_communication) *switching"*, because we've seen too many times how well that worked.
