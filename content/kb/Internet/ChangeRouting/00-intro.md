---
kb_section: ChangeRouting
kb_parent: Internet
minimal_sidebar: true
title: Changing the Routing Protocol in Your Network
toc_title: Introduction
tags: [ IP routing, EIGRP, OSPF ]
eigrp_tag: deploy
ospf_tag: mp
date: 2007-10-01 08:00:00+0200
alt_section: posts
index: true
url: /kb/Internet/ChangeRouting/
---
Selecting the right IP routing protocol is one of the most important decisions in the network design phase. But even after careful consideration of all facts known to you at that time, you might get it wrong and have to change the routing protocol after the network has been deployed. In this article, I'll give you some suggestions on how to do that in a moderately complex network.
<!--more-->
There might be a number of reasons that would force you to change the routing protocol (I'm assuming you're not one of those unhappy people who have decided their network is small enough to use RIP):

* If you've decided to go with EIGRP, you might be forced to switch to OSPF to be able to integrate equipment from multiple vendors in your network or to deploy MPLS traffic engineering.
* If you've chosen OSPF and have a large network that cannot use route summarization, IS-IS might be a better choice, as its implementations might scale better in very large networks.
* You might have chosen IS-IS, but discovered that although it's a standard routing protocol, it's not supported by all the equipment you'd like to integrate into your network.

{{<note migrated>}}
This article was written in 2007 and republished on ipSpace.net in December 2026.
{{</note>}}

## It's Not Simple

Before giving you a sample blueprint for the routing protocol migration, it's fair to give you a few warnings. Unless your network has just a few routers, changing the brains of your network (that's the essential function of the IP routing protocol) is a *complex project* that requires *careful design*, *project management* and *expert knowledge*. If you don't have all these ingredients readily available, you'd be best off partnering with a Professional Services organization. But even if you decide to do it on your own, make sure you have:

* Thoroughly documented the network structure before the migration (some of the worst nightmares can be caused by unknown backdoor links between sites or undocumented route redistributions).
* Prepared a well-understood roll-out plan and a roll-back procedure in case you encounter unexpected complications in the roll-out phase.
* Developed test procedures to check the network stability and proper route propagation and IP routing table computation after the migration.

Assuming you did your homework, let's see how you would change the routing protocol in a network using no summarization and no route redistribution. The individual migration steps are illustrated with diagrams and printouts from a sample network described in the next section.
