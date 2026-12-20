---
kb_section: NTPSecurity
minimal_sidebar: true
pre_scroll: true
title: Verifying NTP Authentication
date: 2008-09-01 08:00:00+0200
---
Verification of proper operation of NTP authentication in Cisco IOS is complex, as there's no mechanism that would report an error if there's a mismatch in the authentication key or the shared password. You can use the **debug ntp authentication** or **debug ntp validity** command to display some error messages. The **show ntp association detail** printout also indicates whether an NTP peer is successfully authenticated.

You should start the investigation with the **show ntp association detail** printout. This command reports a detailed status of each NTP peer. If you use NTP authentication, the peer status should be *authenticated*. For example, if you have a key mismatch between C1 and C2, the printout will indicate that the peer is not authenticated (see Listing 13).

{{<cc>}}Listing 13: C1 is not authenticated on C2{{</cc>}}
```
C2#show ntp associations detail | include 10.2.1.1_
10.2.1.1 configured, insane, invalid, stratum 16
```

A peer could be unauthenticated for a variety of reasons:

* *Key identifier or password mismatch.* The same key identifier and password should be configured on both ends.
* *Missing per-peer key identifier.* In a peering relationship, the key identifier has to be specified on both ends with the **ntp peer key** configuration command.
* *Missing server key identifier.* In a client/server relationship, the key identifier has to be specified on the client with the **ntp server key** configuration command.

If you cannot solve the authentication problems, use the **debug ntp packet peer *ip-address*** command together with the **debug ntp authentication** command to see detailed packet printouts. (A sample printout is included in Listing 11 in the preceding section.)

Once a server or a peer has been authenticated, the router still could refuse to accept time information from it (the remote NTP device would be reported as having *stratum 16*), as illustrated in Listing 14.

{{<cc>}}Listing 14: Authenticated peer C2 is considered insane on C1{{</cc>}}
```
C1#show ntp associations detail | include 10.2.1.2_
10.2.1.2 configured, authenticated, insane, invalid, stratum 16
C1#show ntp associations

      address ref clock    st when  poll reach  delay  offset    disp
 ~10.2.1.2    10.2.1.100   16   25    64    4     1.9    3.50  15500.
*~10.2.1.100  127.127.7.1   6   19   512  377    56.2   -5.24     1.2
```

If a router refuses to accept time information from an authenticated peer, the key used by the peer is probably not trusted. This condition is easily verified with the **debug ntp validity** command; packets with untrusted keys generate *Authentication failed* messages, as shown in Listing 15. To fix this error, add the key used by the peer into the list of trusted keys, using the **ntp trusted-key** configuration command.

{{<cc>}}Listing 15: NTP packet received with an untrusted key{{</cc>}}
```
04:13:38: NTP: packet from 10.2.1.1 failed validity tests 10
04:13:38: Authentication failed
```
