---
bgp-config_tag: policy
date: 2010-04-22 15:09:00+02:00
series: bgp-config
tags: [ BGP ]
title: Editing AS-Path Access Lists
url: /2010/04/editing-as-path-access-lists/
---
Jerry sent me an interesting question:

> I was wondering if there's a way to modify an as-path access-list much like we do with regular access lists, simply by adding/ removing lines according to their sequence numbers.

I'm not aware of any such mechanism in Cisco IOS (but then maybe I'm missing something), but his question made me wonder: if you're maintaining large AS-path access lists, do you edit them on the router (I guess not) or off-line (on a NMS platform) and download them when they need to be changed?
