---
title: "FRRouting Waits a Second Before Processing OSPFv2 External Routes"
date: 2026-12-21 08:15:00+0100
tags: [ OSPF ]
ospf_tag: details
---
Here's another "too crazy to be true" story, this time involving OSPFv2-to-RIPv2 redistribution.

It all started innocently enough. While [modifying](https://github.com/ipspace/netlab/pull/4298) the "import routes into RIP" integration test to [check for external OSPF routes in RIP](/2026/12/ospf-redistribute-external/), I thought I could skip the **wait** period for the external routes. GitHub Copilot [disagreed](https://github.com/ipspace/netlab/pull/4298#pullrequestreview-6202767288), and it turned out to be right[^SWR]. There's a corner case where the external OSPFv2 route is redistributed later than an internal OSPFv2 route *calculated in the same SPF run*.
<!--more-->
### Background

Here's the gist of the integration test:

* The device generating OSPFv2 routes advertises its loopback (internal OSPFv2 route) and redistributes an IPv4 subnet (static route or connected subnet) as an external OSPFv2 route.
* The tested device is redistributing OSPFv2 routes into RIPv2
* We want to check for the presence of an internal OSPFv2 route (router loopback) and an external OSPFv2 route (redistributed subnet) in RIPv2.

Here's a simplified topology I used to create the printouts; the actual integration test also includes a BGP neighbor to test BGP-to-RIP redistribution.

{{<figure src="/2026/12/ospfv2-ripv2-topo.png" caption="Minimal OSPF-to-RIP redistribution testbed">}}

I thought that the validation process should thus proceed as follows:

* Wait for the OSPFv2 adjacency.
* The remote router already has its type-5 LSA ready, and will have to adjust its type-1 LSA after the adjacency is built anyway.
* The remote router will thus flood both LSAs, triggering an SPF run on the device under test (DUT).
* The OSPFv2 topology data on DUT is guaranteed to have the type-5 LSA from the remote router, so the external route is guaranteed to be in the IP routing table and will be advertised in the same RIPv2 update as the redistributed internal route.
* We should thus wait while checking for the presence of the redistributed internal OSPFv2 route (SPF needs to run, and a RIPv2 update has to be sent), but do not have to wait again while checking for the presence of the redistributed external OSPFv2 route; it SHOULD be sent in the same RIPv2 update.

The last part of the last bullet is where Copilot disagreed with me. As it turns out, I was almost right. Everything worked as expected for OSPF-to-BGP and OSPF-to-ISIS redistribution, but not for OSPF-to-RIP redistribution *on FRRouting* (all other tested devices worked as expected). I had to add the extra delay to make FRRouting pass the test.

[^SWR]: For all the wrong reasons, but even a stopped watch is right twice a day

### Details

Here's the relevant FRRouting configuration of the tested device. It's as easy as it gets:

```
interface eth1
 description dut -> xrip
 ip address 10.1.0.1/30
exit
!
interface eth2
 description dut -> xospf
 ip address 10.1.0.5/30
 ip ospf area 0.0.0.0
 ip ospf network point-to-point
exit
!
interface lo
 ip address 10.0.0.1/32
 ip ospf area 0.0.0.0
exit
!
router rip
 network lo
 network eth1
 redistribute ospf
 version 2
exit
!
router ospf
 ospf router-id 10.0.0.1
 timers throttle spf 10 50 500
 timers throttle lsa all 100
 timers lsa min-arrival 100
exit
```

Now for the fun part: let's debug Zebra (routing table) events and clear the OSPF adjacency:

```
dut# debug zebra rib
Zebra RIB debugging is on
dut# clear ip ospf nei
...
2026-12-13 11:41:07.832 [NTFY] ospfd: [Y05P2-YJVXY] AdjChg: Nbr 10.0.0.3, NbrIP 10.1.0.6 (default) on eth2:10.1.0.5: Loading -> Full (LoadingDone)
2026-12-13 11:41:12.853 [DEBG] zebra: [SJ6HS-F486Q] process_subq_early_route_add: (default:?):10.0.0.3/32: Inserting route rn 0x7e83ff685d30, re 0x7e83ff66ad40 (ospf/IPv4/unicast) existing 0x0, same_count 0
2026-12-13 11:41:12.853 [DEBG] zebra: [ZFRN1-EZNJZ] default(0:254):10.0.0.3/32: Adding route rn 0x7e83ff685d30, re 0x7e83ff66ad40 (ospf)
2026-12-13 11:41:12.854 [DEBG] zebra: [N0FHW-P3C0S] default(0:254):10.0.0.3/32 update_from_ctx()
2026-12-13 11:41:12.854 [DEBG] zebra: [HKQXC-4STSK] default(0:254):10.0.0.3/32 update_from_ctx(): rib nhg matched, changed 'false'
2026-12-13 11:41:12.854 [DEBG] zebra: [Z1MP1-RFGJA] (0:254):10.0.0.3/32(0): Redist update re 0x7e83ff66ad40 (ospf), old 0x0 (None)
2026-12-13 11:41:12.854 [DEBG] zebra: [HW8ZM-FRFCQ] redistribute_update: client rip 10.0.0.3/32(0:254), type=7, distance=110, metric=10
2026-12-13 11:41:13.854 [DEBG] zebra: [SJ6HS-F486Q] process_subq_early_route_add: (default:?):172.16.0.0/24: Inserting route rn 0x7e83ff685150, re 0x7e83ff66adb0 (ospf/IPv4/unicast) existing 0x0, same_count 0
2026-12-13 11:41:13.854 [DEBG] zebra: [ZFRN1-EZNJZ] default(0:254):172.16.0.0/24: Adding route rn 0x7e83ff685150, re 0x7e83ff66adb0 (ospf)
2026-12-13 11:41:13.855 [DEBG] zebra: [N0FHW-P3C0S] default(0:254):172.16.0.0/24 update_from_ctx()
2026-12-13 11:41:13.855 [DEBG] zebra: [HKQXC-4STSK] default(0:254):172.16.0.0/24 update_from_ctx(): rib nhg matched, changed 'false'
2026-12-13 11:41:13.855 [DEBG] zebra: [Z1MP1-RFGJA] (0:254):172.16.0.0/24(0): Redist update re 0x7e83ff66adb0 (ospf), old 0x0 (None)
2026-12-13 11:41:13.855 [DEBG] zebra: [HW8ZM-FRFCQ] redistribute_update: client rip 172.16.0.0/24(0:254), type=7, distance=110, metric=20
```

According to the debugging printouts:

* The OSPFv2 internal route is installed in the routing table almost exactly five seconds after the OSPFv2 adjacency is established. The route is redistributed into RIPv2 almost immediately (and a flash RIPv2 update is sent).
* The OSPFv2 external route is installed in the routing table a second later and is sent out in another RIPv2 update.

There's almost no delay between the route redistribution and the flash update. Adding **debug rip packet** to the previous debugging options results in this (heavily cleaned up) log:

```
...
2026-12-13 11:44:22.874 [DEBG] zebra: [Z1MP1-RFGJA] (0:254):10.0.0.3/32(0): Redist update re 0x7e83ff667d30 (ospf), old 0x0 (None)
2026-12-13 11:44:22.874 [DEBG] zebra: [HW8ZM-FRFCQ] redistribute_update: client rip 10.0.0.3/32(0:254), type=7, distance=110, metric=10
2026-12-13 11:44:22.874 [DEBG] ripd: [NDAGH-Z85V7] rip_send_packet 10.1.0.1 > 224.0.0.9 (eth1)
2026-12-13 11:44:22.874 [DEBG] ripd: [G4HZH-53B3V] SEND RESPONSE version 2 packet size 24
2026-12-13 11:44:22.874 [DEBG] ripd: [XHCQJ-PBD83]   10.0.0.3/32 -> 0.0.0.0 family 2 tag 0 metric 1
...
2026-12-13 11:44:23.875 [DEBG] zebra: [Z1MP1-RFGJA] (0:254):172.16.0.0/24(0): Redist update re 0x7e83ff667da0 (ospf), old 0x0 (None)
2026-12-13 11:44:23.875 [DEBG] zebra: [HW8ZM-FRFCQ] redistribute_update: client rip 172.16.0.0/24(0:254), type=7, distance=110, metric=20
2026-12-13 11:44:25.876 [DEBG] ripd: [NDAGH-Z85V7] rip_send_packet 10.1.0.1 > 224.0.0.9 (eth1)
2026-12-13 11:44:25.876 [DEBG] ripd: [G4HZH-53B3V] SEND RESPONSE version 2 packet size 24
2026-12-13 11:44:25.876 [DEBG] ripd: [XHCQJ-PBD83]   172.16.0.0/24 -> 0.0.0.0 family 2 tag 0 metric 1
```

Finally, let's look at the **debug ospf event** log (again, heavily filtered; that one has severe verbal diarrhea):

{{<printout>}}
2026-12-13 11:47:47.865 [NTFY] ospfd: [Y05P2-YJVXY] AdjChg: Nbr 10.0.0.3, NbrIP 10.1.0.6 (default) on eth2:10.1.0.5: Loading -> Full (LoadingDone)
2026-12-13 11:47:47.865 [DEBG] ospfd: [PX5CC-Z46XW] SPF: calculation timer scheduled
2026-12-13 11:47:47.865 [DEBG] ospfd: [PQSV2-Q4Z5S] SPF: calculation timer is already scheduled: 0x740143709490
2026-12-13 11:47:47.875 [DEBG] ospfd: [P43T9-HM2M6] SPF: Timer (SPF calculation expire)
2026-12-13 11:47:47.876 [DEBG] ospfd: [S1FG7-WJ415] ospf_spf_calculate: Start: running Dijkstra for area 0.0.0.0
...
2026-12-13 11:47:47.876 [DEBG] ospfd: [VE2RF-67E8G] found Router LSA 10.0.0.3
2026-12-13 11:47:47.876 [DEBG] ospfd: [R9BAP-F0K17] The LSA doesn't have a link back
...
2026-12-13 11:47:52.866 [DEBG] ospfd: [GAG1P-PT9JG] default:LSA[Flooding]: start, NBR 10.0.0.3 (Full), cur(0x7401436c1640), New-LSA[Type1,id(10.0.0.3),ar(10.0.0.3)]
2026-12-13 11:47:52.866 [DEBG] ospfd: [PX5CC-Z46XW] SPF: calculation timer scheduled
2026-12-13 11:47:52.866 [DEBG] ospfd: [WGFTV-3KM3B] SPF: calculation timer delay = 10 msec
...
2026-12-13 11:47:52.877 [DEBG] ospfd: [YD6EH-5241W] ospf_spf_process_stubs: processing router LSA, id: 10.0.0.3
2026-12-13 11:47:52.877 [DEBG] ospfd: [WSZ0V-4F6P1] ospf_spf_process_stubs: we have 3 links to process
2026-12-13 11:47:52.877 [DEBG] ospfd: [X2VER-QSG31] ospf_intra_add_stub: processing route to 10.0.0.3/32
2026-12-13 11:47:52.877 [DEBG] ospfd: [QK7NM-FD67D] ospf_intra_add_stub: installing new route
2026-12-13 11:47:52.877 [INFO] ospfd: [HRX11-4AW3M] SPF Processing Time(usecs): 221
2026-12-13 11:47:52.887 [DEBG] zebra: [SJ6HS-F486Q] process_subq_early_route_add: (default:?):10.0.0.3/32: Inserting route rn 0x7e83ff685d30, re 0x7e8400083940 (ospf/IPv4/unicast) existing 0x0, same_count 0
2026-12-13 11:47:52.887 [DEBG] zebra: [ZFRN1-EZNJZ] default(0:254):10.0.0.3/32: Adding route rn 0x7e83ff685d30, re 0x7e8400083940 (ospf)
2026-12-13 11:47:53.878 [INFO] ospfd: [RHDX2-GZB1C] SPF Processing Time(usecs): External Routes: 35
2026-12-13 11:47:53.888 [DEBG] zebra: [SJ6HS-F486Q] process_subq_early_route_add: (default:?):172.16.0.0/24: Inserting route rn 0x7e83ff685150, re 0x7e84000839b0 (ospf/IPv4/unicast) existing 0x0, same_count 0
{{</printout>}}

The logs contain a few bits of useful information:

* The SPF timers are too aggressive; the first SPF run is triggered (lines 2-4) before the remote router manages to flood its LSAs (lines 7-8).
* The five-second delay is caused by the remote router not flooding its changed type-1 LSA. Once that LSA is flooded (line 10), the second SPF run starts almost immediately (line 11), and the internal OSPFv2 route is installed in the IP RIB and redistributed (line 16-17).
* However, there's still an unexplained one-second delay between the "SPF Processing Time" (line 18) and the "SPF Processing Time: External Routes" (line 21) messages.

Armed with the debugging printouts, I asked Gemini what the root cause was, and it quickly pointed to a [hard-coded interval in FRRouting code](https://github.com/FRRouting/frr/blob/cf4e29a8975858436e2d5b15b4c1a07d2cf59cc8/ospfd/ospf_ase.c#L185) inherited from a previous project almost exactly 24 years ago. Digging deeper, Gemini found that Quagga (the project FRR was forked from) inherited that code from Zebra. Here's what Gemini had to say about the reasons for a 1-second delay; regardless of how true it is, it sounds somewhat plausible:

{{<long-quote>}}
When GNU Zebra's OSPF engine was first built, internal SPF had not yet received modern sub-second exponential backoff throttling (timers throttle spf). To prevent ospfd from re-running full external route calculations (ospf_ase_calculate_route) back-to-back during multi-packet Type-5 LSA floods or right as internal topology changes were settling, the authors gated ospf->t_ase_calc behind a fixed 1-second timer (#define OSPF_ASE_CALC_INTERVAL 1).
{{</long-quote>}}

And now we know: OSPFv2 networks using FRRouting take one second longer than necessary to converge due to an ancient hard-coded constant nobody touched in at least 25 years.
