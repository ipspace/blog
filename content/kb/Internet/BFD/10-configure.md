---
kb_section: BFD
minimal_sidebar: true
pre_scroll: true
title: Using BFD in Cisco IOS
date: 2008-11-07 07:17:00+0100
---
All modern routing protocols (OSPF, IS-IS, EIGRP and BGP), as well as Hot Standby Router Protocol (HSRP), work with BFD. Some platforms can also use BFD to track the status of static routes.

{{<note update>}}
2026-12-19: BFD has matured. Most major networking vendors support BFD on most of their platforms.
{{</note>}}

Configuring BFD on Cisco IOS is a two-step process:

1. Configure BFD timers on the interfaces on which you want to use BFD.
2. Configure routing protocols to use BFD.

## Configuring BFD

BFD timers are configured with the **bfd interval *send-timer* min_rx *receive-timer* multiplier *number*** interface configuration command. The *send-timer* specifies the frequency of BFD packets originated by the router, the *receive-timer* the minimum interval between packets accepted from BFD peers. (BFD adjacency will not form if the *send-timer* on one peer is lower than the *receive-timer* on another peer.) The multiplier *number* is the number of BFD packets that can be lost before the BFD peer is declared "down."

If you want to use the BFD echo mode, you should configure **bfd slow-timers** to specify the interval at which the control packets are sent and **bfd echo** on the interface to enable BFD echo mode.

Listing 1 shows a typical BFD configuration with BFD echo mode.

{{<cc>}}Listing 1: Typical BFD configuration{{</cc>}}
```
bfd slow-timers 3000
!
interface FastEthernet0/0
 bfd interval 100 min_rx 100 multiplier 3
 bfd echo
```

## Configuring Interior Routing Protocols

After you've configured BFD on individual interfaces, you have to tell the routing protocols to use it. In most cases, there's no good reason that the routing protocols would *not* use BFD whenever possible; the only command you have to use in these scenarios is the **bfd all-interfaces** router configuration command. For example, to tell OSPF to use BFD as configured in Listing 1, use the OSPF configuration in Listing 2.

{{<cc>}}Listing 2: OSPF uses BFD on all interfaces{{</cc>}}
```
router ospf 1
 network 0.0.0.0 255.255.255.255 area 0
 bfd all-interfaces
```

If you want to be more specific, you could enable BFD on individual interfaces with the specific command for that particular routing protocol (for OSPF, use the **ip ospf bfd** interface configuration command), as shown in Listing 3.

{{<cc>}}Listing 3: OSPF uses BFD on Fast Ethernet interface only{{</cc>}}
```
interface FastEthernet0/0
 ip address 10.0.0.5 255.255.255.0
 ip ospf bfd
 bfd interval 100 min_rx 100 multiplier 3
```

You could also enable BFD on all interfaces with the **bfd all-interfaces** router configuration command, and disable it on specific interfaces. (OSPF uses the **ip ospf bfd disable** interface configuration command.)

{{<note>}}
You'd disable BFD on an interface only if the interface is flaky but you want to retain routing adjacency across short failures. This shouldn't be necessary in most well-designed networks.
{{</note>}}

## Using BFD with BGP

BGP can use BFD to detect failure of directly connected neighbors. eBGP or iBGP neighbor failure is detected as long as the neighbor resides on a directly connected subnet. The per-neighbor loss detection is configured with the **neighbor fall-over bfd** router configuration command. The configuration in Listing 4 uses BFD to detect failures of two BGP neighbors. One is directly connected (even though it uses an iBGP session); the other uses the more common loopback-to-loopback iBGP session.

{{<cc>}}Listing 4: Using BFD with BGP{{</cc>}}
```
interface FastEthernet0/0
 ip address 10.0.0.5 255.255.255.0
 bfd interval 100 min_rx 100 multiplier 3
!
router bgp 65000
 no synchronization
 bgp log-neighbor-changes
 neighbor 10.0.0.6 remote-as 65000
 neighbor 10.0.0.6 fall-over bfd
 neighbor 172.16.0.12 remote-as 65000
 neighbor 172.16.0.12 update-source Loopback0
 neighbor 172.16.0.12 fall-over bfd
 no auto-summary
```

When the router succeeds in establishing a BGP session with a neighbor configured with BFD failure detection, it tries to register the neighbor's IP address with BFD. Directly connected neighbors are accepted by BFD. Destinations of multihop BGP sessions are obviously rejected (BFD for multihop paths is not yet supported by Cisco IOS), resulting in a *syslog* message, as shown in Listing 5.

{{<cc>}}Listing 5: BFD does not work for multihop BGP neighbors{{</cc>}}
```
%BGP-4-BFD_NOT_ONEHOP: BFD is supported for single hop neighbors. 172.16.0.12 is not single hop neighbor
%BGP-5-ADJCHANGE: neighbor 172.16.0.12 Up
```
