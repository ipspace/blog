---
title: "Recap: Partial or Full Internet Routing Table"
date: 2026-12-11 08:13:00+0100
tags: [ BGP, Internet ]
series: vagg
vagg_tag: recap
---
The [Default Routes or Full BGP Table for Internet Access?](/2026/12/partial-or-full-internet-routing/) blog post resulted in several highly relevant comments on [LinkedIn](https://www.linkedin.com/posts/ivanpepelnjak_this-feels-like-another-never-ending-story-share-7534161531345924098-p9Dm/?utm_source=share&utm_medium=member_ios&rcm=ACoAAAF0NisBME_cExE6SWQqx9fCT6lHPXgRxA4) and [my blog](https://blog.ipspace.net/2026/12/partial-or-full-internet-routing/#comments), so I decided to summarize them (with links to original comments):

---

As is often the case, the optimal answer depends on your hardware. If you need high-speed links and don't want to pay for ridiculously expensive high-end routers, you'll have to [optimize the forwarding tables](https://blog.ipspace.net/series/vagg/). Not surprisingly, Nicola Modena [made the same point](https://blog.modena.to/2020/05/switch-as-internet-border-router-firt) during one of his ITNOG presentations ([HT](https://lnkd.in/p/dezKh8Ai): [Blake Willis](https://www.linkedin.com/in/willisblake/))
<!--more-->
OTOH, [Michael Hallager](https://www.linkedin.com/in/michael-hallager/) is [straight in the *take the full routing table* camp](https://lnkd.in/p/dGuYHVcr):

* One ISP may have a better route to a given destination than the other, so the full table gives you the most value out of both connections.
* He sees no reason not to accept the full table, and says an ordinary router such as a MikroTik CCR2004 handles it easily.

It's worth noting that MikroTik uses software-based forwarding (where the forwarding-table sizes don't matter) and provides 20-30 Gbps of throughput (based on the [published specs](https://mikrotik.com/product/ccr2004_16g_2splus#product_specification)), while you can apply Nicola's ideas to data center switches providing 50+ Tbps throughput. I would also measure the convergence time after a link/neighbor loss before deciding on the final design.

Anyway, what Michael is missing is that most of the entries in the full BGP table are irrelevant (do you really care how to reach [Fiji Airports](https://bgp.he.net/AS135647)?). [Darren Starr](https://www.linkedin.com/in/darrenrstarr/) agreed. Here are [his recommendations](https://lnkd.in/p/dySpEeMs):

* Check a looking glass at each upstream first. In a country like Norway, two ISPs usually have nearly identical AS-path lengths to almost every remote AS, so a full table gives you nothing useful.
* Things could be different if you connect to providers in two different countries, but even then, the two ISPs probably peer with each other, and that peering is likely faster or lower-latency than your own link. That makes the full table even less valuable.

His summary: the traditional answer is "take the full table if you can get it", but the pragmatic answer is that you are unlikely to benefit from it.

Finally, James Harr [described the details of a scenario](https://blog.ipspace.net/2026/12/partial-or-full-internet-routing/#3116) where taking a default route from an upstream provider plus partial routes from a national IXP backfired because the content provider advertised more-specific anycast prefixes only to some peers but not others, while expecting everyone to follow the more-specific paths.

It's hard to say without knowing the details, but I'm guessing that my *take the best local neighborhood routes from everyone plus the default from your upstream* advice might have worked in that scenario as well, but his scenario definitely provides a nice counter-example to the simplistic virtual aggregation approach (*do not install routes that share the next hop with the default route*).
