---
kb_section: ConfigReplace
minimal_sidebar: true
pre_scroll: true
title: Configuration Replace Feature
date: 2007-03-01 08:00:00+0100
---
The Configuration Replace feature is an interesting application of the Configuration Rollback. Assume that you have a tool that builds router configurations offline (for example, based on a central database). Whenever you download a generated configuration file into your router, you risk that the current configuration will be broken and you'll lose access to the router, making it impossible to fix the error. The Configuration Replace feature automates this process by adding the **time** option to the **configuration replace** command:

1. Using the **configuration replace *url* time *seconds*** command, you initiate the configuration replacement process.

2. The router generates an archive copy of the running configuration (this copy will be used during the rollback process if needed).

{{<note>}}

The [Configuration Archive](https://web.archive.org/web/20200808110948/https://learning.nil.com/tips-and-tricks/technical-articles/show/keep-track-of-router-configurations-with-configuration-archive/) (archived) must be configured for the Configuration Replace feature to work correctly.

{{</note>}}

3. The target configuration is downloaded and replaces the running configuration (using the Configuration Rollback feature).

4. You have to confirm the successful completion of the configuration replacement process with the **configure confirm** command within the timeframe specified with the **time** option of the **configuration replace** command.

5. If the configuration replacement is not confirmed (for example, you've lost access to the router), Cisco IOS performs an automatic rollback to the archived configuration generated in Step 2 of this process.

The whole process (including the rollback step) is displayed in Listing 7.

{{<cc>}}Listing 7: Configuration replacement and rollback{{</cc>}}
```
fw#configure replace tftp://10.0.0.2/fw-confg force time 30
!!Timed Rollback: Backing up to tftp://10.0.0.2/fw.cfg-3

Loading fw-confg from 10.0.0.2 (via FastEthernet0/0): !
[OK - 1624 bytes]

% Class-map is being used
% Class-map is being used
Feb  1 12:33:15: Rollback:Acquired Configuration lock.
Total number of passes: 2
Rollback Done

fw#
Feb  1 12:33:19: %PARSER-3-CONFIGNOTLOCKED: Unlock requested by process '183'. Configuration not locked.

… after 30 seconds …

Timed Rollback: rolling to:tftp://10.0.0.2/fw.cfg-3

Loading fw.cfg-3 from 10.0.0.2 (via FastEthernet0/0): !
[OK - 2065 bytes]
Feb  1 12:33:49: Rollback:Acquired Configuration lock.
```
