---
date: 2010-03-29T06:35:00.007+02:00
tags: [ firewall, FTP, what went wrong, Internet ]
title: The FTP Butterfly Effect
url: /2010/03/ftp-butterfly-effect/
---
Anyone dealing with FTP and firewalls has to ask himself, "What were those guys ~~smoking~~ thinking?" As we all know, FTP is ~~seriously broken~~ interestingly-designed:

- Command and data streams use separate sessions.
- Layer-3 addresses and layer-4 port numbers are carried in layer-7 messages.
- The FTP server opens a reverse session to a dynamic port assigned by the FTP client.
<!--more-->
Once upon a time, there was a very good reason for this weird behavior. As Marcus Ranum explained in his *[Internet nails](https://www.youtube.com/watch?v=o59mQhBiUo4)* talk @ TEDx (the title is based on the [*For Want of a Nail*](https://en.wikipedia.org/wiki/For_Want_of_a_Nail_(proverb)) rhyme), the original FTP program had to use two sessions because the sessions in the original (pre-TCP) Arpanet network were unidirectional. When TCP was introduced and two sessions were no longer needed (or, at least, they could be opened in the same direction), the programmer responsible for the FTP code was simply too lazy to fix it.

The list of problems created by someone saving a few hours of coding is long. The original sin was the widespread acceptance of the stupid idea that it's OK to use server-to-client sessions and embedded layer-3 addresses in an application data stream. As the programmers are usually not too versed in networking protocols, they looked at past examples whenever coding a new application and decided they could do the same thing; we've thus ended up with numerous broken applications (including SIP) that need stateful firewall inspection and application-level gateways (ALG) to work with NAT.

Just imagine how much simpler our life would be if we only had to deal with client-to-server TCP sessions with no embedded addresses, or if the [TCP/IP protocol stack had a session layer](/2009/08/what-went-wrong-tcpip-lacks-session/) that would solve the peer-to-peer issues once and for all in a central piece of code.
