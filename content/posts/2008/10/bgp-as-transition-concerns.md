---
date: 2008-10-23 07:00:00+02:00
tags: [ BGP ]
title: "BGP Autonomous Systems Transition: The 10 Biggest Concerns"
series: bgp-config
bgp-config_tag: asn
rescued: 2026-12-20 08:00:00
---
Recently I had a meeting with a visibly nervous enterprise customer who got extremely upset by an alarming announcement from his [regional Internet registry](https://www.ripe.net/news/asn-32-pr2008.html) (RIR) explaining that the Autonomous System (AS) number format used by Border Gateway Protocol (BGP), one of the Internet's core protocols, will change in a few months. The customer is multi-homed to two Internet Service Providers (ISPs), and his two obvious questions were: What do I have to do about it, and is the equipment I bought supporting this change?
<!--more-->
{{<st_rescue year="2008" title="BGP Autonomous Systems transition: The 10 biggest concerns">}}

Yes, it's true that the pool of BGP Autonomous System numbers is being depleted. The Internet community has decided to replace 2-byte AS numbers with 4-byte AS numbers, while at the same time guaranteeing indefinite backward compatibility with old equipment. In two years, you or your customers will probably not be able to get a 2-byte AS number, and you should start preparing for that.

In most cases, you will have to upgrade your routers and your network management software before you can support 4-byte AS numbers. But most equipment vendors aren't ready for the change, so use whatever leverage you have to push them to implement it before it's too late.

If you're going to have a conversation about the changes with a customer or your boss in the near future, here are some of the typical questions raised during a transition like this and answers that will probably help you calm anxious execs during the impending transition to a new Autonomous System number format.

### Is This Change Important?

Absolutely. The current numbering scheme allows for up to 64,500 AS numbers, and with everyone trying to get multi-homed (connected to more than one ISP), we're running out of AS numbers. The existing 2-byte AS numbers pool is [predicted to be exhausted in 2011](https://www.potaroo.net/tools/asn16/). We have to have a worldwide tested production-grade infrastructure well before that.

### Do I Need to Panic About This?

Absolutely not. The changes to BGP, described in [RFC 4893](https://www.ietf.org/rfc/rfc4893.txt), ensure that the "old" BGP routers can interoperate with the "new" BGP routers indefinitely.

### How Is Interoperability Achieved?

Whenever an AS number higher than 65535 (the upper limit of the 2-byte AS numbers) is encountered in the BGP attributes -- for example, in the AS path -- which would have to be sent to the "old" BGP routers, it's replaced with AS 23456. The 4-byte BGP attributes are transparently propagated across the "old" BGP world, assuming the vendors did not stray too far from the BGP standard in their implementation.

### Do I Have to Do Something If I'm an Existing End-Customer?

Not at all. You can run the "old" BGP forever. You might experience minor inconveniences if you use AS-path filters, as you will not be able to match 4-byte AS numbers in the AS path.

### Can I Use a New 4-byte AS Number Assigned to Me with Old Equipment?

No. Your equipment has to support the 4-byte AS numbers, although you can use your 4-byte AS number to peer with "old" BGP routers.

### Do I Have to Do Something If I'm an ISP?

In the short term, no. You can even connect a "new" BGP customer if you use AS 23456 as their AS number, regardless of the actual 4-byte AS number they got from RIR. In the long term, however, you will have to upgrade.

### Will It Hurt Me in the Long Run?

Yes. Without support for 4-byte AS numbers, you will not be able to enforce routing policies based on AS path. For example, you will not be able to enforce non-transit contractual rules on your customers. You may also experience problems with your BGP peers if you need to send them 4-byte BGP communities, which you can't do from an "old" BGP router.

### What Else Do I Have to Do?

Even if your routers support 4-byte AS numbers, check all the network management software you use in your deployment/operations. If you use AS numbers anywhere in your network management software (for example, to generate AS-path filters automatically), you may need to modify or upgrade your software.
