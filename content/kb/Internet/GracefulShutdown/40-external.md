---
kb_section: GracefulShutdown
minimal_sidebar: true
pre_scroll: true
title: External Routes
date: 2007-12-01 08:00:00+0100
---
The results of configuring stub router advertisement on an AS boundary router (a router inserting external routes into an OSPF network) is very similar to the situation described in the previous section. The **max-metric router-lsa** configuration command increases only the costs of the router's inbound links, which have no effect on the OSPF topology for subnets originated by the router.

For example, if both X1 and X2 originate an external conditional default route (configuration of X1 is included in Listing 15), the default route on C1 will still point to X1 (Listing 16) even after the **max-metric router-lsa** command has been entered, as the cost of the default route advertised by X1 has not changed (the external route LSAs are displayed in Listing 17).

{{<cc>}}Listing 15: OSPF default route configuration on X1{{</cc>}}
```
router ospf 1
log-adjacency-changes
 passive-interface FastEthernet0/0
 network 0.0.0.0 255.255.255.255 area 0
 default-information originate always metric 20 route-map DefaultRoute
!
route-map DefaultRoute permit 10
 match ip address prefix-list DefaultSubnet
!
ip prefix-list DefaultSubnet seq 5 permit 172.16.0.0/24
```

{{<cc>}}Listing 16: Default route on C1 points to X1{{</cc>}}
```
C1#show ip route | section 0.0.0.0/0
O*E2 0.0.0.0/0 [110/20] via 10.7.5.2, 01:09:32, Serial1/1
```

{{<cc>}}Listing 17: External subnet LSAs in OSPF area 0{{</cc>}}
```
C1#show ip ospf database external

… the printout has been shortened …

  LS Type: AS External Link
  Link State ID: 0.0.0.0 (External Network Number)
  Advertising Router: 10.0.5.1 (X1)
  Network Mask: /0
        Metric Type: 2 (Larger than any link state path)
        Metric: 20
        Forward Address: 0.0.0.0
        External Route Tag: 1

  LS Type: AS External Link
  Link State ID: 0.0.0.0 (External Network Number)
  Advertising Router: 10.0.5.2 (X2)
  Network Mask: /0
        Metric Type: 2 (Larger than any link state path)
        Metric: 20
        Forward Address: 0.0.0.0
        External Route Tag: 1
```

The **max-metric router-lsa external-lsa \[*metric*\]** command solves this issue as well; when entered, the metric on external routes inserted into the OSPF network is increased (the resulting type-5 LSA from X1 is displayed in Listing 18), resulting in the network topology where all the traffic is rerouted around the device about to be removed if there is an alternate OSPF path (or, in case of the external routes, if another router is inserting the same external IP prefix into the OSPF topology).

{{<cc>}}Listing 18: Default route advertised by X1{{</cc>}}
```
C1#show ip ospf database external adv-router 10.0.5.1

… the printout has been shortened …

  Link State ID: 0.0.0.0 (External Network Number)
  Advertising Router: 10.0.5.1
  Network Mask: /0
        Metric Type: 2 (Larger than any link state path)
        Metric: 16711680
```

Contrary to the **max-metric router-lsa include-stub** configuration command which has almost no impact on the network, the **max-metric router-lsa external-lsa** causes flooding of all external LSAs originated by the router. In designs where an ASBR advertises a large number of external routes into an OSPF network, the resulting OSPF traffic could cause significant utilization of resources throughout the network. The **max-metric router-lsa external-lsa** command should thus only be used in scenarios where multiple ASBRs advertise the same external prefixes into the OSPF domain.
