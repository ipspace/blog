---
kb_section: Extranet
minimal_sidebar: true
pre_scroll: true
title: Implementation of the Extranet Architecture
date: 2009-01-07 06:38:00+0100
---
Use the following configuration steps on the *exCore* router to implement the extranet architecture described in the previous section:

1. Configure the global IP routing.
2. Configure the NAT of outside IP addresses.
3. Configure the VRF and the IP routing process for each customer.
4. Configure the NAT-related routing in the customer VRF.
5. Configure the NAT pool and NAT in the customer VRF.

## Configure the Global IP Routing

The global IP routing configuration depends on the complexity of the extranet provider's network. In the case study, we'll use a very simple network consisting of a single IP subnet linking the extranet server with the *exCore* router. The IP addresses used by the NAT pools will belong to the same IP subnet to simplify the routing configuration. The global configuration of the *exCore* router is shown in Listing 1.

{{<cc>}}Listing 1: Global configuration of the exCore router{{</cc>}}
```
service timestamps debug datetime msec
service timestamps log datetime msec
!
hostname exCore
!
logging buffered 4096
!
ip subnet-zero
!
ip cef
!
interface Loopback0
 ip address 10.0.1.1 255.255.255.255
!
interface FastEthernet0/0
 description LAN link to the Extranet server
 ip address 10.17.3.1 255.255.255.0
!
ip classless
!
end
```

## Configure the Outside NAT

Before connecting the first customer to the *exCore* router, you need to configure the global NAT. The customer networks will be configured as *inside* interfaces and the server LAN as the *outside* interface.

{{<note>}}

If you need any-to-any NAT between participants' networks, you could use the NAT virtual interface feature.

{{</note>}}

The global **ip nat outside source** command will define the translation of the server's private IP address (10.17.3.2) used within the extranet provider's network to the "public" IP address (192.168.0.1) advertised to the participants. We'll also configure NAT logging to keep router-level track of participants' activities (the server logs will provide additional feedback). The configuration of the outside NAT is included in Listing 2.

{{<cc>}}Listing 2: Outside NAT configuration{{</cc>}}
```
interface FastEthernet0/0
 description LAN link to the extranet server
 ip nat outside
!
ip nat log translations syslog
!
ip nat outside source static 10.17.3.2 192.168.0.1
```

## Configure the VRF and the IP Routing Process for Each Customer

When you connect a new participant to the extranet, you have to do the following:

1. Create a VRF for the participant, specifying a unique route distinguisher (RD) and router target (RT).

{{<note>}}

Private autonomous system (AS) 65000 is used in the RD and RT values. If you want to build a large-scale distributed solution, you should use your public AS number as the high-order part of RD and RT.

{{</note>}}

2. Configure the interface that links the *exCore* router to the participant's network. Make sure that you've configured the VRF to which the interface belongs.

3. Create a VRF-specific routing process.

A sample configuration for a customer running OSPF with the *exCore* router is included in Listing 3.

{{<note warn>}}

The **capability vrf-lite** router configuration command should be used when configuring OSPF on a router using MPLS VPN without the MPLS VPN backbone.

{{</note>}}

{{<cc>}}Listing 3: Configuration of a sample customer running OSPF with the exCore router{{</cc>}}
```
ip vrf Customer_2
 rd 65000:2
 route-target export 65000:2
 route-target import 65000:2
!
!
router ospf 2 vrf Customer_2
 log-adjacency-changes
 capability vrf-lite
 network 0.0.0.0 255.255.255.255 area 22
!
interface Serial1/1
 description Link to Customer_2
 ip vrf forwarding Customer_2
 ip address 10.0.7.17 255.255.255.252
 encapsulation ppp
```

A security-conscious customer might want to use static routing with the extranet provider. In this case, simply configure a default static route pointing toward the customer's router (Listing 4).

{{<cc>}}Listing 4: Static routing in customer VRF{{</cc>}}
```
ip vrf Customer_1
 rd 65000:1
 route-target export 65000:1
 route-target import 65000:1
!
ip route vrf Customer_1 0.0.0.0 0.0.0.0 Serial1/0 10.0.7.14
!
interface Serial1/0
 description Link to C1A
 ip vrf forwarding Customer_1
 ip address 10.0.7.13 255.255.255.252
```

## Configure the NAT-Related Routing in the Customer VRF

After you've configured static routing or a dynamic routing protocol with an extranet participant, the VRF routing table on the *exCore* router contains routes for all IP prefixes in the customer network. (The IP routing table resulting from the configuration in Listing 4 is shown in Listing 5.) The return packets (from the extranet server to the hosts in the customer network) will thus be routed properly from the *exCore* router to the participant's network.

