---
url: /2018/06/worth-reading-discovering-issues-with/
title: "Worth Reading: Discovering Issues with HTTP/2"
date: "2018-06-15T08:50:00.000+02:00"
tags: [ TCP, Internet ]
---
A while ago I found an interesting analysis of [HTTP/2 behavior under adverse network conditions](https://www.twilio.com/blog/2017/10/http2-issues.html). Not surprisingly:

> When there is packet loss on the network, congestion controls at the TCP layer will throttle the HTTP/2 streams that are multiplexed within fewer TCP connections. Additionally, because of TCP retry logic, packet loss affecting a single TCP connection will simultaneously impact several HTTP/2 streams while retries occur. In other words, head-of-line blocking has effectively moved from layer 7 of the network stack down to layer 4.

What exactly did anyone expect? We discovered the same problems [running TCP/IP over SSH](https://web.archive.org/web/20180602163055/http://sites.inka.de/bigred/devel/tcp-tcp.html) (archived) a long while ago, but then too many people insist on [ignoring history](/2018/05/video-spb-fabric-use-cases/#c8275029364481414673) and learning from their own experience.
