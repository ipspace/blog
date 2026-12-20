---
kb_section: MPLS
minimal_sidebar: true
pre_scroll: true
no_bottom: true
title: MPLS VPN Cheat Sheet
url: /kb/tag/MPLS/MPLS_VPN_Cheat_Sheet/
date: "2008-12-12 07:00:00"
tags: [ MPLS VPN ]
---
A quick reference of MPLS VPN terminology, design rules, and basic Cisco IOS configuration.
<!--more-->
{{<note migrated>}}
Ivan Pepelnjak wrote this cheat sheet in December 2008; NIL Data Communications published it as a PDF document. We converted the original Word document into a web page in December 2026.
{{</note>}}

## Reference Diagram

{{<figure src="/kb/tag/MPLS/MPLS_VPN_Cheat_Sheet.png">}}

## Terminology

PE-router
:   A provider router connected to customer networks

P-router
:   A provider router with no customer links

CE-router
:   A customer router connected to the Service Provider network

VRF
:   Virtual routing and forwarding table

MP-BGP
:   Multi-protocol BGP

VPNv4
:   96-bit address composed of 64-bit RD and 32-bit IP address

RD (Route Distinguisher)
:   64-bit value that makes customer IP addresses globally unique. Usually written in the AS:NN notation.

RT (Route Target)
:   64-bit BGP community that controls route import/export between VPNv4 BGP table and customer VRF

More details: [MPLS VPN Terminology](/kb/tag/MPLS/MPLS_VPN_Terminology/)

## Route Distinguisher Formats

| Type | Value | | Format |
|------|-------|-------|--------|
| 0x0000 | AS num | local | AS number + 4-byte local identifier (AS:NN) |
| 0x0001 | IP address | local | IP address + 2-byte local identifier (A.B.C.D:NN) |
| 0x0002 | AS num (4 byte) | local | 4-byte AS number + 2-byte local identifier (AS:NN) |
{.fmtTable}

## Route Target Formats

| Type | Value | | Format |
|------|-------|-------|--------|
| 0x00 0x03 | AS num | local | AS number + 4-byte local identifier (AS:NN) |
| 0x01 0x03 | IP address | local | IP address + 2-byte local identifier (A.B.C.D:NN) |
{.fmtTable}

## Simple Core Design Rules

* Configure IBGP sessions between PE-routers. Use BGP route reflectors for scalability.
* Run IBGP sessions between loopback interfaces.
* Advertise PE loopback interface with correct mask
* Do not summarize loopback addresses
* Establish end-to-end MPLS paths between PE-routers. Use LDP in simple networks.

## Simple VPN Design Rules

* Create one VRF for each customer connected to a PE-router.
* Use the same VRF name on all PE-routers (not required)
* Use unique RD and RT values for each customer. Make RD equal to RT. Use the same RD and RT on all PE routers.

## Simple PE-CE Design Rules

* Use numbered PE-CE interfaces (private IP addresses are OK)
* Use BGP as PE-CE routing protocol if possible
* When using BGP, use a unique AS number for each customer site
* Do not mix different non-BGP PE-CE routing protocols in the same VPN. Mixing BGP with other PE-CE routing protocols is acceptable
* Redistribute PE-CE routing protocol into MP-BGP.
* Redistribute connected interfaces and static routes into MP-BGP
* If possible, do not redistribute MP-BGP into PE-CE routing protocols. Default route advertisement is simpler.

## PE-Router Configuration

```
ip cef
!
ip bgp-community new-format
!
mpls ip
!
interface loopback 0
 ip address loopback-IP-address 255.255.255.255
!
interface POS1/0
 description core link
 mpls ip
!
router bgp AS-number
 neighbor remote-PE-loopback remote-as AS-number
 neighbor remote-PE-loopback update-source loopback 0
 !
 address-family vpnv4
  neighbor remote-PE-loopback activate
  neighbor remote-PE-loopback send-community both
```

## P-Router Configuration

```
ip cef
!
mpls ip
!
interface POS1/0
 description core link
 mpls ip
```

## Route Reflector Configuration

```
router bgp AS-number
 neighbor remote-PE-loopback remote-as AS-number
 neighbor remote-PE-loopback update-source loopback 0
 neighbor remote-PE-loopback route-reflector-client
 !
 address-family vpnv4
  neighbor remote-PE-loopback activate
  neighbor remote-PE-loopback send-community both
  neighbor remote-PE-loopback route-reflector-client
```

## VRF Configuration for a Simple VPN

```
ip vrf vrf-name
 rd AS:NN
 route-target both AS:NN
!
interface serial1/0
 ip vrf forwarding vrf-name
 ip address address mask
!
router bgp AS
 address-family ipv4 vrf vrf-name
  redistribute connected
```

## Static Routes

```
ip route vrf vrf-name addr mask [interface] [next-hop]
!
router bgp AS
 !
 address-family ipv4 vrf vrf-name
  redistribute static
  neighbor customer-IP remote-as customer-AS
```

## Running BGP with the Customer

```
router bgp AS
 address-family ipv4 vrf vrf-name
```

## Running RIP with the Customer

```
router rip
 version 2
 no auto-summary
 !
 address-family ipv4 vrf vrf-name
  network customer-IP-network
  redistribute bgp AS metric transparent
!
router bgp AS
 !
 address-family ipv4 vrf vrf-name
  redistribute rip
```

## Running OSPF with the Customer

```
router ospf process vrf vrf-name
 network address mask area ospf-area
 redistribute bgp AS subnets
!
router bgp AS
 !
 address-family ipv4 vrf vrf-name
  redistribute ospf process match internal external
```

## Running EIGRP with the Customer

```
router eigrp provider-EIGRP-AS
 !
 address-family ipv4 vrf vrf-name
  autonomous-system customer-EIGRP-AS
  network customer-IP-network
  no auto-summary
  redistribute bgp AS metric bw delay rel load mtu
!
router bgp AS
 address-family ipv4 vrf vrf-name
  redistribute eigrp customer-EIGRP-AS
```

## MPLS VPN Troubleshooting

```
ping vrf name ip address [size len] [repeat count]
trace vrf name ip address [ttl min max]
telnet address /vrf name [/source interface]
trace mpls ipv4 remote-PE-address/32

show ip vrf [detail|interfaces]
show ip protocol vrf name
show ip route vrf name
show ip cef vrf name

show ip bgp vpnv4 all summary
show ip bgp vpnv4 vrf name
show ip bgp vpnv4 vrf name prefix

show ip bgp vpnv4 rd rd-value
show ip bgp vpnv4 rd rd-value prefix
```

## MPLS VPN Resources

* [MPLS VPN articles](/kb/tag/MPLS/)
* [MPLS VPN tips & tricks](/tag/mpls-vpn/)
