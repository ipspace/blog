---
bgp-read_tag: learn
date: 2010-03-05 07:20:00.001000+01:00
series: bgp-read
tags: [ IPv6, BGP ]
title: This Is How You Design a Useful Protocol
url: /2010/03/this-is-how-you-design-useful-protocol/
---
A post in the [My CCIE Training Guide](https://cciep3.blogspot.com/) pointed me to the [GoogleTechTalk given by Yakov Rekhter](https://www.youtube.com/watch?v=HAOVNYSnL7k&feature=player_embedded) (one of the fathers of BGP) in 2007. You should watch the whole video (it helps you understand numerous BGP implementation choices), but its most important message is undoubtedly the *Design by Pragmatism* approach:
<!--more-->
- They had a simple, manageable problem (get from a spanning-tree Internet topology to a mesh topology).
- They did not want to solve all potential future problems; they left that marvelous task to IDRP (which still got nowhere the last time I've looked).
- They started with simple specifications (three napkins), had two interoperable implementations in a few months, and wrote the RFC after BGP was already in production use.
- They rolled it out, learnt from its shortcomings and fixed it.
- They gradually made it easily extensible: TLV encoding, optional attributes, capabilities negotiations. This approach made it possible to carry additional address families in BGP and use it for applications like MPLS VPN and VPLS.

One could only hope that the IPv6 architects had used the same approach ... but as Yakov said in his talk, that's "water under the bridge".
