---
kb_section: NTPSecurity
minimal_sidebar: true
pre_scroll: true
title: NTP Authentication
date: 2008-09-01 08:00:00+0200
---
NTP authentication allows NTP hosts to authenticate their *servers* and *peers*. It's not used to authenticate NTP clients; NTP servers don't care about the authenticity of their clients, as they never accept any information from them. The implementation of NTP authentication in Cisco IOS is a widely misunderstood topic. It's so poorly explained that many people believe it's been broken in Cisco IOS for years. Fortunately, that's not true; you just need to understand how it works.

## Technology Basics

NTP uses very simple authentication using cryptographic checksums. The secret used in calculating the checksum is indicated with a *key identifier* field in the NTP packet. Although each NTP host can have numerous keys, the *key identifier* numbering scheme has to match between the NTP peers.

{{<note update>}}
**2026-12-20:** A lot has changed in the NTP world since this article was written. [RFC 5905: Network Time Protocol Version 4](https://www.rfc-editor.org/info/rfc5905/) obsoleted NTPv3 specified in RFC 1305, and the NTP authentication is specified in [RFC 8573: Message Authentication Code for the Network Time Protocol](https://www.rfc-editor.org/info/rfc8573/).

Check what protocols your equipment supports before configuring NTP authentication.
{{</note>}}

## Configuring NTP Key Infrastructure

The first step in NTP authentication deployment is the design and deployment of the NTP keys (shared secrets). In a simple NTP design, you should use the same key on all routers, but if you've built a hierarchical NTP network (similar to our sample network), you might want to use multiple NTP keys, one for each level of hierarchy.

{{<note info>}}

**Design tip:** Multiple NTP keys are recommended if different departments or groups of engineers manage different levels in the network hierarchy. For example, you don't want to store the core NTP key in easily accessible remote site routers.

{{</note>}}

In the sample network, we'll use three NTP keys as described in Table 1.

{{<cc table>}}Table 1: NTP keys used in the sample network{{</cc>}}
| Key ID | Value | Usage |
| --- | --- | --- |
| 222 | CoreKey | Peering between the core routers |
| 333 | PrimaryKey | Time exchange between the core routers and the primary NTP server |
| 432 | RemoteKey | Remote sites |
{.fmtTable}

The NTP keys are configured with the **ntp authentication-key *number* md5 *password*** global configuration command. In the sample network, all three keys have to be configured on the core routers (see Listing 8), but only a single key has to be configured on the primary NTP server or the remote sites.

{{<cc>}}Listing 8: NTP keys on the C1 router{{</cc>}}
```
ntp authentication-key 222 md5 CoreKey
ntp authentication-key 333 md5 PrimaryKey
ntp authentication-key 432 md5 RemoteKey
```

{{<note>}}

The passwords specified in the **ntp authentication-key** command are encrypted with type-7 (reversible) encryption even when **no service password-encryption** is configured.

{{</note>}}

## Authenticating NTP Packets

If you want to sign packets sent from a router to its NTP servers or peers, you have to specify the key identifier to use for each server or peer, using the **ntp peer\|server *address* key *number*** global configuration command. When receiving a packet from a peer, the packet is accepted as long as the key identifier in the packet specifies a known password and the checksums match. IOS does not enforce the match between the inbound key identifier and the value configured with the **ntp peer key** configuration command.

{{<note warn>}}

If you don't specify the key identifier for NTP servers or peers, the packets sent to them will not be authenticated.

{{</note>}}

You don't have to specify the key identifiers used with the clients; IOS automatically selects the correct key. When responding to a client's packet, IOS will use the authentication key specified in the client's packet, assuming that the key identifier is configured on the router and the checksums match. If the key identifier is unknown or the checksums do not match (mismatch in configured passwords), the reply packet will not be authenticated.

{{<note warn>}}

IOS will not report any error if the incoming NTP packet has an invalid authentication key or if there's a mismatch between the packet's checksum and the computed checksum.

{{</note>}}

In the sample network, the NTP authentication key identifiers will be configured on all servers and peers. Listing 9 shows the relevant configuration on C1, and Listing 10 shows the equivalent configuration on a remote router.

{{<cc>}}Listing 9: NTP key usage on C1{{</cc>}}
```
ntp server 10.2.1.100 key 333
ntp peer 10.2.1.1 key 222
```

{{<cc>}}Listing 10: NTP key usage on Site-1{{</cc>}}
```
ntp authentication-key 432 md5 RemoteKey
ntp server 10.2.1.1 key 432
ntp server 10.2.1.1 source loopback 0
ntp peer 10.2.2.2 key 432
```

The authentication keys used in each NTP packet can be inspected with the **debug ntp authentication** printouts. This debugging command reports only the authentication key for each packet. It should be used in combination with the **debug ntp packet peer *address*** command to allow you to see the whole picture. For example, when *Site-1* sends an NTP packet to *C1*, the reply has the same authentication key, proving that the key identifier is configured on both routers and that both routers use the same password (see Listing 11)

{{<cc>}}Listing 11: NTP debugging on Site-1{{</cc>}}
```
Site-1#show debug
NTP:
  NTP packets debugging is on for peer address 10.2.1.1
  NTP authentication debugging is on
Site-1#
03:48:28: NTP: xmit packet to 10.2.1.1:
03:48:28:  leap 3, mode 3, version 3, stratum 0, ppoll 64
03:48:28:  rtdel 1CBC (112.244), rtdsp 11DC90 (17861.572), refid 0A020101 (10.2.1.1)
03:48:28:  ref CC21C26B.467A2AF8 (11:28:43.275 UTC Fri Jul 11 2008)
03:48:28:  org 00000000.00000000 (00:00:00.000 UTC Mon Jan 1 1900)
03:48:28:  rec 00000000.00000000 (00:00:00.000 UTC Mon Jan 1 1900)
03:48:28:  xmt CC21C2AA.3DD82F4A (11:29:46.241 UTC Fri Jul 11 2008)
03:48:28:  Authentication key 432
03:48:28: NTP: rcv packet from 10.2.1.1 to 10.0.1.4 on Loopback0:
03:48:28:  leap 0, mode 4, version 3, stratum 7, ppoll 64
03:48:28:  rtdel 0E72 (56.427), rtdsp 0240 (8.789), refid 0A020164 (10.2.1.100)
03:48:28:  ref CC21C250.DF8D07C7 (11:28:16.873 UTC Fri Jul 11 2008)
03:48:28:  org CC21C2AA.3DD82F4A (11:29:46.241 UTC Fri Jul 11 2008)
03:48:28:  rec CC21C2AA.445C0A79 (11:29:46.267 UTC Fri Jul 11 2008)
03:48:28:  xmt CC21C2AA.446A057B (11:29:46.267 UTC Fri Jul 11 2008)
03:48:28:  inp CC21C2AA.4C34B47B (11:29:46.297 UTC Fri Jul 11 2008)
03:48:28:  Authentication key 432
```

## Enabling NTP Authentication

After the NTP keys have been configured and associated with peers or servers, you have to enable NTP time-source authentication with the **ntp authenticate** global configuration command. You also have to specify the *trusted keys*: time information will be accepted only from sources sending packets successfully authenticated with one of the trusted keys.

{{<note warn>}}

Time information will also be accepted from an unauthenticated peer or server if the peer/server has no key identifier associated with it via the **ntp peer\|server key** global configuration command.

{{</note>}}

The trusted keys are configured with the **ntp trusted-key *identifier*** global configuration command. You can specify multiple trusted keys. For example, the core routers in the sample network have two trusted keys: the key used by the primary NTP server, and the key used for the core router peerings (see Listing 12)

{{<cc>}}Listing 12: NTP authentication configured on C1{{</cc>}}
```
ntp authenticate
ntp trusted-key 222
ntp trusted-key 333
```
