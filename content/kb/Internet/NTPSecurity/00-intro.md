---
kb_section: NTPSecurity
kb_parent: Internet
minimal_sidebar: true
title: Secure Time Management
toc_title: Introduction
tags: [ NTP, security ]
date: 2008-09-01 08:00:00+0200
alt_section: posts
index: true
url: /kb/Internet/NTPSecurity/
---
In the article [*It's good to be on time*](/kb/Internet/NTP/), I describe how you can use Network Time Protocol (NTP) or its simple variant (SNTP) to synchronize the real-time clock of your network devices (routers and switches) with external time references. As soon as you start using NTP functionality on your routers in a production environment (for example, to expire IPSec certificates), or use network devices as NTP servers to synchronize workstations and servers, NTP becomes a critical part of the networking infrastructure and has to be protected against intruders or impostors (man-in-the-middle attack).

For example, if the intruder manages to move the NTP time by a few years in a virtual private network (VPN) using public key infrastructure (PKI), all certificates will expire, and IPSec sessions will be dropped, resulting in a very effective denial-of-service (DoS) attack.
<!--more-->
{{<note migrated>}}
This article was written in 2008 and republished on ipSpace.net in December 2026.
{{</note>}}

In this article, I'll show you how to execute a successful NTP attack on an unprotected network and the safeguards you can put in place to prevent similar attacks. Throughout the article, I'll refer to the sample network in Figure 1.

{{<figure src="/kb/Internet/NTPSecurity/SampleNetwork.png" caption="Figure 1: Diagram of the sample network">}}

The NTP configurations on all routers are extremely simple and contain only NTP server and peer definitions. The sample configuration of the C1 router is displayed in Listing 1. You can get further details on the NTP configuration commands in the [*It's good to be on time*](/kb/Internet/NTP/) article.

{{<cc>}}Listing 1: NTP configuration on C1{{</cc>}}
```
ntp master
ntp peer 10.2.1.2
ntp server 10.2.1.100
```

## Anatomy of an NTP Attack

The sample network has an NTP server that is synchronized with an Internet-based NTP server; its stratum is thus fairly high, as you can see from the **show ntp associations** printout taken from one of the core routers (see Listing 2).

{{<cc>}}Listing 2: NTP status on C1{{</cc>}}
```
C1#show ntp associations

      address  ref clock    st when  poll reach delay  offset    disp
 ~10.2.1.2     10.2.1.100    7   47   512  357    4.1   15.71     5.4
*~10.2.1.100   127.127.7.1   6   52    64  337    3.9  520.08     3.1
+~127.127.7.1  127.127.7.1   7   48    64  377    0.0    0.00     0.0
 * master (synced), # master (unsynced), + selected, - candidate, ~ configured
```

With the willingness of Cisco IOS to accept anyone as an NTP peer, an intruder can exploit the stratum of the primary NTP server in the network, pose as a stratum 1 (primary) server, and inject random time into the network.

Inserting bogus NTP time in the network is as easy as connecting an IP host anywhere in the network, configuring a primary NTP server on it and configuring one of the top-level routers (C1, in this example) as its NTP peer. In our scenario, the intruder will use a Cisco router to simplify the configuration; the relevant configuration commands of the intruder router are shown in Listing 3.

{{<cc>}}Listing 3: Intruder's NTP configuration{{</cc>}}
```
ntp master 1
ntp peer 10.2.1.1
```

As soon as the intruder starts sending NTP packets to C1, C1 reports a new NTP peer. The details of the NTP association show the peer to be *dynamic* and *insane* (as its time is years off the current time), as shown in the **show ntp associations detail** printout in Listing 4.

{{<cc>}}Listing 4: Details of NTP association between C1 and the intruder{{</cc>}}
```
10.2.1.42 dynamic, insane, invalid, stratum 1
ref ID .LOCL., time F59C845C.3541BD8F (00:03:40.208 UTC Wed Jul 31 2030)
our mode passive, peer mode active, our poll intvl 64, peer poll intvl 64
root delay 0.00 msec, root disp 1875.03, reach 16, sync dist 9758.469
delay 10.85 msec, offset 695979164670.6102 msec, dispersion 7878.02
precision 2**24, version 3
org time F59C848A.3541A5E6 (00:04:26.208 UTC Wed Jul 31 2030)
rcv time CC20B7ED.8F84CD88 (16:31:41.560 UTC Thu Jul 10 2008)
xmt time CC20B7F5.7CC65398 (16:31:49.487 UTC Thu Jul 10 2008)
filtdelay =    51.09   10.85    0.00    0.00    0.00    0.00    0.00
filtoffset = 6959791 6959791    0.00    0.00    0.00    0.00    0.00
filterror =     0.87    1.85 16000.0 16000.0 16000.0 16000.0 16000.0
```

However, after a while, once C1 collects enough statistical data to start trusting the new peer, it selects the intruder as the master server, changes its own stratum to 2 (since it has direct contact with a stratum 1 server) and eventually changes its time (see Listing 5).

{{<cc>}}Listing 5: C1 selects intruder as its preferred NTP server{{</cc>}}
```
C1#show ntp associations detail | begin 10.2.1.42
10.2.1.42 dynamic, our_master, sane, valid, stratum 1
ref ID .LOCL., time F59C89DC.353B3CDF (00:27:08.207 UTC Wed Jul 31 2030)
our mode passive, peer mode active, our poll intvl 64, peer poll intvl 64
root delay 0.00 msec, root disp 0.03, reach 376, sync dist 23.911
delay -25.39 msec, offset 695979164653.2522 msec, dispersion 10.86
precision 2**24, version 3
org time F59C89F1.353B1BA4 (00:27:29.207 UTC Wed Jul 31 2030)
rcv time CC20BD54.8FDE044E (16:54:44.561 UTC Thu Jul 10 2008)
xmt time CC20BD75.8382F5EF (16:55:17.513 UTC Thu Jul 10 2008)
filtdelay =    36.36   27.92   20.14   19.97   -0.03    4.00  -25.39
filtoffset = 6959791 6959791 6959791 6959791 6959791 6959791 6959791
filterror =     0.49    1.46    2.44    3.42    4.39    5.37    6.35
C1#
%SYS-6-CLOCKUPDATE: System clock has been updated from 16:56:52 UTC 
Thu Jul 10 2008 to 00:29:37 UTC Wed Jul 31 2030, configured from NTP 
by 10.2.1.42.
```

The change is then slowly propagated throughout the network, resulting in a situation in which an intruder was able to shift the network's perception of current date/time by 22 years, using very simple tools.

{{<note>}}

NTP reacts very slowly to configuration changes or changes in peer status (time shift, stratum change), making the NTP network troubleshooting a particularly long and boring exercise. Thus, it's best that you properly design and implement NTP.

{{</note>}}
