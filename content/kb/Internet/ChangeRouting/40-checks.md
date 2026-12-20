---
kb_section: ChangeRouting
minimal_sidebar: true
pre_scroll: true
title: Check Before You Jump
date: 2007-10-01 08:00:00+0200
---
When you have deployed OSPF throughout your network, check that the OSPF view of the network matches the existing EIGRP view. Perform the following checks on all routers:

1. Check that the OSPF neighbors match the EIGRP neighbors.
2. Check that there are still no OSPF routes in the IP routing table.
3. Inspect the OSPF database on all routers and verify that it contains all the prefixes that are present in the IP routing table.

These checks are almost impossible to do manually; if you want to do them thoroughly, you have to prepare an automatic testing tool before the migration (or you might just trust your skills and jump into the next phase hoping for the best).

If you check the OSPF and EIGRP neighbors on the router A1 in our sample network, you see that the interface IP addresses (column *Address*) of the **show ip ospf neighbor** printout match the neighbor addresses of the **show ip eigrp neighbor** printout. Obviously, we've configured OSPF correctly on all the transit interfaces, as the neighbors are identical (Listing 6).

{{<cc>}}Listing 6: OSPF and EIGRP neighbors on A1{{</cc>}}
```
a1#show ip ospf neighbor

Neighbor ID Pri State     Dead Time   Address         Interface
172.16.0.12   1 FULL/DR   00:00:31    10.0.0.6        FastEthernet0/0
172.16.0.21   0 FULL/ -   00:00:35    172.16.1.2      Serial0/0/0.100
a1#show ip eigrp neighbor
IP-EIGRP neighbors for process 1
H   Address     Interface       Hold Uptime   SRTT   RTO  Q  Seq
                                (sec)         (ms)       Cnt Num
1   172.16.1.2  Se0/0/0.100       11 00:19:59   54   324  0  34
0   10.0.0.6    Fa0/0             13 00:20:48    2   200  0  39
```

The next check should verify the lack of OSPF routes in the IP routing table. The show ip route ospf command should display no routes (Listing 7).

{{<cc>}}Listing 7: OSPF routes in the IP routing table on A1{{</cc>}}
```
a1#show ip route ospf

a1#
```

The traditional check of the OSPF database is beyond the abilities of any network operator of average patience; you'd have to dump all the LSAs in the OSPF database (using the detailed dump format to get all connected IP prefixes from the router LSAs), collect the IP prefixes from them and check them against the IP routing table.

Cisco IOS release 12.4(15)T made the process significantly simpler with the OSPF Local RIB feature -- whenever the Shortest Path First (SPF) algorithm is run, the results are stored in an OSPF-specific IP routing table (Routing Information Base; RIB) and only then merged with the main IP routing table. The full OSPF local RIB is configured with the **local-rib-criteria** router configuration command and inspected with the **show ip ospf *id* rib** command. 

Executing this command on A1 shows all the OSPF routes and their next hops (Listing 8); this information is now easily compared with the main IP routing table shown in Listing 9 (although you'd still need a script to do the comparison in a larger network).

{{<cc>}}Listing 8: OSPF local RIB on A1{{</cc>}}
```
a1#show ip ospf 1 rib

OSPF local RIB for Process 1
Codes: * - Best, > - Installed in global RIB

*   10.0.0.0/24, Intra, cost 1, area 0, Connected
      via 10.0.0.5, FastEthernet0/0
*   10.1.2.0/24, Intra, cost 1, area 11, Connected
      via 10.1.2.1, FastEthernet0/1
*   10.1.3.0/24, Inter, cost 2, area 0
      via 10.0.0.6, FastEthernet0/0
*   10.5.1.0/24, Inter, cost 51, area 0
      via 172.16.1.2, Serial0/0/0.100
*   10.5.2.0/24, Inter, cost 52, area 0
      via 10.0.0.6, FastEthernet0/0
      via 172.16.1.2, Serial0/0/0.100
*   172.16.0.11/32, Intra, cost 1, area 0, Connected
      via 172.16.0.11, Loopback0
*   172.16.0.12/32, Intra, cost 2, area 0
      via 10.0.0.6, FastEthernet0/0
*   172.16.0.21/32, Intra, cost 51, area 0
      via 172.16.1.2, Serial0/0/0.100
*   172.16.0.22/32, Intra, cost 52, area 0
      via 10.0.0.6, FastEthernet0/0
      via 172.16.1.2, Serial0/0/0.100
*   172.16.1.0/30, Intra, cost 50, area 0, Connected
      via 172.16.1.1, Serial0/0/0.100
*   172.16.1.4/30, Intra, cost 51, area 0
      via 10.0.0.6, FastEthernet0/0
*   192.168.0.0/24, Intra, cost 51, area 0
      via 172.16.1.2, Serial0/0/0.100
```

{{<cc>}}Listing 9: Main routing table on A1{{</cc>}}
```
a1#show ip route
Codes: C - connected, S - static, R - RIP, M - mobile, B - BGP
       D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2

Gateway of last resort is not set

  172.16.0.0 255.255.0.0 is variably subnetted, 6 subnets, 2 masks
D    172.16.0.21 255.255.255.255
        [90/1920000] via 172.16.1.2, 00:11:28, Serial0/0/0.100
D    172.16.0.22 255.255.255.255
        [90/1922560] via 172.16.1.2, 00:00:43, Serial0/0/0.100
        [90/1922560] via 10.0.0.6, 00:00:43, FastEthernet0/0
D    172.16.0.12 255.255.255.255
        [90/156160] via 10.0.0.6, 00:11:53, FastEthernet0/0
C    172.16.0.11 255.255.255.255 is connected, Loopback0
D    172.16.1.4 255.255.255.252
        [90/1794560] via 10.0.0.6, 00:00:54, FastEthernet0/0
C    172.16.1.0 255.255.255.252 is connected, Serial0/0/0.100
  10.0.0.0 255.255.255.0 is subnetted, 5 subnets
D    10.1.3.0 [90/30720] via 10.0.0.6, 00:11:55, FastEthernet0/0
C    10.1.2.0 is connected, FastEthernet0/1
C    10.0.0.0 is connected, FastEthernet0/0
D    10.5.2.0 [90/1797120] via 172.16.1.2, 00:00:45, Serial0/0/0.100
              [90/1797120] via 10.0.0.6, 00:00:45, FastEthernet0/0
D    10.5.1.0 [90/1794560] via 172.16.1.2, 00:11:30, Serial0/0/0.100
D 192.168.0.0 255.255.255.0
        [90/1794560] via 172.16.1.2, 00:00:45, Serial0/0/0.100
```
