---
title: "Why Is EVPN-over-EBGP Slow to Converge on Cisco IOS/XE?"
date: 2026-12-09 07:49:00+0100
tags: [ EVPN ]
evpn_tag: tshoot
series: [ bgp-quirks, bgp-vpn ]
bgp-quirks_tag: ios
bgp-vpn_tag: evpn
---
**TL&DR:** If you use a feature in a way it wasn't designed to be used, you get the results you deserve.

Cleaning up _netlab_ error processing involved modifying the EVPN code, and while everything else worked, the EVPN-over-EBGP integration test failed on the Catalyst 8000v VM (but not on any other Cisco image). The same test worked in April 2026, and I knew I hadn't changed the EVPN templates since then.

Being lazy, I asked Claude what changed, and it correctly identified a change in the integration test -- I started using a different VTEP on the IBGP leaf switch (L3); otherwise, some tested devices (DUT) failed to propagate the IBGP VTEP prefix over EBGP to L1 and L2.
<!--more-->
{{<figure src="/2026/12/ebgp-integration-test.png" caption="Integration test topology">}}

Things went a bit downhill from there, with Claude hallucinating how changing from an OSPF-based VTEP prefix to a BGP-based VTEP prefix would influence things. It was time to run the test and see what happened. As it turned out, everything worked, *but it took almost a minute until the hosts attached to the three leaf switches could ping each other.*

I mentioned that to Claude, and it immediately responded, *Hey, check the **neighbor advertise-interval** on EBGP sessions*. That was a good call -- Cisco IOS/XE still uses the 1980s default value (30 seconds) to batch updates sent over EBGP sessions, and the default is the same for all address families, even those that weren't even dreamt of when the defaults still made sense. Setting the *advertise-interval* to zero on EBGP neighbors within the **l2evp evpn** address family solved the problem.

Obviously, I wanted to know what exactly was going on, so I turned on BGP update debugging, logged into the tested device as soon as it booted, turned on logging to my SSH session... and triggered a Schrödinger-type event. By observing the device's behavior, I made the weird delay disappear. Next, I restarted the test with debugging enabled but *without looking at the device*, and the problem returned, proving that my observations disturbed the experiment.

Without going into too many details, here's what probably happened (but feel free to repeat the tests -- [the lab topology is on GitHub](https://github.com/ipspace/netlab/blob/dev/tests/integration/evpn/11-vxlan-ebgp.yml)):

* As the pings started, all three leaf switches generated EVPN updates (type-2 MAC routes), and the tested device (Catalyst 8000v) had to propagate those updates.
* The first EVPN update to reach the tested device was immediately propagated to other EBGP neighbors; the second one was delayed by 30 seconds, breaking the test.
* When the debugging printouts were logged to the SSH session, the timing was off just enough to delay the initial EBGP update, and all the changes were sent in one batch.

{{<note>}}
I have no idea how sensitive the timing is; when you repeat the test, you might not experience the problem at all, or you might still get it even when looking at the debugging printouts.
{{</note>}}

**Lessons learned:**

* Ancient default values will bite you in unexpected places
* When hammering a square peg into a round hole (EVPN/VXLAN over directly connected EBGP sessions isn't exactly strongly favored by Cisco), you might experience interesting challenges.
* Observing an experiment might change its results even in the non-quantum world (aka: a watched pot never boils).
