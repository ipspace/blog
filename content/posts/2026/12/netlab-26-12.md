---
title: "netlab 26.12: Improved Documentation, Better Error Messages"
series_title: "Improved Documentation, Better Error Messages (Release 26.12)"
date: 2026-12-07 07:50:00+01:00
tags: [ netlab ]
netlab_tag: release
---
The 26.12 release is primarily a cleanup release:

- Most error messages include a link to the relevant documentation
- Platform support tables are generated from device features, guaranteeing consistency between implementation and documentation
- *netlab* reports more errors when you use a feature the device cannot configure
- Claude wrote two new tutorials: [Starting a Lab: Behind the Scenes](https://netlab.tools/example/lab-start/#tutorial-lab-start) and [Starting Multiple Lab Instances](https://netlab.tools/example/multiple-labs/#tutorial-multiple-labs). I reviewed/edited them and hope you'll find them useful. I would also appreciate feedback on how easy they are to read.

Other new functionality includes:
<!--more-->
- Support for [CapeOS Bolt](https://netlab.tools/caveats/#caveats-capeos-bolt), and VLANs on Juniper cRPD (by [@ssasso](https://github.com/ssasso))
- The *multilab* plugin can [automatically allocate lab IDs](https://netlab.tools/plugins/multilab/#plugin-multilab-auto-id), allowing you to run multiple lab instances on a server with zero additional hassle.
- Groundwork for the upcoming *clabernetes* provider (by [@kiangribi](https://github.com/kiangribi))

For more details, new [device features](https://netlab.tools/release/26.12/#release-26-12-device-features), and [breaking changes](https://netlab.tools/release/26.12/#release-26-12-breaking), read the [release notes](https://netlab.tools/release/26.12/#release-26-12).

### Upgrading or Starting from Scratch?

* You can use **netlab install upgrade** to upgrade from release 26.11. To upgrade from an older release, execute `pip3 install --upgrade networklab`.
* New to *netlab*? Start with the [Getting Started document](https://netlab.tools/tutorials/) and the [installation guide](https://netlab.tools/install/).
* Need help? Open a [discussion](https://github.com/ipspace/netlab/discussions) or an [issue](https://github.com/ipspace/netlab/issues/new/choose) in [netlab GitHub repository](https://github.com/ipspace/netlab).
