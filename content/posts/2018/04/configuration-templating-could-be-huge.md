---
date: 2018-04-24T08:40:00.000+02:00
tags: [ automation, Ansible ]
title: Configuration Templating Could Be a Huge Win
url: /2018/04/configuration-templating-could-be-huge/
---
The network automation evangelists love to tell you that automation is more than just device configuration management. They're absolutely right... but it's nonetheless amazing how much good you could do with simple tools solving simple problems.

Here's what I got from [Nicky Davey](https://www.linkedin.com/in/nicholas-davey-27487a17/):
<!--more-->
{{<long-quote>}}
I'm working on a solution that will automate a DMVPN rollout to 350 sites, presenting to our worldwide operational teams how easy it is to roll out new sites with Ansible, and how quickly you can get Ansible up and running.

So far we have deployed 6 sites manually, and there are already inconsistencies between individual configurations. This isn't surprising as our deployment document is 42 pages long. My automation solution should easily reduce it to under 10 pages.

We are migrating from an existing WAN network to DSL with DMVPN. As the new site router uses some parameters from the existing site router such as BGP ASN and network statement, I used Ansible to grab that config, extract some parameters, and use them to configure the new router via a configuration template and host variables. Fantastic tool ;)
{{</long-quote>}}

Lessons learned:

- Consistency is one of the major automation wins.
- Never underestimate the power of simple tools.

Want to develop something similar? You'll find all the details you need in my [Ansible for Networking Engineers](https://www.ipspace.net/Ansible_for_Networking_Engineers) webinar, which includes a case study very similar to this one.
