---
date: 2018-08-28T09:20:00.000+02:00
tags: [ automation ]
title: 'Interview: Benefits of Network Automation (Part 2)'
url: /2018/08/interview-benefits-of-network_28/
---
As promised, here's the second part of my *Benefits of Network Automation* interview with Christoph Jaggi [published in German on Inside-IT](https://web.archive.org/web/20180824151544/https://www.inside-it.ch/articles/51981) (archived) last Friday ([part 1 is here](/2018/08/interview-benefits-of-network/)).

### What Are Some of the Challenges?

The biggest challenge everyone faces when starting network automation is the [snowflake nature of most enterprise networks](/2018/06/from-trenches-rampant-macgyver-ism/) and the million one-off exceptions we had to make in the past to cope with badly designed applications or unrealistic user requirements. Remember: you cannot automate what you cannot describe in enough detail.
<!--more-->
The next roadblock is the mindset: network engineers never had to program (or even think in terms of detailed step-by-step procedures). Data models, decomposition and abstraction, common building blocks... concepts well understood by software engineers and architects are a total mystery to most network engineers and architects.

Then there's the obvious "*I will lose my job*" and "*I don't want to become a programmer*" nonsense. Every single technology change introduced in the last centuries increased (not decreased) the amount of work that needs to be done, and we should strive to get rid of boring, mindless manual work anyway. As for the "*should everyone become a programmer*" myth, just look around. Did accountants become programmers when accounting was automated decades ago? Did pilots become programmers when autopilot was added to airplanes?

Last but not least, networking vendors aren't making things any simpler by still shipping devices that are really hard to automate.

{{<note info>}}Some challenges we're facing when interacting with network devices are described in [Network Automation 101 webinar](https://www.ipspace.net/Network_Automation_101). Data models and related topics are covered in detail in the [Building Network Automation Solutions](https://www.ipspace.net/Building_Network_Automation_Solutions) online course.{{</note>}}

### Can Network Automation Cover All Network Devices?

In the ideal world, it should, but if you make that your first goal, you'll never get there... and some things like soon-to-be-obsolete devices are simply not worth automating.

Start small, pick a simple process that's taking too much time and automate it... and keep doing that until you've automated most of your infrastructure. It will take years, but you'll eventually get there.

### Can Network Automation Be Implemented Across Sites and Across Private and Public Cloud?

Absolutely. Consistent deployment of new sites is one of the early benefits you can gain from network automation. For example, UBS deployed around 20 new data centers worldwide at a pace of one data center a month with a really small team, and they were only able to pull it off because they fully automated the deployment process.

Also, the only sensible way to deploy workloads in the cloud is to use repeatable processes using *infrastructure-as-code* tools like Amazon CloudFormation, HashiCorp Terraform, or Docker Compose.

{{<note info>}}
You can find several data center fabric deployment use cases in the [Network Automation Use Cases](https://my.ipspace.net/bin/list?id=NetAutUC#CS_WINS) webinar. Some of them include full-blown Ansible playbooks... and you can learn how to use Ansible for network automation in [Ansible for Networking Engineers](https://www.ipspace.net/Ansible_for_Networking_Engineers) webinar or [Building Network Automation Solutions](https://www.ipspace.net/Building_Network_Automation_Solutions) online course, which also includes a presentation by [Thomas Wacker](https://www.ipspace.net/Author:Thomas_Wacker) describing [automated data center deployments at UBS](https://my.ipspace.net/bin/list?id=NetAutSol&module=6#M6S3).
{{</note>}}

### How Does an IT Department Best Approach Network Automation?

It depends on whether your company treats IT as a strategic resource or as an unnecessary expense. As I pointed out in my keynote during the last SIGS Technology Conference, you must control the evolution of your infrastructure if [your management thinks IT could be a strategic resource](/2017/11/the-three-paths-of-enterprise-it/) for your company's growth or competitiveness. A logical consequence is that you should have your engineers trained in network automation tools, and that you should eventually have a team that will develop or extend a network automation solution that you adopt.

If, however, your top-level management treats IT as an unnecessary expense, your best long-term option would be to move your workload into a public cloud and let someone else handle the automation. Failing that, you could start small, get baseline knowledge needed to automate simple tasks, and slowly grow the set of tools that help you automate common procedures.

### Does Network Automation Save Money?

Usually not in the way IT managers expect it would. Don't expect reduced headcount, and don't expect to get rid of your networking engineers -- after all, they are the ones who know best how to design, operate, extend, and troubleshoot your network, so they should be heavily involved in designing, building, and deploying your network automation solution.

A properly implemented network automation/orchestration system will definitely increase the reliability of device and service deployments, reduce the wait time caused by change management processes, reduce post-deployment troubleshooting caused by random operator errors, and (by eliminating tedious repetitive work) make it possible to reassign network engineers to work that adds real value to networking infrastructure.

### Where Can One Learn More About Network Automation?

It depends on whether you want to master individual tools or start designing and building automation solutions.

Some network automation products (example: Ansible, Salt) have really good documentation and are available in open-source format, significantly lowering the barrier to entry. You'll also find plenty of simple how-to guides on the Internet.

When you're ready to move past kicking-the-tires, you should make an investment in a more structured training like the [Building Network Automation Solutions](https://www.ipspace.net/Building_Network_Automation_Solutions) online course that gives you the bigger picture and helps you design systems, not use tools.

Finally, there's a significant community of networking engineers trying to help their peers understand the benefits of network automation; explore local meetups and regional NOG meetings.
