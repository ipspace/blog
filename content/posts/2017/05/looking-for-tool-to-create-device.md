---
date: 2017-05-11T09:49:00.000+02:00
tags: [ automation, Ansible ]
title: Looking for a Tool to Create Device Configurations from Templates
url: /2017/05/looking-for-tool-to-create-device/
---
One of my readers sent me this question:

> Other than using Excel (and of course an automation tool), any suggestions for a tool to create device config for some 200 customer VRFs from a standard template?

You need three things to get the job done:
<!--more-->
- Data (what values you want to have in each configuration)
- Templating tool and configuration templates
- Some glue that connects the two and generates the configurations.

You can store data in text files (CSV or YAML), Excel spreadsheets, or a database (any database would do, but object-oriented databases might be a better fit than relational ones).

However, when selecting a potential data store, keep in mind that (as I explained in the [*Data Stores*](https://my.ipspace.net/bin/get?doc=26e2d34c-e455-11e6-b42b-005056880254) part of the [*Data Model*](http://automation.ipspace.net/Public:3-Data_Models) section in my [Building Network Automation Solutions](https://www.ipspace.net/Building_Network_Automation_Solutions) course) you have to:

- Have a tool to update the data, and while databases have numerous interesting properties, it's way easier to use Notepad, Sublime Text, or Excel to update the data;
- Have a mechanism to track changes to the data, and a Git repository is way simpler to implement than any alternative.

Next you need a templating tool. Every programming language has one, and as Python is the new black, you might want to go with Jinja2.

Finally, you need some glue that will take device-specific data, push it through a template, and save the results in a file. Writing a Python script to do that is really easy (unless it's your first script).

However, the moment you have a tool, you want a more powerful tool. For example, you might want to have global parameters, or groups of devices, or push configurations to the devices, or... and this is where Ansible starts making perfect sense for a minimum investment in tools and programming.

There are people who prefer to do the [undifferentiated heavy lifting](/2017/02/network-automation-and-undifferentiated/), and then there are the lazy people (like myself) who like to use the tools that are out there, and once I got familiar with the YAML/Jinja2/Ansible combo, I wouldn't even think about writing my own Python script to get the job done, but that's just me.
