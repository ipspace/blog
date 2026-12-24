---
date: 2017-06-29T07:14:00.000+02:00
tags: [ automation, Ansible ]
title: How Do I Start Automating Network Device Configurations in an Existing Network?
url: /2017/06/how-do-i-start-automating-network/
---
I get a "*how do I get started with network automation"* question every other week, and when I wrote a lengthy reply to one about configuration templating of an existing snowflake network on the networktocode Slack channel, I decided it's time to turn my replies into a blog post.
<!--more-->
**Go for easy wins**. Periodically store configurations in a source control repository. Use RANCID, Oxidized, or something as simple as my [Configuration-to-Git Ansible playbooks](https://github.com/ipspace/ansible-examples/tree/master/Config-to-Git).

**Start small**. Abstract common variables in a data model, and use templates to build simple things (NTP servers, syslog servers, DNS servers, VTY lines...).

**Check the proposed changes.** Use Ansible **\--check-mode** to identify the changes your templates would make to the network devices before deploying them. Collect those changes into a change report, get it approved, and then re-run the same playbook without *check* mode.

{{<note info>}}It's a bit tricky to collect those changes when running Ansible in *check* mode until you figure out how the **check_mode** parameter works (hat tip to David Barroso and his [awesome NAPALM presentation](https://my.ipspace.net/bin/list?id=Ansible#NAPALM)). [Here's an example](https://github.com/ipspace/MPLS-infrastructure) till I find time to write a proper blog post.{{</note>}}

**Start compliance reports**. Checking your templated configurations against actual device configurations is a great way to ensure nothing bad happened to the device configurations.

**Grow one configuration object at a time.** After fixing the common configuration snippets, continue with more challenging concepts like routing protocols or VLANs. Yet again, you might find my [MPLS deployment](https://github.com/ipspace/MPLS-infrastructure) or [VLAN services](https://github.com/ipspace/VLAN-service) playbooks useful. They're both pretty complex -- I spent hours explaining the VLAN services solution in the [Building Network Automation Solutions online course](https://www.ipspace.net/Building_Network_Automation_Solutions).

**Add the snowflakes.** After a while, when you manage most things with Ansible, use the brownfield trick from David Barroso to include device-specific configurations ([source code on GitHub](https://github.com/dravetech/napalm-ansible-tutorial/tree/master/ansible); videos are part of the [Ansible for Networking Engineers webinar](https://www.ipspace.net/Ansible_for_Networking_Engineers)).

That should bring you to the stage where you control the whole configuration with an automation script, but have unstructured per-device exceptions. Next step: figure out what those exceptions are, why you made them in the first place, and **abstract the snowflakes** (per-user, per-service, per-site, per-whatever). I [wrote about that challenge](/2016/07/automate-exceptions/) almost exactly a year ago.