{{<cc>}}Listing 5: VRF routing table for a customer using static routing{{</cc>}}
```
exCore#show ip route vrf Customer_1 | begin Gateway
Gateway of last resort is 10.0.7.14 to network 0.0.0.0

S*    0.0.0.0/0 [1/0] via 10.0.7.14, Serial1/0
      10.0.0.0/8 is variably subnetted, 2 subnets, 2 masks
C        10.0.7.12/30 is directly connected, Serial1/0
L        10.0.7.13/32 is directly connected, Serial1/0
```

As you can see from Listing 5, the VRF routing table still has no route toward the extranet server. If the *exCore* router receives a packet sent from a host in the participant's network to the server's public IP address 192.168.0.1, the packet will be dropped. To ensure proper propagation of packets sent to the server, you have to configure a static host route in each VRF. The destination address of the static route should be the server's public IP address (192.168.0.1/32); the outgoing interface is the global LAN interface of the *exCore* router (Fast Ethernet 0/0) and the next-hop address is the actual (private) IP address of the server (10.17.3.2). The static route configuration for VRF *Customer_1* is displayed in Listing 6.

{{<note warn>}}

You have to specify the IP next-hop on VRF static routes pointing to multi-access interfaces. In our design, you must use the **global** keyword next to the next-hop IP address to indicate that the router should use the global CEF adjacency table to resolve it.

{{</note>}}

{{<cc>}}Listing 6: Static host route toward the extranet server in the customer VRF{{</cc>}}
```
ip route vrf Customer_1 192.168.0.1 255.255.255.255 →
  FastEthernet0/0 10.17.3.2 global
```

{{<note>}}

Each VRF is a completely independent instance. The same static route thus has to be configured for each VRF.

{{</note>}}

If you're running a participant-specific routing protocol on the *exCore* router, you have to redistribute the static route into the dynamic routing protocol (Listing 7). If you use static routes toward the customer, the customer has to create a static host route pointing toward the extranet server on its border router and redistribute the static route into its routing protocol (Listing 8).

{{<cc>}}Listing 7: Redistribution of VRF static route into the VRF routing protocol{{</cc>}}
```
ip route vrf Customer_2 192.168.0.1 255.255.255.255 →
  FastEthernet0/0 10.17.3.2 global
!
router ospf 2 vrf Customer_2
 redistribute static metric 10 subnets
```

{{<cc>}}Listing 8: Routing toward the extranet server on the customer's border router{{</cc>}}
```
hostname customerBorderRouter
!
interface Serial1/0
 description Link to NAT(ROUTER) S1/0
 ip address 10.0.7.14 255.255.255.252
!
router eigrp 33
 redistribute static metric 256 100 255 1 1500
 network 0.0.0.0
!
ip route 192.168.0.1 255.255.255.255 Serial1/0
```

## Configure the NAT Pool and NAT in the Customer VRF

The last step in the configuration process links the customer's VRF with the global IP routing table with a source IP address NAT. For each customer, you have to configure a NAT rule that will tell the router to perform the translations of source IP addresses for all packets sent toward the extranet server.

To support a large number of clients accessing the extranet server from the participant's network, you should use port address translation (PAT) in combination with a NAT pool. Each NAT pool can be used in a single **ip nat inside** configuration command; therefore, you need a dedicated pool for each participant VRF. The global IP routing on the *exCore* router is simplified if you take the IP addresses for the NAT pool from the IP subnet assigned to the global LAN interface of the *exCore* router. Unless you expect more than approximately 60,000 sessions from a single participant, a single IP address assigned to the participant's pool should be enough. The pool definitions for the first two extranet participants are shown in Listing 9.

{{<cc>}}Listing 9: NAT pool definitions on the exCore router{{</cc>}}
```
ip nat pool Customer_1 10.17.3.31 10.17.3.31 prefix-length 24
ip nat pool Customer_2 10.17.3.32 10.17.3.32 prefix-length 24
```

After creating the NAT pool, you can configure NAT for each VRF. I've created an access list to limit the address translations to ICMP and Web traffic going toward the extranet server and used it in the **ip nat inside source list** configuration commands (Listing 10).

{{<cc>}}Listing 10: Per-VRF NAT configuration on the exCore router{{</cc>}}
```
ip nat inside source list xServer pool Customer_1 →
  vrf Customer_1 overload
ip nat inside source list xServer pool Customer_2 →
  vrf Customer_2 overload
!
ip access-list extended xServer
 permit tcp any host 192.168.0.1 eq www
 permit icmp any host 192.168.0.1
```

{{<note>}}

You have to use the **overload** keyword in the NAT configuration to allow multiple clients to use the same global IP address. You also have to specify the customer VRF in the **ip nat inside source** command; otherwise, the rule will not be applied to packets entering the router through a VRF interface.

{{</note>}}
