---
kb_section: ConfigReplace
kb_parent: Internet
minimal_sidebar: true
title: Replacing Configuration on a Working Router
toc_title: Introduction
tags: [ network management, EEM ]
date: 2007-03-01 08:00:00+0100
alt_section: posts
index: true
url: /kb/Internet/ConfigReplace/
---
Have you ever faced a situation where you have badly misconfigured your router and had to roll back the configuration to a previous known state? Assuming that the working configuration was still saved in the NVRAM (unless you were trigger-happy and saved the new configuration as soon as you changed it), you had two options:
<!--more-->
* Manually working out the configuration commands to bring the router back to the previous state (which might be a problem if your phone is constantly ringing due to a network down situation).

* Reloading the router and thus extending the downtime.

Cisco has addressed this problem with the Configuration Replace and Rollback feature, introduced in IOS release 12.3(7)T and integrated in IOS release 12.4.

{{<note>}}

This feature relies on *Contextual Configuration Diff* and *Configuration Archive* described in [*Router Configuration Management ... Too Good to be True?*](/kb/Internet/ConfigDiff/) and [*Keep Track of Router Configurations with Configuration Archive*](https://web.archive.org/web/20200808110948/https://learning.nil.com/tips-and-tricks/technical-articles/show/keep-track-of-router-configurations-with-configuration-archive/) (archived).

{{</note>}}

{{<note migrated>}}
This article was written in 2007 and republished on ipSpace.net in December 2026.
{{</note>}}

## Configuration Rollback Basics

The Configuration Rollback feature is conceptually very simple: whenever you mess up the router's configuration (for example, by changing an interface's IP address, like I did in Listing 1), you can simply use the **configure replace** command to replace the current configuration with a previously saved one. I've used **nvram:startup-config** as the previously saved configuration, effectively bringing the current router configuration in synchronization with the startup configuration (Listing 2).

{{<note>}}

The **list** option of the **configure replace** command lists all commands that will be applied to the router's configuration. I would strongly recommend using it to track changes that Cisco IOS made to the current configuration.

{{</note>}}

{{<cc>}}Listing 1: Changing interface IP addresses{{</cc>}}
```
fw#configure terminal
Enter configuration commands, one per line.  End with CNTL/Z.
fw(config)#interface loopback 0
fw(config-if)#ip address 10.1.1.1 255.255.255.255
fw(config-if)#exit
fw(config)#interface FastEthernet 0/0
fw(config-if)#shutdown
fw(config-if)#ip address 1.2.3.4 255.255.0.0
fw(config-if)#^Z
```

{{<cc>}}Listing 2: Rollback to the startup configuration{{</cc>}}
```
fw#configure replace nvram:startup-config list
This will apply all necessary additions and deletions
to replace the current running configuration with the
contents of the specified configuration file, which is
assumed to be a complete configuration, not a partial
configuration. Enter Y if you are sure you want to proceed. ? [no]: y
!Pass 1

!List of Commands:
no interface Loopback0
interface FastEthernet0/0
 no ip address 1.2.3.4 255.255.0.0
 no shutdown
interface FastEthernet0/0
 ip address 10.0.0.1 255.255.255.0
end

Total number of passes: 1
Rollback Done
```

Most commonly, the configuration rollback would be used to replace the current configuration with the startup one. You can, however, use any file transfer method supported by Cisco IOS to fetch the target configuration. For example, if you have configured the Configuration Archive feature, you can use the **show archive** command to identify the URL of a previously saved router configuration and use that URL in the **configure replace** command (Listing 3).

{{<cc>}}Listing 3: Rollback to an archived configuration{{</cc>}}
```
fw#show archive
The next archive file will be named tftp://10.0.0.2/fw.cfg-67
 Archive #  Name
   0       tftp://10.0.0.2/fw.cfg-60
   1       tftp://10.0.0.2/fw.cfg-61
   2       tftp://10.0.0.2/fw.cfg-62
   3       tftp://10.0.0.2/fw.cfg-63
   4       tftp://10.0.0.2/fw.cfg-64
   5       tftp://10.0.0.2/fw.cfg-65
   6       tftp://10.0.0.2/fw.cfg-66 <- Most Recent
   7       tftp://10.0.0.2/fw.cfg-52
   8       tftp://10.0.0.2/fw.cfg-53
   9       tftp://10.0.0.2/fw.cfg-54
   10       tftp://10.0.0.2/fw.cfg-55
   11       tftp://10.0.0.2/fw.cfg-56
   12       tftp://10.0.0.2/fw.cfg-57
   13       tftp://10.0.0.2/fw.cfg-58
   14       tftp://10.0.0.2/fw.cfg-59
fw#configure replace tftp://10.0.0.2/fw.cfg-66 list
This will apply all necessary additions and deletions
to replace the current running configuration with the
contents of the specified configuration file, which is
assumed to be a complete configuration, not a partial
configuration. Enter Y if you are sure you want to proceed. ? [no]: y
Loading fw.cfg-66 from 10.0.0.2 (via FastEthernet0/0): !
[OK - 2150 bytes]
… rest deleted …
```
