---
date: 2016-06-06T13:25:00.004+02:00
tags: [ scalability ]
title: Every Product Needs to Scale… to a Point
url: /2016/06/every-product-needs-to-scale-to-point/
---
A long time ago in a [podcast far far away](https://packetpushers.net/podcasts/heavy-networking/hn242-where-have-all-the-good-staff-gone/), Greg and Ethan pondered whether networking solutions need to scale or not, and obviously one cannot disagree with their generic conclusion that enterprises need just-good-enough solutions and not Google-scale architectures.

However, do keep in mind that:
<!--more-->
- Not all enterprises are of the same size. Something that works wonderfully for a single-site SMB shop might not work for a larger enterprise;
- Sometimes a solution doesn't scale even to the small enterprise size ([OpenFlow-based load balancing comes to mind](/2015/12/could-we-use-openflow-for-load-balancing/)) or is so broken that it [should never have been allowed to escape from PowerPoint slides](/2011/09/long-distance-irf-fabric-works-best-in/);
- A solution that can survive Google-scale deployment is obviously better engineered and implemented than a hodgepodge of kludges thrown together until the mix [worked in a PoC lab](https://web.archive.org/web/20160616025424/http://etherealmind.com/blessay-proof-of-concept-testing-should-never-happen/) (archived), so you might be better off using that solution than an "enterprise-grade" product designed to [exploit lack of inter-team communication](/2013/01/long-distance-vmotion-stretched-ha/).

In any case, the right answer (as always) is *it depends*, and if you want to go beyond that (and you should), you have to:

- Understand the requirements (both functional requirements and [expected traffic load](/2014/10/all-you-need-are-two-top-of-rack/));
- [Understand the architecture and the limitations of the solution(s)](/2015/03/response-why-technology-still-matters/) you're considering for your deployment;
- Select the optimal solution that meets your requirements.

BTW, following this process might make you worthy of having the [*architect*](https://en.wikipedia.org/wiki/Architect) or [*engineer*](https://en.wikipedia.org/wiki/Engineer) job title. [Buying an enterprise product because you trust your beloved $vendor](/2016/01/the-sad-state-of-enterprise-networking/) makes you a consumer.

### Getting Hands Dirty

Are you building a new data center and trying to figure out which vendor to go with? You'll find an overview of potential requirements to consider and fabric architectures in the [Data Center Fabrics webinar](https://www.ipspace.net/Data_Center_Fabrics). Prefer a more interactive approach? You'll get plenty of that in the [*Building the Next-Generation Data Center*](https://www.ipspace.net/Building_Next-Generation_Data_Center?utm_source=blog) online course.
