---
title: "Registered Ansible Variables and Conditional Task Execution"
date: 2017-02-06 08:00:00+0100
tags: [ automation, Ansible ]
---
One of the first Ansible playbooks I used in the [Ansible for Networking Engineers webinar](https://www.ipspace.net/Ansible_for_Networking_Engineers) was exceedingly simple:

- Execute **show arp** using **raw** module on IOS devices
- Execute **show ip arp** (again using **raw** module) on NX-OS devices
- Register results into **show** variable in both tasks
- Display the results
<!--more-->
{{<note warn>}}
This article was written in January 2017 for Ansible release 2.2. You'd use the **network_cli** connection and the **ios_command**/**nxos_command** modules (or the **cli_command** module) to execute commands on network devices with recent Ansible releases, and the details of how Ansible handles registered variables of skipped tasks might have changed since then.

Also, the proper solution would be to use a Jinja2 expression (or **set_fact**) to figure out which command to execute.
{{</note>}}

```
---
- hosts: all
  gather_facts: no
  tasks:
  - raw: "show arp"
    register: show
    when: "'ios' in group_names"
  - raw: "show ip arp"
    register: show
    when: "'nxos' in group_names"
  - debug: var=show.stdout_lines
```

I was using this (again, exceedingly simple) inventory file (you can [view both files online](https://github.com/ipspace/NetOpsWorkshop/tree/014973a835674407f0ad295c2a98ce199d1b878b/Ansible/Simple)):

```
[ios]
r1.lab.local
[nxos]
s1.lab.local
[all:vars]
ansible_user=cisco
ansible_ssh_pass=cisco
```

What could possibly go wrong? Well, this wasn't what I expected:

```
…
ok: [r1.lab.local] => {
    "show.stdout_lines": "VARIABLE IS NOT DEFINED!"
}
```

Ansible obviously stores the results of task execution into the variable specified with the **register** parameter *even when the task is not executed*. In that case, the variable gets an *undefined* value.

In my playbook, the NXOS-specific task that is *not* executed after the IOS-specific task nonetheless undefines the value of the **show** variable.

A while later I got a creative idea: let's use blocks. As the whole block is conditionally executed, individual tasks might not clobber the registered variables.

```
---
- hosts: all
  gather_facts: no
  tasks:
  - block:
    - raw: "show arp"
      register: show
    when: "'ios' in group_names"
  - block:
    - raw: "show ip arp"
      register: show
    when: "'nxos' in group_names"
  - debug: var=show.stdout_lines
```

No change in behavior. It looks like Ansible blocks aren't implemented as proper blocks in most programming languages.

The only solution I found (so far) is to use two registered variables and then display one or the other based on which one is defined. Conditional dynamic includes might work, but then I'd end up with three YAML files instead of one.

I could use two **debug** tasks with **when** conditions but decided to go for **default** filter:

```
---
- hosts: all
  gather_facts: no
  tasks:
  - raw: "show arp"
    register: show_ios
    when: "'ios' in group_names"
  - raw: "show ip arp"
    register: show_nxos
    when: "'nxos' in group_names"
  - debug:
      var: |
        show_ios.stdout_lines|
          default(show_nxos.stdout_lines)
```
