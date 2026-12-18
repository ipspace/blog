---
title: "netlab 26.13: EVPN on cRPD, LAG on FortiOS, Better Error Messages"
series_title: "EVPN on cRPD, LAG on FortiOS, Better Error Messages (Release 26.13)"
date: 2026-12-18 08:15:00+01:00
tags: [ netlab ]
netlab_tag: release
---
A few minutes ago, I pushed out the [Baker's Dozen](https://en.wikipedia.org/wiki/Dozen#Baker's_dozen) netlab release (release 26.13). [Claude helped me](https://netlab.tools/dev/ai/) improve so many error messages that it didn't make sense to wait before releasing them. Before going into those details, here are the more relevant improvements:

- [@ssasso](https://github.com/ssasso) added EVPN (with VXLAN and MPLS transport) to cRPD.
- [@a-v-popov](https://github.com/a-v-popov) added LAG support to FortiOS
- I fixed VLAN MTU handling based on an error report by [@a-v-popov](https://github.com/a-v-popov) (more about that in a minute).

Now for those error messages ;)
<!--more-->
* Attribute validation errors include a link to the documentation of the attribute (or the attribute namespace) you used, for example:

```
[TYPE]    bgp: attribute 'bgp.as' must be a 4-octet AS number, found bool
[HINT]    FYI: a 4-octet AS number is an integer between 1 and 4294967295,
          optionally written as asdot string N.N where N <= 65535
          use 'netlab show attributes --module bgp' to display valid attributes
[DOCS]    See also: https://netlab.tools/module/bgp/#bgp-global-parameters
```

- Most other user-facing errors reported by configuration modules, topology transformation code, **netlab initial**, and **netlab collect** include a link to the relevant documentation, for example:

```
[FATAL]   down: The topology snapshot file netlab.snapshot.pickle does not exist
[HINT]    Looks like no lab was started from this directory
          Use 'netlab status --all' to display labs running on this system
[DOCS]    See also: https://netlab.tools/example/lab-start/#tutorial-find-lab
```

- Obsolete and renamed attribute messages point to the documentation describing the current attributes
- Out-of-range values of attributes with alternate data types are reported as invalid values (for example, *found 300*) instead of a wrong data type

Next, the VLAN MTU. It turns out nobody ever tried changing the MTU of a routed subinterface (or at least didn't report that it doesn't work). That's fixed:

- The VLAN MTU is applied to [routed and bridged VLAN subinterfaces](https://netlab.tools/module/vlan/#module-vlan-mtu)
- *netlab* reports an error when the VLAN MTU is larger than the MTU of the access or trunk ports carrying the VLAN or the parent interface of a VLAN subinterface

These changes break some topologies, so I ensured all the errors can be turned off. I still have to test, though, whether the correctly computed values are consistently applied across all device configuration templates.

Finally, [@kiangribi](https://github.com/kiangribi) had an interesting idea: he's developing a learning tool that starts the container-based labs without calling *containerlab*, so he wanted to use just the other goodies _netlab_ brings. He split the **netlab up** and **netlab down** processes into [individual phases](https://netlab.tools/dev/phases/#dev-phases) that you can invoke separately to have fine-grained control over what _netlab_ does when starting or stopping a lab.

For [other new functionality](https://netlab.tools/release/26.13/#release-26-13), new [device features](https://netlab.tools/release/26.13/#release-26-13-device-features), and [breaking changes](https://netlab.tools/release/26.13/#release-26-13-breaking), read the [release notes](https://netlab.tools/release/26.13/#release-26-13).

### Upgrading or Starting from Scratch?

* You can use **netlab install upgrade** to upgrade from release 26.11 or later. To upgrade from an older release, execute `pip3 install --upgrade networklab`.
* New to *netlab*? Start with the [Getting Started document](https://netlab.tools/tutorials/) and the [installation guide](https://netlab.tools/install/).
* Need help? Open a [discussion](https://github.com/ipspace/netlab/discussions) or an [issue](https://github.com/ipspace/netlab/issues/new/choose) in [netlab GitHub repository](https://github.com/ipspace/netlab).
