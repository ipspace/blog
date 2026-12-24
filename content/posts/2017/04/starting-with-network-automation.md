---
date: 2017-04-12T10:05:00.000+02:00
tags: [ automation, Ansible ]
title: Starting with Network Automation
url: /2017/04/starting-with-network-automation/
---
One of my readers considered joining the [Building Network Automation Solutions](https://www.ipspace.net/Building_Network_Automation_Solutions) course but wasn't sure whether it would help him solve the challenges he's facing in his network.

Fortunately, his challenges aren't that hard to solve.
<!--more-->
> I want to manage the TACACS and/or RADIUS keys on all the devices in an automated fashion.

Easy. The basics are explained in the [Ansible for Networking Engineers](https://www.ipspace.net/Ansible_for_Networking_Engineers) webinar, and we're covering all aspects of this challenge (including cleanup of old configuration) in [Week#4](http://automation.ipspace.net/Public:4-Changing_Network_Configurations_or_State).

> I want to manage the SNMP community strings in an automated fashion.

Same as above... unless he's using SNMPv3. Cisco IOS doesn't store SNMPv3 credentials in the configuration file, so he'd need a combination of **show** and **config** commands.

Getting data from a device is explained in detail in the *Ansible Networking Modules -- Executing Commands* section of [Ansible for Networking Engineers](https://www.ipspace.net/Ansible_for_Networking_Engineers), and the whole [Week 2](http://automation.ipspace.net/Public:2-Easy_Wins) of the online course is dedicated to gathering information from networking devices and acting on it.

> I want to manage the TACACS, RADIUS, NTP, SNMP hosts in an automated fashion.

The simplest of them all. Examples are in the [Ansible for Networking Engineers](https://www.ipspace.net/Ansible_for_Networking_Engineers) webinar and [Network Automation Workshop GitHub repository](https://github.com/ipspace/NetOpsWorkshop).

> I want to manage the local user accounts and password in an automated fashion.

Not a problem (there are examples doing exactly that in the Jinja2 part of the [Ansible for Networking Engineers](https://www.ipspace.net/Ansible_for_Networking_Engineers) webinar), but he'd probably have to implement an additional cleanup step (covered in Week#4 of the online course).

> I do want to check the configs of the devices for the settings above and compare that to what I have on file in a DB.

Covered in Week#2 of the course. Integration with external databases will be covered in [Week#6](http://automation.ipspace.net/Public:6-Putting_It_All_Together).

> If they are out of sync, I want to report and then offer the option to remediate in an automated fashion.

I actually have a [playbook](https://github.com/ipspace/ansible-examples/tree/master/Sample-Compliance-Check) doing exactly that ;)... well, not the remediation part.

> Environment: Legacy Cisco IOS, NX-OS, IOS-XE, IOS-XR

You're free to choose the platforms you'll work on during the [Building Network Automation Solutions](https://www.ipspace.net/Building_Network_Automation_Solutions) course, and while most of my future examples will be based on vEOS or Cumulus Linux (because [bloatware](/2017/04/lets-drop-some-random-commands-shall-we/)), most students use IOS or NX-OS in their labs (realities of life).

> I have experience with expect scripts to do batch tasks. I know the newer Cisco operating systems have Python support.

We're not using that. We're using Ansible because it doesn't require anything on the network devices.

> My challenge is that I feel that my use case is one of "scripting" and not necessarily "automation".

Terminology ;)

**Automation** is the use of various control systems for operating equipment \[...\] with minimal or reduced human intervention. ([source](https://en.wikipedia.org/wiki/Automation))

A **scripting** or script language is a programming language that supports scripts: programs written for a special run-time environment that automate the execution of tasks that could alternatively be executed one by one by a human operator. ([source](https://en.wikipedia.org/wiki/Scripting_language))
