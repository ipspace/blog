---
bgp-quirks_tag: ios
date: 2009-05-18 06:27:00.001000+02:00
series: bgp-quirks
tags: [ BGP ]
title: 'BGP Basics: BGP Communities Propagation'
url: /2009/05/bgp-basics-bgp-communities-propagation/
---
I've got this question from Pete:

> Which community will be sent if only \"neighbor {ip-address} send-community\" is configured?

Quick answer: only the standard BGP communities are propagated.
<!--more-->
### More Details

The **neighbor send-community** enables the community propagation. Without this option, no BGP communities will be sent to the BGP neighbor, even if they are attached to entries in the local BGP table. After the **neighbor send-community** has been configured, the router will start propagating the communities attached to BGP entries in its BGP table to the neighbor.

BGP has two community attributes: the *standard* BGP communities (defined in [RFC 1997](https://tools.ietf.org/html/rfc1997)) and *extended* BGP communities (defined in [RFC 4360](https://tools.ietf.org/html/rfc4360)). You can control which communities are sent to a BGP neighbor with the (very obvious) **standard**, **extended** or **both** options of the **neighbor send-community** router configuration command. If you use **neighbor send-community** with no extra options, only the standard BGP communities are propagated to preserve backward compatibility.
