---
date: 2017-10-26T08:50:00.000+02:00
tags: [ automation, training, Ansible ]
title: Create Network Diagram from LLDP Neighbor Information
url: /2017/10/create-network-diagram-from-lldp/
---
One of the [sample Ansible playbooks](https://github.com/ipspace/ansible-examples) I published to help the attendees of my [Building Network Automation Solutions](https://www.ipspace.net/Building_Network_Automation_Solutions) course get started [collects LLDP neighbor information](https://github.com/ipspace/ansible-examples/tree/master/LLDP-to-Graph) on all managed devices and converts that information into a network diagram.

Here's the graph I got from it when I ran it on my 6-node OSPF network (the *Inter-AS* VIRL topology from [this repository](https://github.com/ipspace/VIRL/blob/master/Inter-AS.virl)). Please note I spent zero time tweaking the graph description (it shows).
<!--more-->
{{<figure src="/2017/10/s1600-network.png">}}

If you need a detailed explanation of how that playbook works, you'll find it [here](https://my.ipspace.net/bin/list?id=AnsibleOC#SAMPLES).

### Recent Updates

I recently updated the playbook to work with Ansible 2.4 and the latest version of NAPALM and napalm-ansible (which changed the names of NAPALM-gathered device facts -- really useful).

The playbook also supports either short names (*rtr*) or FQDNs (*rtr.example.com*) and interface names used by the network devices (*GigabitEthernet0/1*) or shortened ones (*Gi0/1*).

{{<note warn>}}Trust Cisco to mess up your automation: Cisco IOS uses shortened interface names (Gi0/1) in LLDP advertisements while most everyone else uses the actual interface names used on the device.{{</note>}}