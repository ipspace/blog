---
title: "Amazing: Running Linux in Your Browser"
date: 2026-12-02 08:01:00+0100
tags: [ worth reading ]
---
[Julien Dhaille](https://www.linkedin.com/in/julien-dhaille-553080130/) pointed me to an awesome project: [A real Linux kernel, compiled to WebAssembly](https://github.com/pithings/unkernel), so it can run in a web browser. Open [unkernel.dev](https://unkernel.dev/) and you'll have a running Linux desktop in a few seconds.

It's obviously "a bit" slow, but it was responsive enough for small experiments on my MacBook Pro with an M5 processor, proving that CPUs got powerful enough (yet again) for another recursive application of [RFC 1925 rule 6a](https://www.rfc-editor.org/info/rfc1925/#section-2). It's also (assuming you have a powerful-enough CPU) the ideal playground if you want to get your hands dirty with the Linux CLI with zero investment in setting up a Linux VM (even though that's trivial on both [Windows](https://learn.microsoft.com/en-us/windows/wsl/install) and [macOS](https://blog.ipspace.net/2022/02/ubuntu-mac-m1/) these days).
<!--more-->
I also got a pet project for the New Year break: make netlab run inside that Linux instance ;)
