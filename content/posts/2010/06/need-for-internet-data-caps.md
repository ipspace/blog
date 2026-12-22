---
date: 2010-06-14T06:55:00.001+02:00
tags: [ service providers, Internet ]
title: The Need for Internet Data Caps
url: /2010/06/need-for-internet-data-caps/
---
A few days ago my friend Greg (also known as @*etherealmind*) wrote [an interesting tweet](https://twitter.com/etherealmind/status/15856743844) (probably prompted by the change in AT&T data plans):

> If a data cap doesn't affect 97% of users, why bother implementing it at all? Surely the 3% can be that significant?

A few of us immediately responded that the 3% could represent 80 (my guess) to 97% (*@icemarkom*) of the traffic. As I've been tracking my home Internet connection with MRTG for over a year, I was also able to get some hard facts (although the sample size is admittedly very small). We're pretty heavy internet users (no limits on what my teenage kids are doing and I'm mostly working from home), but the average yearly utilization of my 20 Mbps pipe is only 180 Kbps or less than 1% of its capacity (still, over a year, that's almost 700 GB of data or 350 months of AT&T's DataPro plan).
<!--more-->
Now, imagine that someone deploys a "popular" FTP or BitTorrent server on his home PC. With hundreds of concurrent TCP sessions, it's very easy to reach constant saturation of the 20 Mbps (or 100 Mbps) link. The ratio between my average Internet utilization and his is 1:100 (and, as said above, I'm probably already in the top 5%).

{{<note info>}}
This time I don't have to repeat my "[All-you-can-eat Internet mentality](/2009/06/internet-socialism-all-i-can-eat/)" rant; Steve Foskett wrote two blog posts along a very similar line of thinking: [*The End of Unlimited Data: The Buffet*](https://blog.fosketts.net/2010/06/02/unlimited-data-part-1-buffet/?utm_source=ioshints&utm_campaign=ioshints) and [*The End of Unlimited Data: Who's Being Subsidized?*](https://blog.fosketts.net/2010/06/03/unlimited-data-part-2-whos-subsidized/?utm_source=ioshints&utm_campaign=ioshints){{</note>}}

Obviously, the Service Providers have two ways to handle the resource hogs: charge them or police them (for example, temporarily lowering their access speed). Most of them choose the obvious solution, trying to collect as much easy money as possible. The smart ones try to match their customers' expectations by prioritizing in-contract traffic or rate-limiting specific traffic types and even showing how well they're doing in a real-time graph.

{{<note update>}}
**2026-12-22:** Broken links removed from the last paragraph; I hope there are still ISPs doing a good job in 2026.
{{</note>}}

