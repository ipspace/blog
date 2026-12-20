---
kb_section: NTPSecurity
minimal_sidebar: true
pre_scroll: true
title: Access List Protection
date: 2008-09-01 08:00:00+0200
---
As with other network services (for example, Telnet, SSH or HTTP access to the router), you can protect the NTP service with an access control list (ACL). Since NTP is an ancient IOS functionality, you cannot use named access lists. It's best if you stay with standard (non-extended) access lists, as you're only matching the IP address of the sender.

The ACL protection of the NTP service is configured with the **ntp access-group peer \| serve \| serve-only \| query-only *acl*** global configuration command. Each time an incoming NTP packet is received, it's processed by following these steps:

1. If the source IP address matches the access list specified in the **ntp access-group peer** configuration command, the router will respond to the packet and will accept the time from the NTP peer if the peer's stratum is lower than the router's own stratum.

{{<note warn>}}

If you want a router to become an authoritative NTP server, the **ntp access-group peer** access list should permit the IP address 127.127.7.1 (the internal NTP server created with the **ntp master** configuration command); otherwise, the router will never synchronize to its internal clock.

{{</note>}}

2. If the source IP address matches the access list specified in the **ntp access-group serve** configuration command, the router will respond to the packet, but will never synchronize to the peer.

3. Peers matched by the **ntp access-group serve-only** access list can send only time synchronization packets, not the NTP control packets.

4. Similarly, time synchronization packets received from peers matched with the **ntp access-group query-only** access list will be dropped. Only NTP control packets are accepted from peers matched by the **query-only** access list.

If you don't configure **ntp access-group** functionality, all NTP packets are accepted and the router will synchronize with any NTP host claiming to be its peer (the default functionality exploited in the NTP attack described in the previous section). As soon as you configure the first **ntp access-group**, all packets not matched by any of the NTP access groups are dropped. For example, if you configure only the **ntp access-group peer *acl*** (to protect the router), no other NTP client can synchronize with this router; you also have to configure the **ntp access-group serve\|serve-only *acl***.

{{<note warn>}}

The **ntp access-group** configuration command using a nonexistent access list number matches all packets, potentially resulting in an NTP vulnerability.

{{</note>}}

## ACL Protection in the Sample Network

The core routers running NTP in the sample network will be protected with two NTP access lists (see Listing 6):

* **access-list 90** used with the **ntp access-group peer** command will match all NTP peers and servers (the other core router and the central NTP server).
* **access-list 91** used with the **ntp access-group serve** command will match loopback interfaces of all routers in the network (the 10.0.1.0/24 address range).

{{<cc>}}Listing 6: NTP configuration with access lists on C1{{</cc>}}
```
access-list 90 remark NTP peers & servers
access-list 90 permit 10.2.1.2
access-list 90 permit 10.2.1.100
!
access-list 91 remark NTP clients
access-list 91 permit 10.0.1.0 0.0.0.255
!
ntp logging
ntp access-group peer 90
ntp access-group serve 91
ntp master
ntp peer 10.2.1.2
ntp server 10.2.1.100
```

Similarly, the remote site routers will use two access lists: the ACL used with the **ntp access-group peer** command will list the nearest central router and the LAN NTP peer; the ACL used with the **ntp access-group serve** command will allow all LAN hosts to access the NTP services on the router (see Listing 7).

{{<cc>}}Listing 7: NTP configuration on a remote site router{{</cc>}}
```
interface FastEthernet 0/0
 ip address 10.2.2.1 255.255.255.0
!
access-list 90 remark NTP peers & servers
access-list 90 permit 10.0.1.1
access-list 90 permit 10.2.2.2
!
access-list 91 remark NTP clients
access-list 91 permit 10.2.2.0 0.0.0.255
!
ntp logging
ntp access-group peer 90
ntp access-group serve 91
ntp server 10.0.1.1 source Loopback0
ntp peer 10.2.2.2
```

{{<note>}}

The central routers respond to the NTP packets only if they originated from the loopback interfaces of the remote routers. To specify the NTP source IP address, use the **ntp server *address* source *interface*** global configuration command.

{{</note>}}
