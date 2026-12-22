---
date: 2008-08-26 07:07:00+02:00
tags: [ RIP ]
title: RIP Route Database
url: /2008/08/rip-route-database/
rescued: 2026-12-18 08:00:00
---
Did you know that RIP, the venerable routing protocol that is present in Cisco routers for the last 20 years, uses an internal database, not the IP routing table, to process RIP updates? This database contains no fancy information (like EIGRP topology table) that would allow RIP to converge faster, but there are still minor differences between the RIP database and the IP routing table.
<!--more-->
{{<ct3_rescue>}}

The RIP routing protocol uses an internal database to store routes received from RIP neighbors. This database is also used to generate outbound RIP updates. The RIP database is almost identical to the list of RIP routes in the main IP routing table, with the exception of the RIP summary routes which appear only in the RIP database and not in the main IP routing table. The RIP database can be inspected with the **show** **ip** **rip database \[*network mask*\]** command; the contents are almost identical to the **show** **ip** **route rip** command with the following exceptions:

- RIP summary routes are not present in the IP routing table.
- Directly connected subnets included in RIP routing process are inserted in the RIP database to ease generation of outbound updates.

### Processing of Inbound Routing Updates

A router running Cisco IOS follows these rules when processing routes in an inbound RIP update:

- Inbound update filters are processed (global and per-interface distribute list).
- IP prefix matching any summary address configured with the **ip summary-address rip *network mask*** on the incoming interface is ignored.
- If the IP prefix already exists in the RIP database, the metric in the incoming route update is compared with the metric in RIP database. Only the best RIP routes are retained in the RIP database (the RIP database has no backup information like the EIGRP topology table).
- If the RIP route cannot be inserted in the IP routing table (another route with a better administrative distance is already present in the IP routing table), it's not stored in the RIP database.

### Sample RIP Database

A simple three-router RIP network shown in the following diagram was used to generate the printouts in this section:

{{<figure src="/2008/08/ct3-RIP_SimpleSummary.png" caption="Sample RIP network">}}

Relevant parts of the R2 configuration are shown in the following listing:

```
hostname R2
!
interface Loopback0
 ip address 10.0.1.5 255.255.255.255
!
interface Serial1/1
 description Link to R1(ROUTER) S1/1
 ip address 10.0.7.21 255.255.255.252
!
interface Serial1/2
 description Link to R3(ROUTER) S1/1
 ip address 10.0.7.17 255.255.255.252
 ip summary-address rip 10.0.1.0 255.255.255.0
!router rip
 version 2
 network 0.0.0.0
 no auto-summary
```

The IP routing table on R2 contains only two RIP routes: the prefixes for loopback interfaces received from R1 and R3.

```
R2#show ip route rip
     10.0.0.0/8 is variably subnetted, 5 subnets, 2 masks
R       10.0.1.6/32 [120/1] via 10.0.7.18, 00:00:05, Serial1/2
R       10.0.1.4/32 [120/1] via 10.0.7.22, 00:00:05, Serial1/1
```

The RIP database on R2 contains all the local subnets (RIP is running on all interfaces due to **network 0.0.0.0** router configuration command) as well as the interface summary prefix 10.0.1.0/24.

```
R2#show ip rip database
10.0.0.0/8    auto-summary
10.0.1.0/24    int-summary
10.0.1.4/32
    [1] via 10.0.7.22, 00:00:02, Serial1/1
10.0.1.5/32     directly connected, Loopback0
10.0.1.6/32
    [1] via 10.0.7.18, 00:00:02, Serial1/2
10.0.7.16/30    directly connected, Serial1/2
10.0.7.20/30    directly connected, Serial1/1
```
