---
kb_section: ConfigArchive
kb_parent: Internet
minimal_sidebar: true
title: Cisco IOS Configuration Archive
toc_title: Introduction
tags: [ network management, EEM ]
date: 2007-01-01 08:00:00+0100
alt_section: posts
index: true
url: /kb/Internet/ConfigArchive/
---
In the [Router Configuration Management ... Too Good to be True?](/kb/Internet/ConfigChangeLogging/) article, I've described two Cisco IOS configuration management features: _Contextual Configuration Diff_ and _Configuration Change Notification and Logging_. This article describes the last bit of the configuration management trifecta: the _Configuration Archive_, which helps you answer the following questions even when you haven't deployed a proper device configuration management solution:
<!--more-->
* Do we have a backup of a working configuration?
* What was the router configuration before the last mistake was committed to the startup configuration?
* Do I have a copy of the configuration that was used a month ago?

{{<note migrated>}}
This article was written in 2006 and republished on ipSpace.net in December 2026.
{{</note>}}

## Configuration Archive

The Configuration Archive is a simple yet powerful concept: every time the router operator requests it (or periodically, if so configured), the router stores its current configuration on external storage. The external file names can include the router name, configuration date and time, as well as a configuration version number.

{{<note>}}

The configuration version number is an increasing integer reset to one on every router reload.

{{</note>}}

The integration of Configuration Archive with the IOS file system is perfect -- you can store archived configurations using any file transfer protocol your IOS release supports (FTP, RCP, TFTP, HTTP, HTTPS or SCP), or on Class C flash systems, internal drives, or USB drives.

The Configuration Archive feature is started with the **path** configuration command (within the **archive** configuration section) that specifies the path to archive (internal or external). Additional configuration options (**maximum**, **time-period** and **write-memory**) fine-tune the archiving operation. Command syntax of all relevant commands is summarized in Table 1.

{{<cc table>}}Table 1: Configuring IOS Configuration Archive feature{{</cc>}}
| Configuration command syntax | Explanation |
| --- | --- |
| **archive** | Enters the configuration archive configuration mode. |
| **path *file-system-path*** | Specifies the configuration archive path. The path might include \$h (replaced by router's host name) and \$t (replaced by current date and time). A dash and the current backup version number are automatically appended to the path. |
| **maximum *number*** | Specifies the maximum number of archive entries the router remembers in its internal table (up to 14). |
| **time-period *time-in-minutes*** | Specifies the interval (in minutes) between automatic archive creations. |
| **write-memory** | Enables automatic generation of a configuration backup prior to **write memory** or **copy running-config startup-config** operation. |
{.fmtTable}

{{<note>}}

You cannot include the \$t parameter in the **path** command if you store configurations to a Windows-based platform, as the date-and-time string contains colons (:) which are not valid characters in Windows filenames.

{{</note>}}

Whenever a Configuration Archive is requested, the router performs the following tasks:

1. A textual representation of the current running configuration is generated (as with the **show running-config** command).
2. The current backup version number is appended to the specified file path.
3. The router tries to store the running configuration to the calculated (local or remote) file name.
4. If the archiving operation has been successful, the router saves the archive file name in an internal circular buffer (up to 14 entries long).
5. The backup version number is incremented by one.

The Configuration Archive request can be triggered from three sources:

* Manually with the **archive config** command.
* Periodically every *N* minutes if you've configured the **time-period** (regardless of whether there has been any change in the running configuration).
* Whenever the running configuration is stored into NVRAM with the **write memory** command or its equivalent.
