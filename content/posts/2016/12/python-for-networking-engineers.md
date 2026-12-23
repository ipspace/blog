---
date: 2016-12-20T08:06:00.000+01:00
tags: [ automation, training ]
title: Python for Networking Engineers
url: /2016/12/python-for-networking-engineers/
---
One of my readers sent me a simple question: "*Do you plan to have a Python for Networking Engineers webinar?*"

Short answer: no immediate plans.

Here are just a few reasons:
<!--more-->
- There are several good *Python* *for Networking Engineers* offerings out there, from [Kirk Byers' online course](https://pynet.twb-tech.com/) to [Urs Baumann's week-long classroom training](https://web.archive.org/web/20170103093504/http://www.mylearning.ch/schulungen/kurs/new-network-automation-with-python.html) (archived).
- While it doesn't hurt to have some baseline programming knowledge, I don't really believe in [programming being mandatory for networking engineers](/2016/12/you-dont-need-programming-skills-to/). I would always prefer to [get the job done by a specialist](/2014/06/will-network-engineers-become/) who has programming experience comparable to my networking experience.
- The pragmatic one: I have [too many other things in the pipeline](https://trello.com/b/9LhRHSsv/ipspace-net-webinar-development).

His next question:

> Do you think there is a need for Python for network automation, or will Ansible resolve this issue, without being involved directly with a programming language?

You can get a lot of things done with Ansible or other tools. However, these tools (including Ansible) are not general-purpose programming languages, and at least [Ansible sucks at data munging and manipulation](/2017/01/parsing-printouts-with-ansible-regular/).

There will always be a need for more sophisticated glue, and a programming language (Python, for example) will always be needed to provide it. However, as explained above, I don't necessarily believe in writing that code myself. Well, I would probably do it as a proof-of-concept, but would try to get a programmer fluent in Python to (re)do it before the code gets anywhere near a real-life project.
