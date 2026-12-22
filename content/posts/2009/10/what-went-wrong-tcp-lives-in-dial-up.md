---
date: 2009-10-19T06:36:00.000+02:00
tags: [ what went wrong, Internet ]
title: 'What Went Wrong: TCP Lives in the Dial-Up World'
url: /2009/10/what-went-wrong-tcp-lives-in-dial-up/
---
As expected, my "[the socket API is broken](/2009/08/what-went-wrong-socket-api/)" post generated numerous comments, many of them missing the point (for example, someone scolded me for quoting Wikipedia and not the official Linux documentation). I did not want to discuss the intricate technical details of the various incarnations of the API but the generic stupidity of having to deal with low-level networking details in the application.

Fabio was kind enough to provide the recommended method of using the Socket API from **man getaddrinfo**, effectively proving my point: why should every application use a convoluted function when all we want to do (in most cases) is connect to the server?
<!--more-->
Patryk went even further and claimed that the socket API provides "basic functionality" and that *libc* is not the right place for anything more. Well, that mentality caused most of the IPv4-to-IPv6 application-related issues: obviously the applications developed before IPv6 was a serious consideration had to be rewritten because all the low-level code was embedded in the applications, not isolated in the library. A similar problem has [effectively stalled SCTP deployment](/2009/08/what-went-wrong-sctp/).

However, these are not the only problems we're facing today. Even if the application properly implements the "try connecting to multiple addresses returned by DNS" function, the response time becomes unacceptable due to the default TCP timeout values coded in various operating systems' TCP stacks.

For example, it takes up to three minutes for a TCP **connect** call to time out on a Fedora-11 Linux distribution (the **connect** call aborts immediately if an intermediate router sends back an ICMP unreachable reply and the ARP timeout causes an abort in three seconds). Windows XP is slightly better; the default timeout is set at 20 seconds.

{{<note update>}}
**2026-12-22:** Things are (hopefully) a bit better in 2026, but we still don't have a ubiquitous solution that one could grab and use across programming languages or operating systems.
{{</note>}}

You might wonder what prompted the TCP designers to choose these exceedingly large values. TCP was designed more than 20 years ago when the analog dial-up modems were commonly used to connect to the Internet. These modems could take a minute (or longer) to establish the connection, and if you wanted to have a reliable TCP session setup, you had to wait significantly longer before aborting the session setup system call. The Internet has changed dramatically in the meantime, but nobody ever bothered changing the defaults.

{{<note>}}
If you want to rush and write a comment on how the default can be changed, you're yet again missing the point: we cannot implement multihomed IP hosts using more than one IP address due to the crazy default TCP timeout values. As soon as the first address becomes unreachable, the session establishment time (for an average user using out-of-the-box software) becomes unacceptable.
{{</note>}}