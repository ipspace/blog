---
date: 2017-09-27T09:19:00.000+02:00
tags: [ automation, Ansible ]
title: Collect SSH Keys with Ansible
url: /2017/09/collect-ssh-keys-with-ansible/
---
Here's a common scenario I'm encountering on Ansible-related forums:

Q: I cannot connect to network devices with my Ansible network modules. I keep getting these weird error messages...

Me: Are you sure you have the device SSH keys in **known_hosts** file?

Q: How did you know?
<!--more-->
Me: Been there, done that...

{{<note info>}}I'm describing the challenge and the potential solutions in more detail in the [Ansible Networking Modules](https://my.ipspace.net/bin/list?id=Ansible#NET_CMD) part of the [Ansible for Networking Engineers](https://www.ipspace.net/Ansible_for_Networking_Engineers) webinar and [online course](https://www.ipspace.net/Building_Network_Automation_Solutions).{{</note>}}

In my case, the situation got really annoying because I'm using Cisco IOS devices running in VIRL to test my Ansible scripts, and there's absolutely no way to retain the router SSH keys across device or VIRL reloads.

Finally, I found an [Ansible playbook](https://everythingshouldbevirtual.com/ansible-ssh-known-host-keys) that used **ssh-keyscan** to collect SSH keys. It was easy to adapt it to [collect keys from managed devices and store them in the **known_hosts** file on your Ansible host](https://github.com/ipspace/NetOpsWorkshop/tree/master/tools/ssh-keys).

In case you're wondering how that playbook works, I described it in detail in the [Sample Ansible Playbooks](https://my.ipspace.net/bin/list?id=AnsibleOC#SAMPLES) section of [Ansible for Networking Engineers](https://www.ipspace.net/Ansible_for_Networking_Engineers) online course.

{{<note warn>}}
The rest of this blog post is an article I wrote in February 2017. VIRL has been replaced with CML, and recent Ansible releases use the **network_cli** connection with network devices, so some details might no longer apply.
{{</note>}}

One of the annoyances of running ephemeral virtual labs where you recreate the devices every time you start the lab (I'm looking at you, VIRL) is the ever-changing SSH keys. Vagrant neatly solves that problem; here are a few tricks if you're using some other staging infrastructure.

{{<note info>}}
I can't tell you how annoyed I am that we cannot get Vagrant boxes for Cisco's network operating systems like we can for Arista, Juniper and Cumulus. While I like VIRL, it's so much easier to set things up with Vagrant once you get used to the vagaries of VirtualBox and Vagrantfile.
{{</note>}}

### Create SSH Keys on Reload

One of the major nuisances of running a virtual copy of Cisco IOS in VIRL is the lack of persistent storage of SSH keys (I am positive they are permanently stored in the CSR 1000V disk image). The SSH keys are not stored in the router configuration, and as the only information that's retained across VIRL simulations is the router configuration, the routers usually get started with no SSH keys.

Here's an EEM applet that solves that problem:

```
event manager applet ssh-keys
 event syslog occurs 1 pattern "%SYS-5-RESTART: System restarted"
 action 1.0 cli command "enable"
 action 2.0 cli command "configure terminal"
 action 3.0 cli command "crypto key generate rsa modulus 1024"
```

However, devices getting new keys after every reboot make the ssh clients using default settings extremely unhappy.

### Ignore SSH Keys

Add `StrictHostKeyChecking=no` to `~/.ssh/config` or `/etc/ssh/ssh_config` to stop the SSH client from complaining about ever-changing SSH keys on your network devices.

### Collect SSH Keys from the Devices

Use this Ansible playbook (based on a [blog post by Larry Smith](https://everythingshouldbevirtual.com/ansible-ssh-known-host-keys), latest version [here](https://github.com/ipspace/NetOpsWorkshop/tree/master/tools/ssh-keys)) to collect SSH keys from devices listed in your inventory file and store them in `~/.ssh/known_hosts`:

```
- name: Get SSH keys
  hosts: all
  gather_facts: no
  connection: local
  vars:
    - known_hosts: "~/.ssh/known_hosts"
  tasks:
    - name: scan and register
      command: "ssh-keyscan {{ansible_host|default(inventory_hostname)}}"
      register: "host_keys"
      changed_when: false
    - file: path={{known_hosts}} state=touch
      run_once: true
    - blockinfile:
        dest: "{{known_hosts}}"
        marker: "# {mark} This part managed by Ansible"
        block: |
          {% for h in groups['all'] if hostvars[h].host_keys is defined %}
          {{ hostvars[h].host_keys.stdout }}
          {% endfor %}
      run_once: true
```
