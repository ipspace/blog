---
kb_section: ChangeRouting
minimal_sidebar: true
pre_scroll: true
title: Sample Network Migration
date: 2007-10-01 08:00:00+0200
---
The first migration step in our sample network is the removal of EIGRP from A1. After the EIGRP routing process is eliminated with the **no router eigrp 1** configuration command, the IP routing table contains the same prefixes as before, but they are derived from OSPF now (Listing 10).

{{<cc>}}Listing 10: IP routing table on A1{{</cc>}}
```
a1#show ip route
Codes: C - connected, S - static, R - RIP, M - mobile, B - BGP
       D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2

Gateway of last resort is not set

     172.16.0.0 255.255.0.0 is variably subnetted, 6 subnets, 2 masks
O       172.16.0.21 255.255.255.255
           [200/51] via 172.16.1.2, 00:00:03, Serial0/0/0.100
O       172.16.0.22 255.255.255.255
           [200/52] via 172.16.1.2, 00:00:03, Serial0/0/0.100
           [200/52] via 10.0.0.6, 00:00:03, FastEthernet0/0
O       172.16.0.12 255.255.255.255
           [200/2] via 10.0.0.6, 00:00:03, FastEthernet0/0
C       172.16.0.11 255.255.255.255 is connected, Loopback0
O       172.16.1.4 255.255.255.252
           [200/51] via 10.0.0.6, 00:00:04, FastEthernet0/0
C       172.16.1.0 255.255.255.252 is connected, Serial0/0/0.100
     10.0.0.0 255.255.255.0 is subnetted, 5 subnets
O IA    10.1.3.0 [200/2] via 10.0.0.6, 00:00:05, FastEthernet0/0
C       10.1.2.0 is connected, FastEthernet0/1
C       10.0.0.0 is connected, FastEthernet0/0
O IA    10.5.2.0 [200/52] via 172.16.1.2, 00:00:05, Serial0/0/0.100
                 [200/52] via 10.0.0.6, 00:00:05, FastEthernet0/0
O IA    10.5.1.0 [200/51] via 172.16.1.2, 00:00:05, Serial0/0/0.100
O    192.168.0.0 255.255.255.0
           [200/51] via 172.16.1.2, 00:00:05, Serial0/0/0.100
```

To check the successful migration of A1, you should inspect the routing tables on all other routers (an automated script should perform that job in a production network). The IP routing table on B2 shows that the majority of the routes are coming from EIGRP, but the stub interfaces of A1 are now learned via OSPF (Listing 11).

{{<cc>}}Listing 11: IP routing table on B2{{</cc>}}
```
b2#show ip route
Codes: C - connected, S - static, R - RIP, M - mobile, B - BGP
       D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2

Gateway of last resort is not set

   172.16.0.0 255.255.0.0 is variably subnetted, 6 subnets, 2 masks
D     172.16.0.21 255.255.255.255
         [90/156160] via 192.168.0.5, 00:04:31, FastEthernet0/0
C     172.16.0.22 255.255.255.255 is connected, Loopback0
D     172.16.0.12 255.255.255.255
         [90/1920000] via 172.16.1.5, 00:44:15, Serial0/0/0.101
O     172.16.0.11 255.255.255.255
         [200/52] via 192.168.0.5, 00:00:44, FastEthernet0/0
         [200/52] via 172.16.1.5, 00:00:44, Serial0/0/0.101
C     172.16.1.4 255.255.255.252 is connected, Serial0/0/0.101
D     172.16.1.0 255.255.255.252
         [90/1794560] via 192.168.0.5, 00:15:23, FastEthernet0/0
   10.0.0.0 255.255.255.0 is subnetted, 5 subnets
D     10.1.3.0 [90/1794560] via 172.16.1.5, 00:42:59, Serial0/0/0.101
O IA  10.1.2.0 [200/52] via 192.168.0.5, 00:00:46, FastEthernet0/0
               [200/52] via 172.16.1.5, 00:00:46, Serial0/0/0.101
D     10.0.0.0 [90/1794560] via 172.16.1.5, 00:15:19, Serial0/0/0.101
C     10.5.2.0 is connected, FastEthernet0/1
D     10.5.1.0 [90/30720] via 192.168.0.5, 00:04:33, FastEthernet0/0
C  192.168.0.0 255.255.255.0 is connected, FastEthernet0/0
```

The connectivity tests that are part of your testing suite should test host-to-host connectivity if you're changing the routing protocol of a mission-critical network. In our sample network, a router-to-router ping will do (Listing 12).

{{<note>}}

If you decide to do router-to-router pings, perform them between LAN interfaces with the [extended **ping** syntax](/2007/03/one-line-extended-ping/).

{{</note>}}

{{<cc>}}Listing 12: Testing connectivity from B2 to A1{{</cc>}}
```
b2#ping a1

Type escape sequence to abort.
Sending 5, 100-byte ICMP Echos to 172.16.0.11, timeout is 2 seconds:
!!!!!
Success rate is 100 percent (5/5), round-trip min/avg/max = 60/67/88 ms
```
