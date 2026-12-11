---
bgp-os_tag: general
date: 2018-08-08 11:04:00+02:00
series: bgp-os
tags: [ SDN, BGP ]
title: Another Benefit of Open-Source Networking Software
url: /2018/08/another-benefit-of-open-source/
---
You probably know my opinion on [nerd knobs](/2015/08/musing-on-nerd-knobs/) and the [resulting complexity](/2018/04/is-ospf-unpredictable-or-just-unexpected/), but sometimes you desperately need something to get the job done.

In the traditional vendor-driven networking world, you might be able to persuade your vendor to implement the knob (you think) you need in 3 years by making it a mandatory requirement for a $10M purchase order. In the open-source world, you implement the knob, write the unit tests, and submit a pull request.
<!--more-->
This is exactly what [Donatas Abraitis](https://www.linkedin.com/in/ton31337/) did when he [figured out FRR cannot set additional attributes on BGP default routes](https://web.archive.org/web/20191019021918/http://blog.donatas.net/blog/2018/07/27/frr-bgp-default-originate/) (archived) and Russ White [merged the patch into FRR master branch](https://github.com/FRRouting/frr/pull/2755/commits/c2e10422033771da9f12a4a283b0bc767240a3d8) last week. Problem solved.

Obviously not everyone has the necessary development skills, and it might not make sense to Google-and-stumble your way through the obstacle maze to get the functionality you need, but you can always engage consulting companies like [Igalia](https://www.igalia.com/) like a [large ISP looking for high-performance NFV solutions did](/2016/03/x86-based-switching-at-ludicrous-speed/).
