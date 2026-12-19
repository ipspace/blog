---
kb_section: GracefulShutdown
minimal_sidebar: true
pre_scroll: true
title: Graceful Shutdown on Edge Routers
date: 2007-12-01 08:00:00+0100
---
The OSPF stub router advertisement works best if the router about to be removed from the network serves as a transit OSPF router (a router in the middle of an OSPF network). If you want to achieve the same effects on an edge router (a router with stub networks) or an AS boundary router (redistributing external routing information into OSPF), you have to take additional precautions.

To illustrate the problems that can arise, let's assume we want to shut down the X1 router in the sample network (Figure 3).

{{<figure src="/kb/Internet/GracefulShutdown/X1Shutdown.jpg" caption="Figure 3: Router X1 should be removed from the network">}}

If OSPF is run on the LAN connecting X1 and X2, the LAN subnet is modeled as a network (type-2) LSA, resulting in the OSPF topology in area 0 shown in Figure 4.

{{<figure src="/kb/Internet/GracefulShutdown/X1NetLSA.jpg" caption="Figure 4: Area 0 topology with external LAN modeled as a transit OSPF network">}}

Before the shutdown procedure is started, the traffic from C1 to EXT flows through X1 (Listing 8).

{{<cc>}}Listing 8: Traffic from C1 to EXT flows over Serial 1/1 (through X1){{</cc>}}
```
C1#show ip route | section 192.168.0.0
O    192.168.0.0/24 [110/74] via 10.7.5.2, 00:07:21, Serial1/1
```

When the **max-metric router-lsa** is configured on X1, the cost of the link between X1 and the attached LAN is increased as displayed in Figure 5 (the modified router LSA is displayed in Listing 9).

{{<figure src="/kb/Internet/GracefulShutdown/X1NetLSAStub.jpg" caption="Figure 5: Area 0 topology with max-metric router-lsa configured on X1">}}

{{<cc>}}Listing 9: Modified router LSA advertised by X1{{</cc>}}
```
C1#show ip ospf database router 10.0.5.1

… the printout has been shortened …

  LS Type: Router Links
  Link State ID: 10.0.5.1
  AS Boundary Router
  Number of Links: 6

… stub links have been removed …

    Link connected to: a Transit Network
     (Link ID) Designated Router address: 192.168.0.2
     (Link Data) Router Interface address: 192.168.0.1
      Number of TOS metrics: 0
       TOS 0 Metrics: 65535

    Link connected to: another Router (point-to-point)
     (Link ID) Neighboring Router ID: 10.0.1.2
     (Link Data) Router Interface address: 10.7.5.14
      Number of TOS metrics: 0
       TOS 0 Metrics: 65535

    Link connected to: another Router (point-to-point)
     (Link ID) Neighboring Router ID: 10.0.1.1
     (Link Data) Router Interface address: 10.7.5.2
      Number of TOS metrics: 0
       TOS 0 Metrics: 65535
```

The increased link cost between X1 and the network LSA representing the IP subnet 192.168.0.0/24 results in the desired topology where the traffic from C1 toward the EXT router flows through C2 and X2 (see Listing 10).

{{<cc>}}Listing 10: Traffic from C1 to EXT flows over the LAN interface (through C2 and X2){{</cc>}}
```
C1#show ip route | section 192.168.0.0
O    192.168.0.0/24 [110/84] via 10.0.2.2, 00:00:05, FastEthernet0/0
```

Running OSPF on a LAN with third-party devices attached to it is an obvious security risk. In a high-quality production network, OSPF would very likely be disabled on the LAN between X1 and X2 with the **passive-interface** router configuration command (the OSPF configuration on X1 is included in Listing 11), resulting in the OSPF topology displayed in Figure 6.

{{<note>}}

You might want to use the same setup in small remote offices that should never become a transit site in the network.

{{</note>}}

{{<figure src="/kb/Internet/GracefulShutdown/X1RtrLSA.jpg" caption="Figure 6: Area 0 topology with external LAN represented as stub networks">}}

