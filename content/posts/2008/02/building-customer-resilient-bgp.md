---
date: 2008-02-29 06:44:00.008000+01:00
tags: [ BGP ]
title: Building Customer-Resilient BGP Networks
url: /2008/02/building-customer-resilient-bgp/
series: bgp-sp
bgp-sp_tag: internet
rescued: 2026-12-18 08:00:00
---
When Kate Gerwig, my wonderful editor from SearchTelecom, and I agreed on the contents of the "Building customer-resilient BGP networks" article (rescued text below), we had no idea that it would become extremely relevant just days before it was published. The article describes the tools a Service Provider should use to ensure that its customers cannot harm its BGP routing data (and consequently its other customers and the Internet at large).

On February 24th, someone in Pakistan decided to block local access to YouTube ... and someone else decided that the best way to approach the problem was to block the whole world's access to YouTube.
<!--more-->
YouTube (AS 36561) advertises its networks as nicely aggregated IP prefixes (one /20, one /22, one /19 and one /24). The hijackers decided to block the /22 range by announcing more specific (/24) prefixes. Their upstream provider had no filters in place and accepted these prefixes (BIG mistake). They soon propagated throughout the Internet, until someone in YouTube noticed them and started originating the same /24 prefixes.

{{<note info>}}In-depth analysis of the incident including an animation of the BGP changes is [posted on the RIPE NCC website](http://www.ripe.net/news/study-youtube-hijacking.html).{{</note>}}

Since YouTube is way better connected to the major Internet providers as the offenders, from most points in the Internet the AS paths of the YouTube-originated prefixes were shorter than the ones the hijackers used, resulting in corrected routing. Ten minutes later, YouTube started announcing even more specific prefixes (/25) that completely restored connectivity to their servers.

I'm just guessing that someone had to remove the usual filters that drop the /25 (and longer) prefixes from being accepted from the customers in the meantime (Good work!).

The big debate people are having these days is: "Can anything be done to stop this?" Of course there is a solution: major Service Providers use [Internet Routing Registries](http://www.irr.net/) and document their autonomous systems, routes and routing policies (and every AS should be doing the same). However, the solution is not enforced globally, and while some Service Providers use the registries to build filters for their customers, few are willing to pull the plug and implement the filtering policies on all ingress/egress points.

Unfortunately, you cannot implement the IP prefix filters on major exchange points, as there's no reasonable way you could download the prefix lists covering the full Internet routing table into the routers and filter hundreds of thousands of IP prefixes. The last chance to implement the filters is on the regional level.

{{<note update>}}
**2026-12-18**: Things have changed for the better in the meantime, first with the [RFC 7454: BGP Operations and Security](https://www.rfc-editor.org/info/rfc7454/), and then with the [MANRS](https://manrs.org/) initiative.
{{</note>}}

And now for the rescued article.

{{<st_rescue year="2008" title="Improving BGP services and security">}}

In previous articles, I've described how you can build large, scalable service provider networks using the Border Gateway Protocol (BGP) routing protocol. But even the best-designed network will fail to meet your business goals unless it offers the services your customers want and is protected from active attacks by malicious users, as well as errors made by your peers or customers.

In this article, you'll find guidelines that will make your network more resilient and easier to maintain.

### Plan for Advanced Services

The service provider industry entered the commodity phase a long time ago, with cost-based competition one of the major focuses. Nonetheless, there are still customers that would appreciate extra services you could offer them (for example, a comprehensive backup link implementation). These services are no longer leading-edge technology, as some major players have been offering them for years. But it still amazes me that you can find smaller service providers that simply cannot implement them properly.

Before rushing to your web browser trying to figure out what services to offer (based on what the competition is doing), it's worthwhile analyzing your particular market:

- Who are your target customers?
- What business goals are they trying to achieve by using your services?
- Which services should you offer to help them reach their goals?

Only after the analysis should you focus on designing the implementation of those services in your network.

### Use BGP Communities

There are two ways to implement additional services for your customers: You could plan them in advance and implement them network-wide, or you could implement a specific solution (most often a kludge) for each customer request. Obviously, the second approach results in a network that is hard to maintain and troubleshoot (more so if the implementation of a customer-specific solution is not followed by thorough documentation).

If you want to implement a scalable approach to BGP-related network services (for example, implementation of backup links or specific quality-of-service requirements), you should [introduce BGP communities](/2008/02/bgp-essentials-bgp-communities/) into your network. You can use them to mark customer routes as they enter your network and implement various policies based on communities attached to the customer routes at other places in the network. For example, you could use BGP communities to implement QoS marking of ingress traffic at the Internet Exchange Points.

Sometimes you would want to control the BGP communities yourself (you probably don't want the customers to select premium QoS parameters without your control), or you could help the customers use the communities you have defined to [select the services they need](/2008/02/bgp-essentials-as-path-prepending/) (resulting in a self-service approach that minimizes your costs).

### Protect Your Network

You cannot offer reliable services to your customers if you're vulnerable to outside denial-of-service (DOS) attacks. To stop the majority of the brute-force attacks, you should [implement inbound access-lists on all interfaces attached to external sources](https://tools.ietf.org/html/rfc3704) (your customers or peer networks). These access-lists should:

- Block all network control protocols that you don't plan to offer as a service. At the very minimum, you should not accept any routing protocol updates through these interfaces (apart from BGP).
- Block all traffic with source addresses in the [private address space](https://tools.ietf.org/html/rfc1918).
- Block all traffic from bogon prefixes.
- Block all traffic originating from the IP addresses belonging to your core network.

*Note: To simplify the filters, allocate the IP addresses of your core devices from a continuous block of IP address space.*

The access-lists deployed on peering interfaces should also block all traffic originating from IP prefixes allocated to you by the Internet registries. On the customer-facing interfaces, you should also implement [unicast Reverse Path Forwarding](https://en.wikipedia.org/wiki/Reverse_path_forwarding#Unicast_RPF_.28uRPF.29).

### Guard Your Routing Protocols

While it's important to stop the denial-of-service attacks from spoofed source IP addresses, it's even more important to protect your routing protocols. No traffic filter will help you if your routers have an invalid view of the network.

Ideally, the only routing protocol you would use on the external connections (with your peers and your customers) would be BGP. If you have to run any other routing protocol with your customers, accept only distance-vector protocols (RIP or EIGRP), as the technology they're using allows you to filter incoming updates. If you run a link-state protocol (OSPF or IS-IS) with your customer, you've lost all control of the stability of your network.

If at all possible, implement digital signatures in the routing protocol you're using with external neighbors to prevent route spoofing. Major router vendors support MD5 signatures in all distance-vector protocols.

Last but not least, filter all inbound routing updates. Your peers should not advertise private IP prefixes or prefixes belonging to you. Very small IP prefixes (less than /24) usually indicate a configuration error or an active attack. You should discard them unless you have special arrangements with your customers.

### Trust No One...Especially Your Customers

It sounds ridiculous, but your customers can cause you more headaches than your competitors, as some of them simply don't have the experience necessary to configure their devices in a complex (usually multi-homed) scenario. As far as possible, you should help them by protecting them from their mistakes.

For example, [do not accept transit BGP routes](/2008/02/as-path-based-filter-of-customer-bgp/) (routes with multiple different autonomous system numbers) or very small IP prefixes (less than /24 or /25) from your customers. If you want to implement even tighter control, you can also [filter the IP prefixes](/2008/02/use-all-tools-you-have/) they're announcing based on the contract you have with them.

*Unless you have extremely good reason not to, you should limit the number of IP prefixes that you're willing to accept from your customers. Routers from major vendors allow you to disconnect a BGP neighbor for a configurable amount of time (or even shut it down completely) if it sends too many prefixes.*

Malicious customers might also try to get free extra services by attaching numerous BGP communities to their routes. While you should accept BGP communities that implement self-service options (like backup link selection), you should remove those that you use to implement value-added services.
