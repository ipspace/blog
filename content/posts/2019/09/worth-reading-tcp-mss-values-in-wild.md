---
url: /2019/09/worth-reading-tcp-mss-values-in-wild/
title: "Worth Reading: TCP MSS Values in the Wild"
date: "2019-09-18T09:32:00.000+02:00"
tags: [ Internet ]
---
In [Never-Ending Story of IP Fragmentation](/kb/Internet/PMTUD/) I described how you could use TCP Maximum Segment Size to minimize the impact of IP fragmentation and PMTUD blackholes ([more details on TCP MSS clamping](/2013/01/tcp-mss-clamping-what-is-it-and-why-do/))... but one has to wonder how people use TCP MSS in the wild and what values you might see.

As is often the case, Geoff Houston found a way to measure them, and published the answer: [TCP MSS Values](https://www.potaroo.net/ispcol/2019-07/mss.html)
