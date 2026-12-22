---
date: 2015-06-04T07:47:00.000+02:00
tags: [ SDN, data center, fabric, OpenFlow ]
title: Vertically Integrated Musings
url: /2015/06/vertically-integrated-musings/
---
Packet Pushers podcast is a constant source of inspiration for my blog posts. Recently I stumbled upon [Rob Sherwood's explanation of how they package Big Cloud Fabric](https://packetpushers.net/podcasts/heavy-networking/hn232-big-switch-networks-on-the-state-of-open-networking-sponsored/):

> It's a vertically integrated solution, from Switch Light OS to our SDN controller and Big Cloud Fabric application.

Really? What happened to openness and disaggregation?
<!--more-->
You might remember every overly zealous SDN pundit or whitebox evangelist telling you networking sucks due to [monolithic vertically integrated solutions](https://perspectives.mvdirona.com/2010/10/datacenter-networks-are-in-my-way/)... and what happens when a startup ditches religion and turns to engineering to implement something that [has a fighting chance of running in a production network](/2015/02/big-cloud-fabric-scaling-openflow-fabric/)? You get a vertically integrated solution because *that's the thing that you can make to work today* as opposed to works-best-in-PowerPoint dreamland ideas we hear about all the time.

Don't get me wrong: I'm not trying to judge whether vertically integrated solutions are good or bad, and there are definite advantages of separating hardware from software licenses. All I'm saying is that once we get beyond meaningless claims that don't have to be backed up with something that works, you [can't get rid of lock-in](/2015/01/lock-in-is-inevitable-get-used-to-it/) and [whitebox switching remains primarily a margin-shifting exercise](/2015/03/whitebox-switching-and-open-source/).
