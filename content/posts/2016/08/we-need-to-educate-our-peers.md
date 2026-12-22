---
date: 2016-08-16T13:08:00.000+02:00
tags: [ certifications, Internet, training ]
title: We Need to Educate Our Peers
url: /2016/08/we-need-to-educate-our-peers/
---
Failure to use DNS, IP addresses embedded in the code, ignoring the physical realities (like bandwidth and latency)... the list of mistakes that eventually get dumped into a networking engineer's lap is depressing.

It's easy to reach the conclusion that the people making those mistakes must be stupid or lazy... but in reality most of them never realized they were causing someone else problems because nobody told them so.
<!--more-->
BTW, it's not just networking. Persistent ignorance of SQL injection is a constant annoyance of the security experts. I love reading Robert Graham's blog, and in one article he came pretty close to my rants "*hackers aren't necessarily smart; the problem is that the victims are stupid,*" or elaborating later in the [same article](https://blog.erratasec.com/2011/07/chronic-threats-sql-injection.html):

> The thing about this vulnerability \[SQL injection\] is that any teenager can exploit it. You would think that a guy with 10 years' experience creating websites would know more about this problem than a teenage hacker, but the reverse is true. Most people who create websites don't really understand how they truly work, nor do they care. They care about the end result, about what the user sees, about pretty pictures. They rarely care about the boring technical details. 

Well, I was as stupid as an average web developer (even after \~2 decades of programming) until I attended a short course on website security. The problem with things like SQL injection is that they're non-obvious until you're shown how they work, at which point you get the "how could I have been so stupid" moment (see also [Egg of Columbus](https://en.wikipedia.org/wiki/Egg_of_Columbus)). However, nobody tells the application developers anything about security or networking challenges.

This is how Robert Graham explains why SQL injection errors persist:

> The core concept is rather easy: don't mix code with data \[...\]. Yet the problem persists because programmers fail to grasp the core concept. The reason is largely that professors fail to understand the core concept. SQL injection has been the most popular hacker attack for more than a decade, but most professors are even older than that. Thus, they continue to teach website design ignoring this problem. The textbooks they use don't even mention it.

However, it's not enough to explain the problem: you have to help the people causing the problem understand how they can avoid it. The course on web site security I attended explained how to avoid SQL injection by using parameters in SQL queries, and I have used them ever since.

In the case of networking, it's pretty easy to explain to people that care why they should use hostnames instead of IP addresses, and there are plenty of good books explaining tricks you can use to get high-performance web sites (I used some of them when creating the free [TCP/IP, HTTP and SPDY](https://www.ipspace.net/TCP,_HTTP_and_SPDY) course):

- [High Performance Web Sites: Essential Knowledge for Front-End Engineers](https://www.amazon.com/gp/product/0596529309)
- [High Performance Browser Networking: What every web developer should know about networking and web performance](https://www.amazon.com/gp/product/1449344763)
- [Even Faster Web Sites: Performance Best Practices for Web Developers](https://www.amazon.com/gp/product/0596522304)
