---
kb_section: BFD
minimal_sidebar: true
pre_scroll: true
title: Summary
date: 2008-11-07 07:17:00+0100
---
In this article, you've seen how the introduction of Bidirectional Forwarding Detection (BFD) can significantly reduce network convergence time in environments that don't provide fast link or node failure detection.

BFD enables you to detect hop-by-hop Layer 3 failures in milliseconds without having to fine-tune routing protocol *hello* timers. The only changes required in the router configuration are the configuration of per-interface BFD parameters with the **bfd interval** configuration command and the enabling of BFD functionality in the routing protocols with the **bfd all-interfaces** router configuration command (or a protocol-specific configuration command, if you want to configure BFD only on particular interfaces).

## Get Hands-On Experience

Practice BFD configuration in these free lab exercises. They use [_netlab_](https://netlab.tools/) to build the lab topologies, and you can run them on your own lab infrastructure or in your browser using GitHub Codespaces:

* [Use BGP Timers and BFD to Speed Up BGP Convergence](https://bgplabs.net/basic/7-bfd/) ([BGP labs](https://bgplabs.net/))
* [Use BFD to Speed Up IS-IS Failure Detection](https://isis.bgplabs.net/feature/8-bfd/) ([IS-IS labs](https://isis.bgplabs.net/))

You'll find more BFD-related blog posts on the [BFD landing page](/tag/bfd/).
