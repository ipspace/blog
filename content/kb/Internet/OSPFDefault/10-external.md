---
kb_section: OSPFDefault
minimal_sidebar: true
pre_scroll: true
title: External Default Route Origination
date: 2008-07-01 08:00:00+0200
---
The default route is announced as the IP prefix 0.0.0.0/0 in OSPF. Because you can't configure this prefix from a directly connected interface, it can be inserted into the OSPF domain only as an external or inter-area (summary) route. However, regular route redistribution does not work; even if the default route is in the IP routing table, it will not be redistributed into OSPF. To generate an external default route into an OSPF domain, you have to configure the **default-information originate** command on a router. This command automatically changes the router into an autonomous system boundary router (ASBR), the router that connects the OSPF domain to other routing protocols.

When your network has a single upstream link (for example, a single connection to the Internet), the ASBR with the upstream link should advertise the default route unconditionally; after all, even if the upstream link fails, there is no alternate path that the packets could be taking. The unconditional advertising of the default route is achieved with the **default-information originate always** command.

In the sample network, assuming that X1 is the only gateway to the Internet (Figure 2), the OSPF configuration displayed in Listing 1 will ensure that X1 will advertise the default route into the OSPF network regardless of the state of the upstream link.

{{<figure src="/kb/Internet/OSPFDefault/SingleUplink.jpg" caption="Figure 2: OSPF network with a single Internet connection">}}

{{<cc>}}Listing 1: Unconditional default route origination on X1{{</cc>}}
```
interface Loopback0
 ip address 10.0.1.4 255.255.255.255
 ip ospf 1 area 0
!
interface Serial1/0
 description *** Link to A1 ***
 ip address 10.0.7.10 255.255.255.252
 ip ospf 1 area 0
!
interface Serial1/1
 description *** Link to A3 ***
 ip address 10.0.7.54 255.255.255.252
 ip ospf 1 area 0
!
interface Serial1/3
 description *** Upstream link to the Internet ***
 ip address 10.0.7.37 255.255.255.252
!
router ospf 1
 log-adjacency-changes
 default-information originate always
```

If you inspect the external OSPF Link State Advertisements (LSA) on any router within area 0, you'll notice the IP prefix 0.0.0.0/0 advertised from X1 (Listing 2). With no additional configuration options, the default route is advertised as an External Type 2 (E2) route with metric 1.

{{<cc>}}Listing 2: External default route LSA on A1{{</cc>}}
```
A1#show ip ospf database external 0.0.0.0

            OSPF Router with ID (10.0.1.1) (Process ID 1)

                Type-5 AS External Link States

  Routing Bit Set on this LSA
  LS age: 204
  Options: (No TOS-capability, DC)
  LS Type: AS External Link
  Link State ID: 0.0.0.0 (External Network Number )
  Advertising Router: X1
  LS Seq Number: 80000001
  Checksum: 0xC1E1
  Length: 36
  Network Mask: /0
        Metric Type: 2 (Larger than any link state path)
        TOS: 0
        Metric: 1
        Forward Address: 0.0.0.0
        External Route Tag: 1
```

{{<note>}}

You can display the advertising router's name in the **show ip ospf database** commands with the **ip ospf name-lookup** global configuration command.

{{</note>}}
