---
url: /2012/11/ip-packet-delivery-confirmation/
title: "IP Packet Delivery Confirmation"
date: "2012-11-02T07:26:00.000+01:00"
tags: [ Internet, IP routing ]
---
Thomas wanted to check whether the IP traffic is actually delivered to a remote site and sent me the following question:

> I would like to know whether the packets I sent from site A to site B have been received. I don't want to create test traffic using **ip sla**; I would like to know that the production traffic has been delivered. I could use ACL counters, but I'm running a full mesh of tens of sites. Ipanema does this very well, but I'm surprised that this doesn't exist on Cisco IOS.

Short answer: that's not how the Internet works.
<!--more-->
One of the fundamental architectural principles of the Internet is *smart hosts with simple core*. As stated in [RFC 1958](https://tools.ietf.org/html/rfc1958) (section 2.3):

> \[...\] any network, however carefully designed, will be subject to failures of transmission at some statistically determined rate. The best way to cope with this is to accept it, and give responsibility for the integrity of communication to the end systems.

The routers are by definition simple devices that forward individual packets; the transport protocol implemented in the end hosts should take care of reliable data delivery. Quoting from [RFC 3439](https://tools.ietf.org/html/rfc3439) (section 2.1):

> \[...\] end-to-end protocol design should not rely on the maintenance of state (i.e., information about the state of the end-to-end communication) inside the network. Such state should be maintained only in the endpoints, in such a way that the state can only be destroyed when the endpoint itself breaks.

The benefits of this architecture are clear: almost everything (including voice and streaming video) is transported across IP today due to IP's cost efficiency.

{{<note info>}}Introducing state in the network (example: tracking packets) always increases complexity and reduces performance. Read [RFC 3439](https://tools.ietf.org/html/rfc3439) for more details.{{</note>}}

There have been technologies that maintained per-session state within the network: [X.25](https://en.wikipedia.org/wiki/X.25), [SNA](https://en.wikipedia.org/wiki/IBM_Systems_Network_Architecture) and ATM-to-the-desktop are prime examples. Their current popularity reflects their performance, cost efficiency, and scalability. Fibre Channel also ensures (almost) lossless transport across the fabric. Price-per-port comparison between 8Gbps FC and 10GE (non-DCB/FCoE) switches should give you an idea of the relative complexity of the two approaches (hint: to get the real picture, do the comparison without the transceivers).

Finally, the application acceleration solutions almost always replace end-to-end TCP sessions with their own protocol, terminating TCP sessions locally (and thus maintaining per-session state) and using a proprietary protocol between individual sites.

Monitoring end-to-end packet delivery performance in an application acceleration solution is thus trivial; you could do the same thing by monitoring the tcpRetransSegs variable in [TCP MIBs](https://tools.ietf.org/html/rfc4022) on individual hosts.
