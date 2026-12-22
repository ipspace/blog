---
date: 2020-03-12T09:21:00.000+01:00
tags: [ design, worth reading ]
title: 'Worth Reading: 10 Optimizations on Linear Search'
url: /2020/03/worth-reading-10-optimizations-on/
---
Stumbled upon an [article by Tom Limoncelli](http://queue.acm.org/detail.cfm?id=2984631). He starts with a programming question (skip that) but then goes into an interesting discussion of what's really important.

Being focused primarily on networking, this is the bit I liked most (another case of *[Latency Matters](/2020/02/video-end-to-end-latency-is-not-zero/)*):
<!--more-->
> I once observed a situation where a developer was complaining that an operation was very slow. His solution was to demand a faster machine. The sysadmin who investigated the issue found that the code was downloading millions of data points from a database on another continent. The network between the two hosts was very slow. A faster computer would not improve performance.
>
> The solution, however, was not to build a faster network, either. Instead, we moved the calculation to be closer to the data.

Lesson learned: always figure out the real problem and the most effective way of solving it as opposed to [pushing the problem down the stack](/2013/04/this-is-what-makes-networking-so-complex/) or [into the cloud](/2020/02/the-myth-of-scaling-from-on-premises/).
