---
kb_section: MPLS
minimal_sidebar: true
pre_scroll: true
no_bottom: true
title: MPLS Traffic Engineering (Basic) Cheat Sheet
url: /kb/tag/MPLS/MPLS_TE_Cheat_Sheet/
date: "2009-01-31 07:00:00"
tags: [ MPLS, traffic engineering ]
---
A quick reference of MPLS Traffic Engineering terminology, standards, and basic Cisco IOS configuration.
<!--more-->
{{<note migrated>}}
Ivan Pepelnjak wrote this cheat sheet in January 2009; NIL Data Communications published it as a PDF document. We converted the original Word document into a web page in December 2026.
{{</note>}}

## Reference Diagram

{{<figure src="/kb/tag/MPLS/MPLS_TE_Cheat_Sheet.png">}}

## Terminology

TE tunnel
:   A unidirectional Label Switched Path (LSP) across an MPLS network

RSVP
:   Resource Reservation Protocol; the protocol used to establish MPLS TE tunnels

RSVP-TE
:   RSVP extensions for MPLS TE (RFC 3209)

CR-LDP
:   Constraint-based LSP setup using LDP (RFC 3212)

CBR
:   Constraint-based routing

Head-end
:   The router initiating an MPLS TE tunnel

Tail-end
:   The router on which an MPLS TE tunnel terminates

## Standards

| RFC                                                       | Title                                            |
|-----------------------------------------------------------|--------------------------------------------------|
| [RFC 2702](https://datatracker.ietf.org/doc/html/rfc2702) | Requirements for Traffic Engineering Over MPLS   |
| [RFC 4105](https://datatracker.ietf.org/doc/html/rfc4105) | Requirements for Inter-Area MPLS TE              |
| [RFC 3209](https://datatracker.ietf.org/doc/html/rfc3209) | RSVP extensions for MPLS TE                      |
| [RFC 3212](https://datatracker.ietf.org/doc/html/rfc3212) | Constraint-Based LSP Setup using LDP             |
| [RFC 3630](https://datatracker.ietf.org/doc/html/rfc3630) | Traffic Engineering extensions to OSPF version 2 |
| [RFC 5329](https://datatracker.ietf.org/doc/html/rfc5329) | Traffic Engineering extensions to OSPF version 3 |
| [RFC 5305](https://datatracker.ietf.org/doc/html/rfc5305) | IS-IS Extensions for Traffic Engineering         |
| [RFC 4090](https://datatracker.ietf.org/doc/html/rfc4090) | Fast Reroute extensions to MPLS-TE               |
{.fmtTable}

## Common and Interface Configuration

```
ip cef
!
mpls traffic-eng tunnels
!
interface POS1/0
 description core link with MPLS TE
 bandwidth actual-interface-bandwidth
 ip rsvp bandwidth MPLS-TE-reservable-bandwidth
 mpls traffic-eng tunnels
```

Use **ip rsvp bandwidth percent *number*** if available.

## Head-End Tunnel Configuration

```
interface Tunnel0
 ip unnumbered Loopback0
 tunnel destination remote-router-MPLS-TE-ID
 tunnel mode mpls traffic-eng
 tunnel mpls traffic-eng autoroute announce
 tunnel mpls traffic-eng bandwidth requested-path-BW
 tunnel mpls traffic-eng path-option 1 dynamic
 tunnel mpls traffic-eng priority 7 7 (1)
 mpls ip (2)
```

1. Tunnel priority is optional
2. LDP over MPLS TE tunnels is needed to establish end-to-end LSP if the tunnel terminates on a P-router.

## Tail-End Configuration

```
mpls ldp discovery targeted-hello accept [ACL]
```

Required when running LDP over MPLS TE tunnel

## Explicit Path with Dynamic Backup

```
interface Tunnel0
 ip unnumbered Loopback0
 tunnel destination remote-router-MPLS-TE-ID
 tunnel mode mpls traffic-eng
 tunnel mpls traffic-eng autoroute announce
 tunnel mpls traffic-eng requested-path-BW
 tunnel mpls traffic-eng path-opt 1 explicit name PE-C
 tunnel mpls traffic-eng path-opt 2 dynamic
!
ip explicit-path name PE-C enable
 next-address P1-MPLS-TE-RID
 next-address P2-MPLS-TE-RID
 next-address P3-MPLS-TE-RID
```

## OSPF Configuration

```
interface Loopback0
 ip address IP-address 255.255.255.255
 ip ospf 1 area MPLS-TE-area
!
router ospf 1
 log-adjacency-changes
 mpls traffic-eng router-id Loopback0
 mpls traffic-eng area MPLS-TE-area
```

## IS-IS Configuration

```
interface Loopback0
 ip address IP-address 255.255.255.255
 ip router isis
!
router isis
 net NSAP
 metric-style wide
 log-adjacency-changes
 mpls traffic-eng router-id Loopback0
 mpls traffic-eng level-1 | level-2
```

## MPLS TE Resources

* [MPLS TE articles](/kb/tag/MPLS/)
* [MPLS TE tips & tricks](/tag/traffic-engineering/)
