---
bgp-security_tag: rpki
date: 2010-04-30 19:19:00.002000+02:00
series: bgp-security
tags: [ security, BGP ]
title: And We Thought BGP Was Insecure
url: /2010/04/and-we-thought-bgp-was-insecure/
---
Every now and then an incident reminds us how vulnerable BGP is. Very few of these incidents are intentional (the [Pakistan vs. YouTube](/2008/02/building-customer-resilient-bgp/) is a rare exception) and [few of them are propagated far enough to matter on a global scale](https://web.archive.org/web/20100426010426/http://www.renesys.com/blog/2010/04/how-to-build-a-cybernuke.shtml) (archived) ([bugs in BGP implementations are scarier](/2009/02/oversized-as-paths-cisco-ios-bug/)). Most of these incidents could be prevented with either Secure BGP or Secure Origin BGP but it looks like [they will not be implemented any time soon](/2010/03/secure-bgp/).
<!--more-->
Contrary to that, the e-business transactions protected with SSL certificates look well protected ... until you start exploring the details. As Kurt Seifried documented in Linux Magazine, [almost anyone can become a root CA and issue certificates for any domain](https://web.archive.org/web/20100414205427/http://www.linux-magazine.com/w3/issue/114/054-055_kurt.pdf) (archived) and it's quite easy to get certificates for well-known domains. If you like a bit more in-depth discussion, read [*Certified Lies: Detecting and Defeating Government Interception Attacks Against SSL*](https://web.archive.org/web/20100821082654/http://files.cloudprivacy.net/ssl-mitm.pdf) (archived) ... and don't forget that an [appliance performing the MITM attacks is on the market](https://web.archive.org/web/20100502085428/http://www.wired.com/threatlevel/2010/03/packet-forensics/) (archived).

The moral of this story: no technology, no matter how sophisticated, can help you if another link in the chain-of-trust is broken (and the broken link is often a human problem), while an inherently unsecure protocol can be made pretty safe by following common-sense best practices ... but you knew that already, didn't you?
