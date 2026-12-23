---
date: 2017-02-14T09:02:00.000+01:00
tags: [ automation, Ansible ]
title: Use Ansible to Execute a Single Command on All Routers
url: /2017/02/use-ansible-to-execute-single-command/
---
I was using Ansible playbooks to configure Cisco IOS routers running in VIRL and wanted to extract the router configurations before stopping the simulation.

{{<note info>}}
You can [download the playbooks](https://github.com/ipspace/MPLS-infrastructure) from my GitHub repository.
{{</note>}}
<!--more-->
Unfortunately, VIRL extracts startup configurations, not running ones, so I'd have to log into each router and execute **write memory** (the command youngsters know as **copy running startup**). Making it worse, my lab had six routers. Yes, I know, I have first-world problems.

Fortunately, I was using Ansible and had the inventory file describing all the routers, so it should be relatively easy to execute **write memory** on all of them with the **raw** module, but my default Ansible connection plugin was **local** to make networking modules work correctly.

{{<note update>}}
**Update 2017-02-14:** As Nikolay pointed out in the comments, I might be able to use the **ios_command** module.

**Update 2026-12-23:** You would usually use the `network_cli` Ansible connection with network devices, and the `device_command` module to execute commands on them.
{{</note>}}

Here's the workaround that worked for me: specify the connection plugin to use with the **-c** command-line option:

``` code
ansible all -i hosts -m raw -c paramiko -a "write mem"
```

And here's another gotcha: the **-c** command-line option supersedes the **transport** option in *ansible.cfg* but not the **ansible_connection** variable specified on a host or a group of hosts in the inventory file, so make sure you specify the default connection method in the right place.

### Want to Do Something Similar?

It's amazing how many small problems you can solve once you have an infrastructure like Ansible in place. To learn more about using Ansible for network automation, watch the [Ansible for Networking Engineers](https://www.ipspace.net/Ansible_for_Networking_Engineers) webinar.
