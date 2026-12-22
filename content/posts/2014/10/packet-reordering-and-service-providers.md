---
url: /2014/10/packet-reordering-and-service-providers/
title: "Packet Reordering and Service Providers"
date: "2014-10-13T07:59:00.000+02:00"
tags: [ TCP, Internet, QoS, WAN ]
---
My "[*Was it bufferbloat*](/2014/10/bufferbloat-killed-my-http-session-or/)*?*" blog post generated an unexpected number of responses, most of them focusing on a side note saying "*it looks like there really are service providers out there that are clueless enough to reorder packets within a TCP session*". Let's walk through them.
<!--more-->
> Why do you say that out-of-order packets are SP's issue? SP only provides IP connectivity and does not care about TCP sessions?

The out-of-order packets are definitely not SP's issue. After all, they don't care if I get reduced TCP throughput (see "[*Per-Packet Load Balancing Interferes with TCP Offload*](/2014/03/per-packet-load-balancing-interferes/)" and related comments for more details). They are, however, usually the ones causing the reordering.

{{<note>}}
Packet reordering is obviously a bad thing within a data center, but it's unclear how much (if any) damage is done by packet reordering on low-speed, high-delay links. Links to reasonably authoritative material are highly appreciated.
{{</note>}}

> I also thought that TCP segment reordering is a job of the Transport layer, which is a layer on the client and server, and what in the middle are not aware of.

TCP segment *reassembly* into a [seamless stream](/2014/09/tcp-is-stream-protocol/) is the job of the transport layer, but do keep in mind that the transport layer (TCP code in the receiving host, to be more precise) can do its job better and faster if the packets are not reordered. As soon as the packets start arriving out of sequence, the TCP receiver doesn't know whether they were reordered or lost in transit, and has to start considering recovery actions.

> Different packets in the same session are not guaranteed to take the same path through the Internet.

Agreed, but that's not nice and is best avoided if at all possible.

> And if Apache sent all the data, the client should get all the data, before they process the closing of the TCP stream.

Precisely at this point the Reality decided to raise its unpredictable head and disagree.

### Why Are TCP Packets Reordered?

One of the readers wrote:

> Due to various path and link load-balancing methods, different packets can take a different path, and some might be queued differently along the path, or the path might have a different latency \-- resulting in unpredictable ordering.

While he's correct, his argument is slightly academic. Most networking equipment implements 5-tuple load balancing (or [per-port load balancing](/2006/12/per-port-cef-load-sharing/)) for a reason: it's not safe to send the packets of the same session over multiple paths (particularly if they are UDP packets). [Brocade is the only vendor that can do per-packet load balancing without reordering packets](/2011/04/brocade-vcs-fabric-has-almost-perfect/), and even they're limited to parallel links that have to be terminated on the same ASIC on two adjacent boxes.

Using per-packet load balancing (where you'd send packets of the same session over multiple paths with different latencies) is rarely implemented in practice -- it would generate too many unnecessary support calls.

Some people quote routing protocol convergence as the cause of reordered packets. Yet again, they are correct from the academic perspective, but I don't expect a service provider to change network topology (which would result in potential reordering) every few seconds.

The same reader did identify the probable cause for most packet reordering we see: packets from the same stream are *queued differently*, either due to different forwarding paths they take within a device or due to landing in different queues.

**Why would two packets from the same session land in different queues?** The only reason I can see is rate limiting with out-of-contract packet remarking (set a different DSCP value on out-of-contract packets) followed by a queuing configuration that puts out-of-contract packets in a different queue.

**How can I fix that?** Don't use different queues; use WRED with different weights, ensuring the out-of-contract packets get dropped way before you start dropping in-contract packets.

