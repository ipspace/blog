---
kb_section: ConfigArchive
minimal_sidebar: true
pre_scroll: true
title: Summary
date: 2007-01-01 08:00:00+0100
---
The Configuration Archive feature introduced in Cisco IOS release 12.4 enables you to automate the backup of router configurations. The router configurations can be stored locally, on a remote file server accessible via TFTP, FTP, RCP or SCP protocols, or on a remote web server.

When using a web server for Configuration Archive, it's possible to implement functionality far beyond a simple file store using server-side *PUT scripts*.

The configuration backup can be triggered manually (with the **archive config** command), periodically (with the **time-period** configuration option), or whenever the running configuration is saved to NVRAM (with the **write-memory** configuration option). You can also use IOS Embedded Event Manager to detect configuration changes and archive the router configuration at preset times only if it has been actually modified.
