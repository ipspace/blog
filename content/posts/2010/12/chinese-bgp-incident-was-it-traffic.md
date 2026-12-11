---
bgp-security_tag: incidents
date: 2010-12-03 07:23:00.002000+01:00
series: bgp-security
tags: [ security, workshop, Internet, BGP ]
title: 'Chinese BGP Incident: Was It a Traffic Hijack?'
url: /2010/12/chinese-bgp-incident-was-it-traffic/
---
You're probably familiar with the [April fat fingers incident](https://web.archive.org/web/20101209093933/http://bgpmon.net/blog/?p=282) (archived) in which Chinanet (AS 23724) originated \~37.000 prefixes for about 15 minutes. The incident made it into the annual report of US Congress' *U.S.-China Economic and Security Review Commission* ([page 243 of this PDF](https://web.archive.org/web/20101205082527/http://www.uscc.gov/annual_report/2010/Chapter5_Section_2(page236).pdf) (archived)) and the media was more than happy to pick it up (Andree Toonk has a whole list of links in [his blog post](https://web.archive.org/web/20101209092534/http://bgpmon.net/blog/?p=323) (archived)). We might never know whether the misleading statements in the report were intentional or just a result of clueless technical advisors, but the facts are far away from what they claim:
<!--more-->
- [Chinese ISP advertised \~37.000 prefixes](https://web.archive.org/web/20101209093933/http://bgpmon.net/blog/?p=282) (archived). Most of the world ignored those prefixes as there were better paths to the destination AS.
- Even if the Chinese managed to attract traffic destined to third-party AS, the [amount of traffic was not significant](https://web.archive.org/web/20101208133121/http://asert.arbornetworks.com/2010/11/china-hijacks-15-of-internet-traffic/) (archived).
- It's possible to [hijack the Internet traffic and perform a true man-in-the-middle attack](https://www.defcon.org/images/defcon-16/dc16-presentations/defcon-16-pilosov-kapela.pdf), but [there are ways to detect the hijack remotely](https://web.archive.org/web/20110612002415/http://www.renesys.com/blog/2009/02/stealing-the-internet-back-1.shtml) (archived). I haven't seen an article supporting the intercept-and-analyze hypothesis yet.
- There were a few packets taking the long route around the world ([Renesys has an excellent analysis](https://web.archive.org/web/20101126223314/http://www.renesys.com/blog/2010/11/chinas-18-minute-mystery.shtml) (archived)), but the Chinese probably saw just one half of the traffic, unless they inserted a proxy server in the path ... in which case the logs at the affected web servers would show significant increase in the number of requests originating in China.

The publicity of this incident might be a good thing if the lesson learned would be "we have to secure BGP routing". Fat chance, [we made no progress in over a decade](/2010/03/secure-bgp/). The reason we're making no progress -- people who would have to invest in the infrastructure (ISPs) are different from the people who would benefit most (content providers). Yet another failure of the current Internet business models that I'm describing in the [*Upcoming Internet Challenges*](https://www.ipspace.net/Upcoming_Internet_Challenges) webinar.
