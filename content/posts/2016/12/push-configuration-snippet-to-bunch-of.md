---
date: 2016-12-23T07:20:00.000+01:00
tags: [ automation, Ansible ]
title: Push Configuration Snippet to a Bunch of Cisco IOS Devices
url: /2016/12/push-configuration-snippet-to-bunch-of/
---
As I was trying to automate configuration deployment in a multi-router Cisco IOS lab, I got to a point where the only way of figuring out what was going on was to log commands on Cisco IOS devices. [Not a big deal](/2006/11/cli-command-logging-without-tacacs/), but I hate logging into a dozen boxes and configuring the same few lines on all of them (or removing them afterward).

Time for another playbook: [this one](https://github.com/ipspace/ansible-examples/tree/master/Trace-Executed-Commands) can push one of many (configurable) configuration snippets to a group of Cisco IOS devices defined in an Ansible inventory file.
<!--more-->
