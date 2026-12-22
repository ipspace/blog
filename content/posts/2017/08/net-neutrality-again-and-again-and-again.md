---
url: /2017/08/net-neutrality-again-and-again-and-again/
title: "Net Neutrality (Again and Again and Again)"
date: "2017-08-03T07:33:00.000+02:00"
tags: [ Internet ]
---
*Net neutrality* is one of those topics that should never have existed, but of course it inevitably erupts every so often, so here we go...

Not so long ago [Robert Graham](https://twitter.com/erratarob) published his [anti-net-neutrality arguments](https://blog.erratasec.com/2017/07/defending-anti-netneutrality-arguments.html) which are (no surprise) not much different from what I wrote when I still cared about this argument ([here](/2009/06/internet-socialism-all-i-can-eat/), [here](/2009/07/followup-all-i-can-eat/), [here](/2010/07/p2p-traffic-is-bad-for-network/) and [here](/2010/07/p2p-traffic-and-internet-part-2/)). While I agree with his overall perspective, I completely disagree with his view of Comcast's initial response to network congestion.
<!--more-->
A brief recap of the facts (as I remember them):

- BitTorrent users totally congested Comcast's cable network(s);
- Comcast responded by inspecting user traffic (bad) and sending spoofed TCP RST messages (really bad) to make BitTorrent unusable;
- Not surprisingly, they didn't want to admit they were doing it till they were caught red-handed.

After all the brouhaha that fueled the whole Net Neutrality argument (thank you, Comcast) and the FCC getting involved, Comcast finally implemented what they should have done in the first place: throttling *all traffic* of high-volume users during network congestion periods *and* making their behavior public and well documented (it's described in [RFC 6057](https://tools.ietf.org/html/rfc6057)).

As for the other grudge Robert has with Comcast (data caps): as I [wrote in 2010](/2010/06/need-for-internet-data-caps/), there are two ways to deal with users generating significantly more traffic than the average.

- You can identify and throttle/police them (what a user-friendly ISP would do);
- You can try to squeeze more money out of them (what most other ISPs are doing).
