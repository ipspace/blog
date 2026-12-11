---
bgp-read_tag: security
date: 2008-09-01 15:25:00.001000+02:00
series: bgp-read
tags: [ security, BGP ]
title: Practical BGP-Based Hijack/Man-in-the-Middle Attack
url: /2008/09/practical-bgp-based-hijackman-in-middle/
---
One of the presentations at Defcon 16 [demonstrated](https://www.youtube.com/watch?v=oWdjsfsS_Do) how you can exploit the Internet Service Providers' common laziness to hijack any prefix you want (just ask YouTube). Nothing new so far, but the part where they fake the AS path in the hijacked announcement to create a safe (hijack-free) conduit back to the destination is brilliant, and the TTL manipulation is the icing on the cake.

Of course this is a well-known BGP vulnerability (actually, implementation sloppiness on the part of ISPs) that [we've been writing about for a long time](https://web.archive.org/web/20080922155333/http://searchtelecom.techtarget.com/generic/0,295582,sid103_gci1307417,00.html#improve) (archived), but the Defcon presentation is probably the first documented step-by-step recipe for a realistic MITM attack.
