---
date: 2017-11-30T08:19:00.000+01:00
tags: [ automation, training, Ansible ]
title: Automate End-to-End Latency Measurements
url: /2017/11/automate-end-to-end-latency-measurements/
---
Here's another idea from the [Building Network Automation Solutions](https://www.ipspace.net/Building_Network_Automation_Solutions) online course: Ruben Tripiana decided to implement a latency measurement tool. [His playbook](https://github.com/rtripiana/bnas-project/tree/master/E02) takes a list of managed devices from Ansible inventory, generates a set of unique device pairs, measures latency between them, and produces a summary report (see also his [description of the project](https://github.com/rtripiana/bnas-project)).
<!--more-->
Of course, there's a tool out there that can do that (ToDD comes to mind), and quite often it's better to use a free or commercial tool than to develop your own... but that's not the idea behind the automation online course. In that course, I want to teach network engineers how to build their own tools when they need them, and make their lives easier by building tools instead of wasting their time on repetitive manual tasks.