{{<cc>}}Listing 11: OSPF configuration on X1{{</cc>}}
```
X1#show running | section router ospf
router ospf 1
 log-adjacency-changes
 passive-interface FastEthernet0/0
 network 0.0.0.0 255.255.255.255 area 0
```

When the **max-metric router-lsa** router configuration command is entered on X1 in this scenario, the traffic from C1 to EXT still flows through X1 (Listing 12) as the command only increases the link costs, not the costs of the stub networks. The resulting OSPF topology is displayed in Figure 7.

{{<cc>}}Listing 12: The route to the external LAN on C1 still points to X1{{</cc>}}
```
C1#show ip route | section 192.168.0.0
O    192.168.0.0/24 [110/74] via 10.7.5.2, 00:02:34, Serial1/1
```

{{<figure src="/kb/Internet/GracefulShutdown/X1RtrLSAStub.jpg" caption="Figure 7: The OSPF cost from C1 to the stub subnet advertised by X1 is not increased">}}

As the OSPF cost from C1 to X1 is still 64 (only the outbound cost is considered in the SPF graph) and X1 advertises the LAN prefix with a cost of 10 (default cost of an Ethernet interface), the OSPF cost from C1 to the IP prefix 192.168.0.0/24 advertised by X1 is still 74, which is better than the path going through X2.

To solve this challenge, you have to use additional options of the **max-metric router-lsa** command that increase the costs of other OSPF topology elements, not just the link costs. The options are summarized in Table 1.

{{<cc table>}}Table 1: Configuration options of the max-metric router-lsa command{{</cc>}}
| Option | Description |
| --- | --- |
| **include-stub** | Increases the OSPF cost of the stub networks included in the router LSA. Use in scenarios where multiple OSPF routers advertise the same stub network. |
| **summary-lsa** | Increases the OSPF cost of the inter-area summary routes (type-3 LSAs). Use in scenarios where the stub subnets are part of the summary route (dictating its cost), but you don't want to use the **include-stub** option. |
| **external-lsa *metric*** | Increases the metric on external routes advertised by the router. |
{.fmtTable}

In our scenario, we have to increase the cost of the stub networks with the **max-metric router-lsa include-stub** configuration command. This command increases all the costs advertised in the router (type-1) LSA. The router LSA advertised by X1 after this command has been entered is displayed in Listing 13 and the resulting routing table on C1 is shown in Listing 14 (note that the traffic from C1 toward EXT now flows over C2 and X2).

{{<cc>}}Listing 13: The metrics of stub networks advertised by X1 are set to 65535{{</cc>}}
```
C1#show ip ospf database router 10.0.5.1

… the printout has been shortened …

  Link State ID: 10.0.5.1
  AS Boundary Router
  Number of Links: 6

    Link connected to: a Stub Network
     (Link ID) Network/subnet number: 192.168.0.0
     (Link Data) Network Mask: 255.255.255.0
      Number of TOS metrics: 0
       TOS 0 Metrics: 65535

… rest of the printout deleted …
```

{{<cc>}}Listing 14: Traffic from C1 to EXT flows over C2 and X2{{</cc>}}
```
C1#show ip route | section 192.168.0.0
O    192.168.0.0/24 [110/84] via 10.0.2.2, 00:06:15, FastEthernet0/0
```

The increase of the stub network costs has almost no side effects on the OSPF network, unless some of the routers in it work according to the ancient OSPF specifications from [RFC1247](https://www.ietf.org/rfc/rfc1247.txt) (which was made obsolete by [RFC1583](https://www.ietf.org/rfc/rfc1583.txt) in 1994 and further made obsolete by at least two more RFCs). If you would happen to have such equipment in your network, it would probably ignore stub subnets with maximum cost, making router's loopback interfaces unreachable (and potentially making the router itself unreachable from anywhere but from the directly connected neighbors).
