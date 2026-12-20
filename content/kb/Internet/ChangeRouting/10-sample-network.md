---
kb_section: ChangeRouting
minimal_sidebar: true
pre_scroll: true
title: Sample Network
date: 2007-10-01 08:00:00+0200
---
The sample network that will be migrated from EIGRP to OSPF has four routers, as shown in Figure 1. Each router has two LAN interfaces and a WAN interface plus a loopback interface (its IP address is shown in the yellow box overlaying the router).

{{<figure src="/kb/Internet/ChangeRouting/SampleNetwork.jpg" caption="Figure 1: Topology and IP addressing of the sample network">}}

EIGRP is run on all interfaces. The stub LAN interface is configured as passive to prevent inadvertent EIGRP adjacencies with unauthorized equipment. The EIGRP configuration is common to all routers (Listing 1).

{{<cc>}}Listing 1: EIGRP configuration on all routers{{</cc>}}
```
router eigrp 1
 passive-interface FastEthernet0/1
 network 0.0.0.0
 no auto-summary
```

The IP routing table computed by EIGRP on router B2 is shown in Listing 2; the EIGRP neighbors of B2 are displayed in Listing 3.

{{<cc>}}Listing 2: EIGRP-derived IP routing table on B2{{</cc>}}
```
b2#show ip route
Codes: C - connected, S - static, R - RIP, M - mobile, B - BGP
       D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2

Gateway of last resort is not set

  172.16.0.0 255.255.0.0 is variably subnetted, 6 subnets, 2 masks
D    172.16.0.21 255.255.255.255
        [90/156160] via 192.168.0.5, 00:00:06, FastEthernet0/0
C    172.16.0.22 255.255.255.255 is connected, Loopback0
D    172.16.0.12 255.255.255.255
        [90/1920000] via 172.16.1.5, 00:01:31, Serial0/0/0.101
D    172.16.0.11 255.255.255.255
        [90/1922560] via 192.168.0.5, 00:00:06, FastEthernet0/0
        [90/1922560] via 172.16.1.5, 00:00:06, Serial0/0/0.101
C    172.16.1.4 255.255.255.252 is connected, Serial0/0/0.101
D    172.16.1.0 255.255.255.252
        [90/1794560] via 192.168.0.5, 00:00:08, FastEthernet0/0
  10.0.0.0 255.255.255.0 is subnetted, 5 subnets
D    10.1.3.0 [90/1794560] via 172.16.1.5, 00:00:16, Serial0/0/0.101
D    10.1.2.0 [90/1797120] via 192.168.0.5, 00:00:09, FastEthernet0/0
              [90/1797120] via 172.16.1.5, 00:00:09, Serial0/0/0.101
D    10.0.0.0 [90/1794560] via 172.16.1.5, 00:00:09, Serial0/0/0.101
C    10.5.2.0 is connected, FastEthernet0/1
D    10.5.1.0 [90/30720] via 192.168.0.5, 00:00:16, FastEthernet0/0
C    192.168.0.0 255.255.255.0 is connected, FastEthernet0/0
```

{{<cc>}}Listing 3: EIGRP neighbors on B2{{</cc>}}
```
b2#show ip eigrp neighbors
IP-EIGRP neighbors for process 1
H   Address         Interface       Hold Uptime   SRTT   RTO  Q  Seq
                                    (sec)         (ms)       Cnt Num
1   172.16.1.5      Se0/0/0.101       14 00:05:46   53   318  0  38
0   192.168.0.5     Fa0/0             14 00:05:46    2   200  0  33
```
