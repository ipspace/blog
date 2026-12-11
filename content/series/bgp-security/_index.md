---
title: BGP Security
description: "BGP security: Internet routing security and RPKI, route hijacks and leaks, routing policy safeguards, and protecting BGP sessions."
sidebar_box: skip
layout: custom
tags: [ BGP, security ]
bgp_tag: tech_series
series_weight: 550
---
BGP was designed in an era when everyone trusted everyone else. Unfortunately, that didn't last long. The Internet was severely hampered by fat-finger incidents several times, and bad actors started exploiting the implicit web of trust between the players.

To counter those threats, Internet Service Providers should question everything they receive from their neighbors and use information like Internet routing registries and RPKI certificates to validate it. One should also ensure their BGP sessions are secured, as BGP session establishment can be used to trigger remote denial-of-service attacks on some platforms.

### Internet Routing Security and RPKI

Can we make the global Internet routing more secure, and why is it taking so long?

{{<series-listing tag="rpki" year="sure">}}

### Hijacks, Route Leaks, and Other Incidents

A careless (or malicious) network operator can disrupt the global Internet. A few examples and the classification of BGP route leaks:

{{<series-listing tag="incidents" year="sure">}}

### Routing Policy Safeguards

The fundamentals described in [RFC 7454](https://www.rfc-editor.org/info/rfc7454/) (BGP Operations and Security) never changed: filter what you accept from your neighbors, limit the number of prefixes they can send you, and use sane defaults on EBGP sessions:

{{<series-listing tag="policy" year="sure">}}

### Protecting BGP Sessions

BGP runs over TCP, and you should protect those TCP sessions with TTL security (GTSM), TCP-AO, and by rejecting sessions from unknown sources:

{{<series-listing tag="session" year="sure">}}

### Implementation Details

BGP implementations don't always behave the way the documentation (or the RFCs) say they should. For example, some implementations report connection states from an obsolete RFC in their printouts.

{{<series-listing tag="quirks" year="sure">}}

### Hands-on

Want to practice what you've read? These lab exercises cover BGP session protection, routing policy safeguards, and route leaks:

{{<series-listing tag="labs" year="sure">}}

{{<series-listing notag="sure" title="Posts I Forgot to Classify">}}
