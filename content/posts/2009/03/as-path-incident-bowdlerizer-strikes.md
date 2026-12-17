---
bgp-security_tag: incidents
date: 2009-03-01 08:32:00.002000+01:00
series: bgp-security
tags: [ BGP ]
title: 'AS-Path Incident: The Bowdlerizer Strikes'
url: /2009/03/as-path-incident-bowdlerizer-strikes/
---
A [post by CiscoSubnet](https://web.archive.org/web/20090302145654/http://www.networkworld.com/community/node/39021) (archived) has pointed me to the [official IntelliShield alert describing the AS-path incident](https://web.archive.org/web/20090308061416/http://tools.cisco.com/security/center/viewAlert.x?alertId=17670) (archived). While the alert is very well written (I wouldn't expect less) and the associated [Protecting Border Gateway Protocol for the Enterprise](https://www.cisco.com/web/about/security/intelligence/protecting_bgp.html) is excellent, I was highly amused by the following text:

> **Cisco Security Intelligence Operations has identified a method through** which administrators can modify device configurations to mitigate the effects of the AS path processing issue. Administrators can limit the amount of AS path segments that are associated with any route by using the **bgp maxas-limit** feature ...
<!--more-->
The **bgp maxas-limit** command was suggested by some members of the NANOG mailing list as early as few hours after the incident (which happened on February 16{{<sup>}}th{{</sup>}}; the IntelliShield alert has been released on February 20{{<sup>}}th{{</sup>}}) and [I've released a detailed article on February 17{{<sup>}}th{{</sup>}}](/2009/02/protect-your-network-with-bgp-maxas/). I know Cisco's engineers did a great job in this particular case; why did someone have to run their results through the **`/usr/local/marketese | /usr/bin/bowdlerize`**?
