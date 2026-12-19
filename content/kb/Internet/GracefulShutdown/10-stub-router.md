---
kb_section: GracefulShutdown
minimal_sidebar: true
pre_scroll: true
title: OSPF Stub Router Advertisement
date: 2007-12-01 08:00:00+0100
---
OSPF implements graceful shutdown with the Stub Router Advertisement feature [documented in RFC 3137](https://www.ietf.org/rfc/rfc3137.txt). On Cisco IOS, this feature is configured with the **max-metric router-lsa** router configuration command, which causes the router to modify its router (type-1) Link State Advertisement (LSA), changing the costs to all adjacent routers and networks (type-2 LSA) to 65535 (maximum per-hop cost allowed by OSPF).

The operation of this feature is best illustrated with an example. Let's assume we have a highly redundant network shown in Figure 1.

{{<figure src="/kb/Internet/GracefulShutdown/SampleNetwork.jpg" caption="Figure 1: Sample multi-area OSPF network with external connectivity">}}

{{<note>}}

The network in Figure 1 is highly redundant, but does not offer any internal load-sharing capabilities due to different line speeds on primary and backup paths.

{{</note>}}

As expected, the LAN subnet between X1 and X2 (192.168.0.0/24) can be reached via two paths from the POP router (Listing 1).

{{<cc>}}Listing 1: Two equal-cost routes to external LAN from the POP router{{</cc>}}
```
POP#show ip route | section 192.168.0.0
O IA 192.168.0.0/24 [110/138] via 10.7.1.5, 00:05:12, Serial1/1
                    [110/138] via 10.7.1.1, 00:04:29, Serial1/0
```

Configuring **max-metric router-lsa** on C1 as the first step in router shutdown process changes the *inbound* cost of all OSPF links on C1 to 65535 (similar, but not equivalent to changing OSPF interface cost), resulting in the network topology displayed in Figure 2.

{{<figure src="/kb/Internet/GracefulShutdown/OSPFMultiarea.jpg" caption="Figure 2: OSPF topology with max-metric router-lsa configured on C1">}}

After the **max-metric router-lsa** has been configured, C1 starts advertising high link costs in its router LSA; the Listing 2 displays its router LSA as seen from the POP router. It also recalculates the OSPF topology in all areas (C1 is an area border router) and advertises summary LSAs (inter-area routes) with increased costs (Listing 3). After receiving the changed LSAs from C1, the POP router recalculates the OSPF topology and starts using the path going through C2 as the only path to the 192.168.0.0/24 subnet (Listing 4).

{{<cc>}}Listing 2: Router LSA advertised by C1 as seen on the POP router{{</cc>}}
```
POP#show ip ospf database router 10.0.1.1

… the printout has been shortened …

  Routing Bit Set on this LSA
  Advertising Router: 10.0.1.1

    Link connected to: another Router (point-to-point)
     (Link ID) Neighboring Router ID: 10.1.0.3
     (Link Data) Router Interface address: 10.7.1.1
       TOS 0 Metrics: 65535

    Link connected to: a Stub Network
     (Link ID) Network/subnet number: 10.7.1.0
     (Link Data) Network Mask: 255.255.255.252
       TOS 0 Metrics: 64
```

{{<cc>}}Listing 3: Inter-area route to 192.168.0.0/24 advertised by C1 and C2{{</cc>}}
```
POP#show ip ospf database summary 192.168.0.0

… the printout has been shortened …

                Summary Net Link States (Area 1)

  Link State ID: 192.168.0.0 (summary Network Number)
  Advertising Router: 10.0.1.1
  Network Mask: /24
        TOS: 0  Metric: 65545

  Link State ID: 192.168.0.0 (summary Network Number)
  Advertising Router: 10.0.1.2
  Network Mask: /24
        TOS: 0  Metric: 74
```

{{<cc>}}Listing 4: The POP router uses a single route toward the external LAN subnet{{</cc>}}
```
POP#show ip route | section 192.168.0.0
O IA 192.168.0.0/24 [110/138] via 10.7.1.5, 00:07:56, Serial1/1
```

Last but definitely not least, it's important to mention that the increased OSPF cost reported by an OSPF stub router triggers OSPF recalculations that will select alternate OSPF paths if they exist. If there is no alternate OSPF path, the path through the stub router (configured with the **max-metric router-lsa**) will still be used, as it's a valid OSPF path. The stub router advertisement will thus not trigger a failover to a backup route learned through another routing protocol.
