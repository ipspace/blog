---
kb_section: NTPSecurity
minimal_sidebar: true
pre_scroll: true
title: Summary
date: 2008-09-01 08:00:00+0200
---
Once you start relying on your routers having pretty exact time, NTP becomes part of your mission-critical network infrastructure and has to be protected accordingly. Default NTP settings on Cisco IOS allow intruders to change the router's time (or even the current year) as soon as the router is not synchronized directly with a primary (stratum 1) NTP server.

To protect the NTP server running on the routers, you should use IP access lists with the **ntp access-group** configuration commands to specify which NTP devices can establish a peering or client/server relationship with the router.

To further protect the validity of the time sources and prevent potential man-in-the-middle attacks, you should configure NTP authentication.

## More to Explore

* [Deploying NTP on Cisco routers](/kb/Internet/NTP/)
* [More NTP-related hints](/tag/ntp/)
