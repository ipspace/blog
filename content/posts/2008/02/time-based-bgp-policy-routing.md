---
bgp-config_tag: policy
date: 2008-02-25 07:14:00.002000+01:00
series: bgp-config
tags: [ BGP, EEM ]
title: Time-Based BGP Policy Routing
url: /2008/02/time-based-bgp-policy-routing/
---
Petr Lapukhov describes an interesting scenario in his post [BGP Time-Based Policy Routing](https://web.archive.org/web/20080127070442/http://blog.internetworkexpert.com/2008/01/25/bgp-time-based-policy-routing/) (archived): a multi-homed customer that uses one upstream link (for example, more reliable but slower one) during the work hours, switching to the other upstream link (faster, less reliable) after that.

He uses BGP communities to achieve the switch (a perfect solution if your ISP supports them) and a time-based ACL in a **route-map** to set the community based on time of day. As Cisco changed the way BGP imports local routes in IOS release 12.3T, he then devised an ingenious solution based on [reliable static routing](/2007/02/reliable-static-routing/) to trigger a change in the IP routing table.

The optimum solution is way simpler: you just configure two EEM applets to perform **clear ip route *network*** command at appropriate times.
<!--more-->
Here is a tested configuration that changes the BGP community of a locally sourced route one minute after the **time-range** changes state:

``` code
router bgp 65001
 network 172.18.1.0 mask 255.255.255.0 route-map TimeBasedCommunity
!
ip access-list extended MatchWorkingHours
 permit ip any any time-range WorkDay
!
time-range WorkDay
 periodic weekdays 9:00 to 16:59
!
route-map TimeBasedCommunity permit 10
 match ip address MatchWorkingHours
 set community 10:25 additive
!
route-map TimeBasedCommunity permit 15
!
event manager applet WeekdayStart
 event timer cron name "WeekdayStart" cron-entry "1 9 * * 1-5"
 action 1.0 cli command "enable"
 action 2.0 cli command "clear ip route 172.18.1.0"
!
event manager applet WeekdayEnd
 event timer cron name "WeekdayEnd" cron-entry "1 17 * * 1-5"
 action 1.0 cli command "enable"
 action 2.0 cli command "clear ip route 172.18.1.0"
```

The **cron-entry** parameter in the **event timer cron** command specifies that the applet is run one minute after 9AM or 5PM (the reverse time/date order makes it particularly confusing) on every day of every month (the two asterisks) but only on weekdays (the 1-5 parameter for the day-of-week).

{{<note>}}I've decided to create two EEM applets to be able to perform different actions on the start/stop events. If you don't need that functionality, just merge them into a single applet; the **cron-entry** then becomes *\"1 9,17 \* \* 1-5\"*.{{</note>}}
