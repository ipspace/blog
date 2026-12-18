---
bgp-config_tag: policy
bgp-sdn_tag: solutions
date: 2013-11-06 07:04:00+01:00
series:
- bgp-config
- bgp-sdn
tags: [ SDN, Internet, BGP ]
title: Use ThousandEyes to Implement IP SLA on Steroids
url: /2013/11/use-thousandeyes-to-implement-ip-sla-on/
---
You did read my [blog post on ThousandEyes](/2013/09/monitor-public-saas-providers-with/), didn't you? What I forgot to mention was that they have this cool API that allows you to extract measurement data (including BGP topology) from their system. Can we do something cool with that?
<!--more-->
### Enter the SDN Kool-Aid Factory

Here's a typical Internet connectivity setup used by reasonably-sized entities: two edge routers running EBGP with upstream providers and IBGP between them.

{{<figure src="/2013/11/s1600-ThousandEyes_Routers.png">}}

Now let's sprinkle a pinch of SDN pixie dust on this design.

First, we need ThousandEyes probes (or something equivalent) that monitor the external service (SaaS provider) availability through individual upstream ISPs (pretty easy, a bit of PBR or VRFs on the edge routers do the trick).

{{<figure src="/2013/11/s1600-ThousandEyes_Probes.png">}}

Next, we need a controller that extracts measurement data (and path topology) from ThousandEyes API and decides how the traffic to SaaS providers should flow. You won't be able to buy that controller any time soon, but it shouldn't take long to program it (you did start polishing your programming skills, didn't you?)

{{<figure src="/2013/11/s1600-ThousandEyes_API.png">}}

{{<note warn>}}The communication between the ThousandEyes probes and the controller would actually go through the ThousandEyes cloud service, but drawing arrows that way would really destroy the beauty of the picture ;){{</note>}}

Finally, we need a mechanism to propagate the forwarding decisions to the edge routers. This is where the SDN madness could start -- you could use OpenFlow or I2RS or whatever fancy new protocol is being invented to solve old problems ... or you could use the venerable BGP that the edge routers already use anyway.

{{<figure src="/2013/11/s1600-ThousandEyes_Controller.png">}}

### Using BGP for SDN Forwarding Policy Propagation

If you want to use BGP as the protocol that propagates your forwarding policy from the SDN controller to the edge routers, you need a BGP daemon within the controller. You can use [Net::BGP](https://search.cpan.org/~kbrint/Net-BGP-0.14/lib/Net/BGP.pm) if you want low-level control, or something like [BGP Inject](https://web.archive.org/web/20140622182636/http://elxsi.de/inject/doku.php) (archived), Quagga or even Cisco's CSR (where you'd have to settle for NETCONF-like interface until it gets OnePK API) -- just make sure you use an abstraction layer (see, even old grunts learn from [high-level diagrams](https://web.archive.org/web/20131120085241/http://www.opendaylight.org/announcements/2013/09/opendaylight-project-releases-new-architecture-details-its-software-defined) (archived)) so your policy code isn't tied too tightly to the delivery mechanism.

{{<note>}}Speaking of abstraction layer, you just might consider using OpenDaylight for the policy distribution task and be a good netizen and contribute your code to the project.{{</note>}}

Your BGP daemon should establish IBGP connectivity with all edge routers -- using IBGP allows you to use local preference to enforce your custom-picked routes over any routes the routers might choose themselves based on the usual BGP route selection rules.

From there on, it's mostly the usual BGP stuff -- making sure you get the paths from the edge routers, select the best ones based on BGP attributes and results of SLA probes, and send whatever you feel your routers should be using to them (your controller doesn't have to advertise the whole BGP table, just the exceptions).

For more details, check out [Petr Lapukhov's BGP SDN work](/2013/10/exception-routing-with-bgp-sdn-done/) ... and you can always engage me to help you figure out the details.
