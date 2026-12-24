---
date: 2017-12-13T09:01:00.000+01:00
tags: [ automation, Ansible ]
title: Create IP Multicast Tree Graphs from Operational Data
url: /2017/12/create-ip-multicast-tree-graphs-from/
---
A while ago I created an Ansible playbook that [creates network diagrams from LLDP information](/2017/10/create-network-diagram-from-lldp/). [Ben Roberts](https://www.linkedin.com/in/benrobertsuk/), a student in my [Building Network Automation Solutions](https://www.ipspace.net/Building_Network_Automation_Solutions) online course used those ideas to create an awesome solution: he's graphing multicast trees.

Here's how he described [his solution](https://github.com/optiz0r/ansible-multicast-graph):
<!--more-->
{{<long-quote>}}
Wrote an Ansible playbook that creates a visual representation of the shared and source-specific PIM trees and IGMP snooping for a single multicast group across a chunk of the network.

Data is scraped from switches using ntc_show_command and some custom textfsm scripts. Ansible does the scraping of data and writes out intermediate YAML files per host, then compiles them all into a single document. Then it generates a dot file using a Jinja2 template, in which I'm abusing filters to do all the business logic in Python.

{{<figure src="/2017/12/s1600-multicast_map.png">}}

Now when an $end_user complains that they're having problems with a particular group, we can kick off this job (which takes a couple mins to fetch all the data, and then a few seconds to graph it) to work out where the flow is coming from and being subscribed to ;)
{{</long-quote>}}

{{<note update>}}The source code for Ben's solution is in his [GitHub repository](https://github.com/optiz0r/ansible-multicast-graph).{{</note>}}

I've seen plenty of network management systems that can draw network diagrams; there might be some that can draw what a particular VLAN looks like, but I've never seen something that could do it for a multicast tree -- another proof of how useful read-only automation can be in your network.

Want to learn how to do something similarly cool? Join the [Building Network Automation Solutions](https://www.ipspace.net/Building_Network_Automation_Solutions) online course!
