---
date: 2019-01-08T07:48:00.000+01:00
tags: [ automation, Ansible ]
title: Network Automation Is More Than Just Ansible
url: /2019/01/network-automations-is-more-than-just/
---
One of the attendees of my [Building Network Automation Solutions](https://www.ipspace.net/Building_Network_Automation_Solutions) online course sent me this suggestion:

> Stick to JUST Ansible - no GitHub, Vagrant, Docker or even Python - all of which come with their own significant learning curves.

While I understand how overwhelming the full-blown network automation landscape is to someone who never touched programming, you have to make a hard choice when you decide to start the learning process: do you want to master a single tool, or understand a whole new technology area and be able to select the best tool for the job on as-needed basis.
<!--more-->
Using a networking analogy: do you want to know how to configure interface addresses and OSPF on a Cisco router, or do you want to understand how to build networks?

It makes perfect sense to start with a single tool, and if that's what you want to do start with the [Ansible for Networking Engineers](https://www.ipspace.net/Ansible_for_Networking_Engineers) materials. The one thing you should **not** do though is to stop after getting somewhat familiar with Ansible, or you'd risk becoming another [Expert Beginner](https://daedtech.com/how-developers-stop-learning-rise-of-the-expert-beginner/) trying to turn every problem into a nail because you happen to own a shiny new hammer.

In the network automation online course we try to help you move beyond a single tool. We [start with topics](https://my.ipspace.net/bin/list?id=NetAutSol&module=1) like "*what are the challenges of network automation*", "*how do I get started*" and "*what components would I typically need in an automation solution*", then cover various scenarios from [simple reports](https://my.ipspace.net/bin/list?id=NetAutSol&module=2) to [full-blown configuration management](https://my.ipspace.net/bin/list?id=NetAutSol&module=4), dive deep into [data models, data stores and data model transformation](https://my.ipspace.net/bin/list?id=NetAutSol&module=3), and spend a lot of time on organizing your code, [testing the code and validating input data](https://my.ipspace.net/bin/list?id=NetAutSol&module=5), and [integrating your automation code](https://my.ipspace.net/bin/list?id=NetAutSol&module=6) with front-end orchestration systems and back-end databases (or whatever you happen to use for your source-of-truth).

Obviously we cannot do all that with a single tool. We're trying to encourage the attendees to use Git and GitHub/GitLab/... very early in the process - maintaining everything you work on in a code repository should be as obvious in 2018 as washing your hands or using sunscreen - and while you can use whatever environment you wish to set up your lab, we're mentioning Vagrant because it's one of the best tools to set up an on-demand test environment.

Finally, you'll eventually hit the limits of whatever high-level tool you decide to use, and will have to resort to lower-level programming language to overcome those limits. Python happens to be that language if you decide to start with Ansible... and when you grow beyond what Ansible can reasonably handle, you'll have to change your tool - and that's why I invited David Barroso to [talk about Nornir](https://my.ipspace.net/bin/list?id=NetAutSol&module=9#NORNIR) in autumn 2018.
