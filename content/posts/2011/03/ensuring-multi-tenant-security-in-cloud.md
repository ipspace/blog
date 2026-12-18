---
date: 2011-03-11 07:07:00.002000+01:00
tags: [ security, service providers ]
title: Ensuring Multi-Tenant Security in Cloud Services
url: /2011/03/ensuring-multi-tenant-security-in-cloud/
rescued: 2026-12-18 08:00:00
---
One of the interesting problems I was facing in recent weeks was multi-tenant security. Combine it with fuzzy, all-encompassing vapor-based terminology, and you have a perfect mix that can fit anything you want to sell. In the following article, I tried to structure the cloudy visions a bit: let's figure out *which type of service* we're talking about; then we can discuss *what security mechanisms* make sense.
<!--more-->
{{<st_rescue year="2011" title="Cloud Security: Ensuring multi-tenant security in cloud services">}}

Let's assume you're a security engineer working for a service provider and your organization has just decided to roll out its first cloud computing service. The good news is that cloud security mechanisms aren't much different from the traditional enterprise or service provider security solutions. The bad news is that "cloud services" can be anything from a virtual colocation business to access to shared storage to Web-based applications.

For that reason, discussing generic cloud security makes no sense, but talking about multi-tenant cloud security for a range of cloud services does. One of the fundamental building blocks of a successful cloud service is seamless auto-provisioning.

Making the auto-provisioning process and the resulting cloud infrastructure secure might not be as easy as it looks. Starting with the easiest cases first, here's a look at cloud security issues for a variety of specific multi-tenant cloud services.

**Software as a Service** (SaaS) is really just a large-scale Web application solution. Any experienced software development team should be able to design, develop, and deploy a secure application with strict isolation between groups of users.

{{<note>}}Make sure you don't fall into the "We already have software developers, so let's use them" trap. Just because someone can spell HTML, JavaScript, MySQL and PHP does not mean that person can develop secure applications -- as proven by numerous successful break-ins into large organizations using banally simple tools like SQL injection or cross-site scripting (XSS).
{{</note>}}

**Database-as-a-Service** security should also be pretty straightforward. Create a separate database for each customer and let customers create their own users. You should be worried about break-in attempts and denial-of-service attacks, so you might want to monitor authentication failures and implement automatic blacklist filters if your database software doesn't provide that functionality.

**Desktop-as-a-Service**, also known as Virtual desktop infrastructure (VDI), is another service with a clear-cut fix: Deploy a separate virtual machine for each customer, and protect them with passwords or (even better) two-factor authentication.

{{<note>}}
When deciding on a two-factor authentication solution, try to make it as simple and as ubiquitous as possible. For example, Google just launched 2-step verification that uses your mobile phone to send you the second password you need to log into Gmail.
{{</note>}}

To protect the users' virtual machines, use private virtual LANs (PVLANs) offered by several hypervisor vendors. A private VLAN ensures that a virtual machine can communicate with adjacent routers that provide connectivity to the Internet, but not with virtual machines in the same VLAN (thus preventing hacking attempts among Desktop as a Service users).

You should also rely heavily on the inherent firewalling capabilities of the operating system used in your VDI offering. Implementing proper security at the host OS level is always more effective than trying to secure badly configured systems with a central firewall. Using virtual machine templates and centralized management/software update tools makes the process manageable.

**Infrastructure as a Service** (the offering formerly known as hosting or colocation) is probably the hardest to secure, although there are numerous security design and implementation options.

- **The traditional approach** is to push the security burden toward your customers. While this approach makes your life easier, enterprise customers trying to migrate existing applications into the cloud will not be delighted to discover all the protection mechanisms they've assumed during the application development phase are gone.
- **Minimal security.** This effort provides baseline security. For example, allow only HTTPS and Secure Shell (SSH) access to customer virtual machines. This approach, which is similar to the one initially used by Amazon Web Services, might work well for new applications (and startups), but it still fails to meet the expectations of enterprises trying to offload their existing workload into the cloud.
- **Private VLANs**. You could use private VLANs to offer better rudimentary security -- at least your customers won't be able to attack each other. Private VLANs are a good fit to scale out shared-database applications (for example, typical Web applications) because the Web servers don't need to communicate with each other directly.

{{<note update>}}
**2026-12-18:** Large cloud service providers solved this problem with a plethora of network security tools, from packet filters to scale-out firewalls. I would consider IaaS Security to be a solved problem in 2026 (which doesn't necessarily mean everyone knows how to solve it).
{{</note>}}

Distributed computing applications or typical enterprise workloads with a spaghetti mess of Remote Procedure Call (RPC) and Simple Object Access Protocol (SOAP) services require direct communication between virtual machines belonging to the same customer, forcing you to deploy a separate VLAN for each customer. Most networking devices cannot support more than approximately 4,000 VLANs, making this approach somewhat non-scalable.

You can successfully deploy a PVLAN-based approach if you're willing to segment your data center into smaller blocks, tie each customer to one of the blocks, and use routing between them. If your data center architecture asks for end-to-end omnipresent VLANs to support limitless VM migration, you're out of luck.

{{<note update>}}
**2026-12-18:** Since I wrote the article, virtual networking over IP (VXLAN or similar) emerged as a de facto solution for large-scale deployments. The VLAN limitations are long gone.
{{</note>}}

**Virtual appliances**. A successful IaaS implementation allows your customer to deploy new virtual machines with just a few clicks, preferably starting with predefined templates. You can use the same approach to offer customers click-to-deploy security. Numerous vendors offer virtual security appliances, including VMware's security suite (vShield Zones, vShield App, vShield Edge, all of them managed with vCloud Director), Cisco's Virtual Security Gateway, Juniper's Altor Virtual Firewall, and Vyatta's virtual firewall. You could give each customer a separate VLAN and allow customers to either connect the VLAN directly to the Internet or plug a virtual firewall between the VLAN and the rest of the network (Vyatta and Yunteq have announced that service).

### Need for Customer Trust Crosses All Cloud Security Services

Regardless of the type of cloud services you offer and the security mechanisms you use, don't forget that what matters most is that your customers trust you. Residential consumers are usually easy -- most of them are happy as soon as you tell them you back up their data and they see that their data is password-protected. Just make sure you don't [stumble into a major disaster](http://techcrunch.com/2009/10/10/t-mobile-sidekick-disaster-microsofts-servers-crashed-and-they-dont-have-a-backup/).

Enterprise users are more demanding. Some will ask you to document your security mechanisms and processes. A few will have to audit your security to meet their internal compliance requirements. If you target the enterprise market, be prepared. Document your processes, get a relevant security certification, and work closely with your customers to ensure their security/compliance needs are met.
