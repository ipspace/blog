---
kb_section: ChangeRouting
minimal_sidebar: true
pre_scroll: true
title: OSPF Deployment in the Sample Network
date: 2007-10-01 08:00:00+0200
---
When the sample network is migrated from EIGRP to OSPF, we replace the flat EIGRP hierarchy with OSPF areas. All four routers become area border routers, and all the transit links are in area 0. The stub LAN interfaces are in individual areas to support future network expansions beyond the original four routers. The OSPF design is shown in Figure 2.

{{<figure src="/kb/Internet/ChangeRouting/OSPFDesign.jpg" caption="Figure 2: OSPF design">}}

The OSPF configuration is slightly more complex than the original EIGRP configuration due to the introduction of OSPF areas and the decision to use **ip ospf area** interface configuration commands instead of the **network area** router configuration commands. The OSPF-related configuration on router B2 is shown in Listing 4.

{{<cc>}}Listing 4: OSPF configuration on B2{{</cc>}}
```
interface Loopback0
 ip address 172.16.0.22 255.255.255.255
 ip ospf 1 area 0
!
interface FastEthernet0/0
 ip address 192.168.0.6 255.255.255.0
 ip ospf 1 area 0
!
interface FastEthernet0/1
 ip address 10.5.2.1 255.255.255.0
 ip ospf 1 area 22
!
interface Serial0/0/0.101 point-to-point
 ip address 172.16.1.6 255.255.255.252
 ip ospf 1 area 0
!
router ospf 1
 log-adjacency-changes
 passive-interface FastEthernet0/1
 distance ospf intra-area 200 inter-area 200 external 210
```

After OSPF has been configured on B2, B1, and A2, the **show ip ospf neighbor** command executed on B2 shows the expected neighbors, while the **show ip route ospf** command displays no routes at all (as expected due to the very high distance of OSPF routes).

{{<cc>}}Listing 5: OSPF neighbors and routes on B2{{</cc>}}
```
b2#show ip ospf neighbor

Neighbor ID Pri  State   Dead Time   Address         Interface
172.16.0.12   0  FULL/-  00:00:36    172.16.1.5      Serial0/0/0.101
172.16.0.21   1  FULL/DR 00:00:38    192.168.0.5     FastEthernet0/0
b2#show ip route ospf
b2#
```
