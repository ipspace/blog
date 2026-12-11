---
bgp-config_tag: automation
date: 2019-03-26 08:20:00+01:00
series: bgp-config
series_title: Create Network Diagram from BGP Data in Nornir
tags: [ BGP ]
title: 'Automation Solution: Create Network Diagram from BGP Data in Nornir'
url: /2019/03/automation-solution-create-network/
---
Chris Crook decided to work on a pretty typical problem for his second hands-on assignment in the [Building Network Automation Solutions](https://www.ipspace.net/Building_Network_Automation_Solutions) online course: create a network diagram from adjacency data.

He decided to rely on BGP adjacencies (I would usually use LLDP) and added an interesting twist: instead of Ansible he used [Nornir](https://github.com/nornir-automation/nornir) with NAPALM.
<!--more-->
We would usually generate network diagrams with Graphviz, but Chris found a [JavaScript library](https://viz-js.com/) that takes graph description in DOT format and displays it dynamically in a web page. Pure awesomeness ;)

You can [view his solution on GitHub](https://github.com/ctopher78/network-automation-course/tree/master/Homework2) (I like how clean his [Python code](https://github.com/ctopher78/network-automation-course/blob/master/Homework2/render_bgp_topology.py) looks) and learn more about Nornir straight from its author: [David Barroso](https://www.ipspace.net/Building_Network_Automation_Solutions#DB18) did a [deep dive into Nornir](https://my.ipspace.net/bin/list?id=NetAutSol&module=9#NORNIR) during the Autumn 2018 automation course.
