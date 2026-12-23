---
date: 2016-12-21T07:39:00.000+01:00
tags: [ automation, labs, Ansible ]
title: Create Ansible Inventory File from Vagrant SSH Configuration
url: /2016/12/create-ansible-inventory-file-from/
---
While it's relatively easy to create an Ansible inventory file to support a [Vagrant-created virtual networking lab](/2016/12/network-automation-labs-with-ansible-in/), it's also utterly boring -- a perfect job for an automation script. I'm positive there are a zillion solutions out there, but I decided to reinvent the wheel and get a bit of Python hands-on practice.
<!--more-->
{{<note warn>}}
This article was written in December 2016. Vagrant, VirtualBox, VMware desktop virtualization, and the network device boxes have changed since then, so some details might no longer apply.
{{</note>}}

Vagrant-based labs running on top of VirtualBox use port mapping from host TCP ports in the range 2000 -- 2500 to SSH ports on managed virtual machines.

It's relatively easy to create an Ansible inventory that works in that environment: all you have to do is to specify **ansible_host** and **ansible_port** for every managed device, for example:

```
spine-1    ansible_host=127.0.0.1         ansible_port=2222
spine-2    ansible_host=127.0.0.1         ansible_port=2200
leaf-1     ansible_host=127.0.0.1         ansible_port=2201
leaf-2     ansible_host=127.0.0.1         ansible_port=2202
```

Extracting the information from the printout produced by **vagrant ssh-config** and copying the values into an Ansible inventory file is a perfect job for an automation script. You'll find [mine](https://github.com/ipspace/NetOpsWorkshop/tree/master/topologies) in the *topologies* directory of my [Network Automation Workshop](https://github.com/ipspace/NetOpsWorkshop) GitHub repository.

### Using Vagrant2Inventory

The Vagrant2Inventory script executes **vagrant ssh-config**, parses the printout, and prints an Ansible inventory file generated from that information to STDOUT. These command-line options are recognized by the script:

- `-a` (or `--address`): specify an IP address to use instead of 127.0.0.1. Use **-a 10.0.2.2** if you want to [access Vagrant VMs from within another VM in the VirtualBox environment](/2016/12/network-automation-labs-with-ansible-in/).
- `-s` (or `--skip`): skip hosts matching a regular expression. I use **-s nms** to remove my Ansible VM from the inventory file.
- `-u` (or `--username`): use an alternate username (default: vagrant)
- `-p` (or `--password`): use an alternate password (default: vagrant)
