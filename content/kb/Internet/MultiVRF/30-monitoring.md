---
kb_section: MultiVRF
minimal_sidebar: true
pre_scroll: true
title: Monitoring Multi-VRF Implementation
date: 2009-09-02 08:00:00+0200
---
When you have to troubleshoot a Multi-VRF implementation, you can use the usual monitoring commands; most of the commands you'll find useful are either VRF-independent or include a **vrf** keyword. For example, the **show ip route** command can be used to inspect the global IP routing table (Listing 5) as well as the VRF routing table (Listing 6).

{{<cc>}}Listing 5: Global IP routing table on the Site router{{</cc>}}
```
Site#show ip route | begin Gateway
Gateway of last resort is not set

     10.0.0.0/8 is variably subnetted, 6 subnets, 3 masks
C       10.0.7.4/30 is directly connected, Serial1/0
O       10.0.1.2/32 [110/65] via 10.0.7.6, 00:00:14, Serial1/0
O       10.2.2.0/24 [110/65] via 10.0.7.6, 00:00:14, Serial1/0
C       10.0.1.1/32 is directly connected, Loopback0
C       10.0.7.6/32 is directly connected, Serial1/0
C       10.5.3.0/24 is directly connected, FastEthernet0/0
```

{{<cc>}}Listing 6: VRF routing table on the Site router{{</cc>}}
```
Site#show ip route vrf Video | begin Gateway
Gateway of last resort is 0.0.0.0 to network 0.0.0.0

C    192.168.3.0/24 is directly connected, FastEthernet0/0.20
S*   0.0.0.0/0 is directly connected, Tunnel0
```

You can also use two monitoring commands specific to the VRF implementation:

* **show ip vrf *name*** displays the VRF parameters and the associated interfaces (Listing 7).
* **show ip vrf interfaces *name*** is very similar to the show ip interface brief command, but displays only the interfaces associated with the specified VRF (Listing 8).

{{<cc>}}Listing 7: Brief description of the Video VRF on the Site router{{</cc>}}
```
Site#show ip vrf Video
  Name                             Default RD          Interfaces
  Video                            65000:1             Tu0
                                                       Fa0/0.20
```

{{<cc>}}Listing 8: Interface status for the Video VRF on the Site router{{</cc>}}
```
Site#show ip vrf interfaces Video
Interface              IP-Address      VRF                  Protocol
Tu0                    192.168.3.1     Video                up
Fa0/0.20               192.168.3.1     Video                up
```

Finally, the **show running vrf *name*** command displays the VRF-related router configuration. This command displays the VRF definition, interface configuration, routing protocol configuration, and static routes associated with the specified VRF. The VRF-related configuration on the *Site* router is shown in Listing 9.

{{<cc>}}Listing 9: VRF-related configuration on the Site router{{</cc>}}
```
Site#show running vrf Video
Building configuration...

Current configuration : 504 bytes
ip vrf Video
 rd 65000:1
 route-target export 65000:1
 route-target import 65000:1
!
!
interface FastEthernet0/0.20
 encapsulation dot1Q 20
 ip vrf forwarding Video
 ip address 192.168.3.1 255.255.255.0
!
interface Tunnel0
 ip vrf forwarding Video
 ip unnumbered FastEthernet0/0.20
 tunnel source Loopback0
 tunnel destination 10.0.1.3
!
ip route vrf Video 0.0.0.0 0.0.0.0 Tunnel0
end
```
