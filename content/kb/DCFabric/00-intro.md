---
index: true
index_title: "Data Center Fabric Architectures"
kb_section: DCFabric
minimal_sidebar: true
title: "Data Center Fabric Architectures"
toc_title: Introduction
kb_tag: dc
url: /kb/DCFabric/
---
The *Data Center Fabric* term is as meaningless as *switching* or *cloud* -- every major networking vendor is announcing or selling data center fabric solution and no two vendors have something remotely similar in mind. Even worse, all fabric architectures announced so far are proprietary.
<!--more-->
To choose the best solution for your data center, you must look beyond white papers and [marketectures](https://en.wikipedia.org/wiki/Marketecture), and figure out what’s really going on behind the scenes. The in-depth understanding of how different fabric architectures work will help you identify their benefits, drawbacks, and potential pitfalls.

This article describes five classes of fabric architectures based on how they use the [*management*, *control*, and *data (forwarding)* planes](/2013/08/management-control-and-data-planes-in/). Throughout the article we’ll use the generic term [switch](/2011/02/how-did-we-ever-get-into-this-switching/) to describe a forwarding device that can forward either Ethernet frames (layer 2 switch) or IP datagrams (layer 3 switch).

{{<note>}}
Fabric architectures are analyzed based on behavior *between physical devices*. Every chassis switch usually has a single active control plane and multiple data planes (one per linecard), making it an in-chassis *Borg* architecture. Regardless of the in-chassis implementation details, a fabric architecture should be categorized as *Borg* architecture only when a single control plane entity controls data planes in multiple physical devices.
{{</note>}}
