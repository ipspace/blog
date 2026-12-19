---
kb_section: BFD
minimal_sidebar: true
pre_scroll: true
title: BFD in Action
date: 2008-11-07 07:17:00+0100
---
In Figure 4, I've set up a very simple lab network to illustrate BFD failure-detection capabilities: two OSPF routers connected over a Fast Ethernet link. I've synchronized the times with Network Time Protocol to ensure that the *syslog* messages will indicate proper chronological order of events.

{{<figure src="/kb/Internet/BFD/BFDTestbed.png" caption="Figure 4: BFD test network">}}

In this example, I've configured BFD on the Fast Ethernet interfaces (remember that BFD doesn't work on serial interfaces yet on the 2800 series routers) and configured the OSPF routing protocol to use it with the configuration commands from [Listing 3](/kb/Internet/BFD/10-configure/). After configuring BFD and OSPF, I used the **show bfd neighbor** command to check the BFD neighbors (Listing 6).

{{<cc>}}Listing 6: BFD neighbors registered by OSPF{{</cc>}}
```
a1#show ip ospf neighbor

Neighbor ID  Pri  State      Dead Time Address    Interface
172.16.0.21    0  FULL/  -   00:00:37  172.16.1.2 Serial0/0/0.100
172.16.0.12    1  FULL/BDR   00:00:31  10.0.0.6   FastEthernet0/0
a1#show bfd neighbor

OurAddr    NeighAddr  LD/RD  RH/RS  Holddown(mult)  State  Int
10.0.0.5   10.0.0.6    1/2    Up        0    (3 )   Up     Fa0/0
```

If you want to see which protocols use BFD to detect failure of a particular BFD neighbor, use the **show bfd neighbors details** command. The printout in Listing 7 indicates that both OSPF and HSRP use BFD to improve neighbor failure-detection times.

{{<cc>}}Listing 7: BFD is used by OSPF and HSRP{{</cc>}}
```
a1#show bfd neighbors details

OurAddr    NeighAddr  LD/RD  RH/RS  Holddown(mult)  State  Int
10.0.0.5   10.0.0.6    1/2    Up        0    (3 )   Up     Fa0/0

Session state is UP and using echo function with 100 ms interval.
Local Diag: 0, Demand mode: 0, Poll bit: 0
MinTxInt: 1000000, MinRxInt: 1000000, Multiplier: 3
Received MinRxInt: 1000000, Received Multiplier: 3
Holddown (hits): 0(0), Hello (hits): 1000(866)
Rx Count: 525, Rx Interval (ms) min/max/avg: 1/23596/923 last: 176 ms ago
Tx Count: 869, Tx Interval (ms) min/max/avg: 1/1000/869 last: 624 ms ago
Elapsed time watermarks: -1 0 (last: 0)
Registered protocols: OSPF HSRP
Uptime: 00:05:59
Last packet: Version: 1            - Diagnostic: 0
             State bit: Up         - Demand bit: 0
             Poll bit: 0           - Final bit: 0
             Multiplier: 3         - Length: 24
             My Discr.: 2          - Your Discr.: 1
             Min tx interval: 1000000    - Min rx interval: 1000000
             Min Echo interval: 100000
```

## Failure Detection with BFD

Without BFD, neighbor failure detection relies exclusively on OSPF *hello* timers. A1 thus realized that A2 was no longer available approximately half a minute after I shut down the Fast Ethernet interface on A2 (Listing 8).

{{<cc>}}Listing 8: Neighbor failure-detection with OSPF{{</cc>}}
```
a2(config)#int fa 0/0
a2(config-if)#shut
a2(config-if)#
17:31:27.347: %LINK-5-CHANGED: Interface FastEthernet0/0, changed state to administratively down

a1#
17:32:01.723: %OSPF-5-ADJCHG: Process 1, Nbr 172.16.0.12 on FastEthernet0/0 from FULL to DOWN, Neighbor Down: Dead timer expired
```

When using BFD, A1 detected that A2 was no longer reachable long before A2 had time to generate the *syslog* message indicating that the interface had been disabled (Listing 9).

{{<cc>}}Listing 9: OSPF neighbor loss-detection with BFD{{</cc>}}
```
a2(config-if)#shut
a2(config-if)#
17:34:10.304: %OSPF-5-ADJCHG: Process 1, Nbr 172.16.0.11 on FastEthernet0/0 from FULL to DOWN, Neighbor Down: Interface down or detached
17:34:12.300: %LINK-5-CHANGED: Interface FastEthernet0/0, changed state to administratively down

a1#
17:34:10.615: %OSPF-5-ADJCHG: Process 1, Nbr 172.16.0.12 on FastEthernet0/0 from FULL to DOWN, Neighbor Down: BFD node down
```
