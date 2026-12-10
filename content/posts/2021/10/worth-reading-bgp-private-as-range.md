---
title: "Must Read: BGP Private AS Range"
series_title: "BGP Private AS Range"
date: 2021-10-09 06:55:00
tags: [ BGP ]
series: bgp-read
bgp-read_tag: design
---
We all know that you have to use an AS number between 64512 and 65535 for private BGP autonomous systems, right? Well, we're all wrong -- the high end of the range is 65534, and Chris Parker
[wrote a nice blog post explaining the reasons behind that change](https://www.networkfuntimes.com/why-is-65535-not-part-of-the-private-autonomous-system-range/).
