---
date: 2019-04-25T08:41:00.000+02:00
tags: [ automation, Ansible ]
title: 'Automation Solution: Create Switch Stack Reports'
url: /2019/04/automation-solution-create-switch-stack/
---
Have you ever wondered how many free ports you have on your stackable campus switches? I'm sure there must be a wonderful network management tool that creates those reports with a click of a button... but what if the tool your PHB purchased based on awesome PowerPoint and a glitzy demo can't do that?

Nadeem Lughmani decided to solve this challenge as a [hands-on assignment](https://my.ipspace.net/bin/list?id=NetAutSol&module=2#M2S4) in the [Building Network Automation Solutions](https://www.ipspace.net/Building_Network_Automation_Solutions) online course and created an Ansible playbook and a Python plugin that [counts the total number of ports and number of free ports for each switch stack specified in the device inventory](https://github.com/nadeemnet/up_interfaces).

Wonder what else course attendees created in the past? [Here's a small sample](https://www.ipspace.net/NetAutSol/Solutions).
<!--more-->
