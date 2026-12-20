---
kb_section: ConfigReplace
minimal_sidebar: true
pre_scroll: true
title: Event-Driven Rollback
date: 2007-03-01 08:00:00+0100
---
While the *Configuration Replace and Rollback* feature addresses the needs of large networks using centralized router configuration management systems, it does not give us what we need in our daily network configuration jobs: the ability to have an automatic rollback to a known configuration if we lose access to the router during the configuration process (an alternative, of course, is to deploy devices with better network operating systems that support _configuration commit and rollback_). Yet again, we have to rely on Embedded Event Manager (EEM) to help us (there's also the **reload in _timeout_** command you should use before starting a tricky configuration process).

{{<note>}}

The EEM policies in this section could be written in Tcl programming language. I've decided, however, to implement them in EEM applets to give you a few examples on what you can achieve without committing yourself to the complexities of Tcl.

{{</note>}}

We'll start by configuring two simple EEM applets that detect configuration changes. One of them is triggered by the **configure terminal** command; the other by the "%SYS-5-CONFIG_I: Configured from ..." *syslog* message (Listing 8). Both applets call a common EEM policy (*ScheduleRollback*) that schedules an automatic rollback.

{{<note>}}

All EEM applets in this section contain debugging messages produced by **action 99.\*** configuration commands. You might want to remove them before deploying this solution in a production environment.

{{</note>}}

{{<cc>}}Listing 8: EEM applets detecting configuration change{{</cc>}}
```
event manager applet DetectManualConfig
 event cli pattern "configure terminal" sync no skip no occurs 1
 action 1.0 policy ScheduleRollback
 action 99.99 syslog priority debugging msg "Detected conf term"
!
event manager applet DetectConfigurationChange
 event syslog pattern "CONFIG_I"
 action 1.0 policy ScheduleRollback
 action 99.99 syslog msg priority debugging "Detected config change"
```

Automatic configuration rollback is triggered with the help of a periodically decrementing counter:

* The *ScheduleRollback* applet sets the *RollbackCounter* to a non-zero value (number of minutes until the automatic rollback plus one).

* The RollbackCountdown applet decrements the *RollbackCounter* once a minute.

* The *TriggerRollback* applet is triggered whenever the *RollbackCounter* reaches value 1 (and is re-enabled after the counter is reset to a value higher than two).

{{<note>}}

See also the *Advanced deployment scenarios* section of the  [*Keep Track of Router Configurations with Configuration Archive*](https://web.archive.org/web/20200808110948/https://learning.nil.com/tips-and-tricks/technical-articles/show/keep-track-of-router-configurations-with-configuration-archive/) (archived) article for a detailed description of this technique.

{{</note>}}

The *TriggerRollback* applet should invoke the automatic rollback only if requested by the operator. To make the rollback conditional, we use yet another counter (*DoRollback*), and the *TriggerRollback* applet simply decrements it, indicating the need for automatic rollback (Listing 9)

{{<cc>}}Listing 9: Scheduling automatic rollback{{</cc>}}
```
event manager applet ScheduleRollback
 event none
 action 1.0 counter name RollbackCounter op set value 3
 action 99.99 syslog priority debugging msg "Rollback scheduled in $_counter_value_remain minutes"
!
event manager applet RollbackCountdown
 event timer cron name RollbackCountdown cron-entry "* * * * *"
 action 1.0 counter name RollbackCounter op dec value 1
 action 99.98 counter name RollbackCounter op nop
 action 99.99 syslog priority debugging msg "Rollback Countdown ... $_counter_value_remain"
!
event manager applet TriggerRollback
 event counter name RollbackCounter entry-val 1 entry-op eq exit-val 2 exit-op gt
 action 1.0 counter name DoRollback op dec value 1
 action 99.99 priority debugging syslog msg "Triggering rollback operation"
```

The last part of the solution is the "user interface":

* *BeginConfigTransaction* applet enables the automatic rollback setting of the *DoRollback* counter to a non-zero value.

* *CommitConfigTransaction* commits the configuration changes and disables the automatic rollback (setting the *DoRollback* counter to zero).

* *RollbackConfigTransaction* is triggered by the *DoRollback* counter and performs the actual rollback.

The *BeginConfigTransaction* and *RollbackConfigTransaction* applets need a working copy of the router configuration. In the simplest implementation, they use **startup-config** (NVRAM), but you could also store the running configuration into a flash file. All three applets are included in Listing 10.

{{<cc>}}Listing 10: Automatic rollback user interface{{</cc>}}
```
event manager applet BeginConfigTransaction
 event none
 action 1.0 syslog msg "Start the write memory command"
 action 1.1 cli command "write memory"
 action 1.2 syslog msg "Configuration transaction started"
 action 2.0 counter name DoRollback op set value 2
!
event manager applet CommitConfigTransaction
 event none
 action 1.0 counter name DoRollback op set value 0
 action 2.0 syslog msg "Configuration transaction committed"
!
event manager applet RollbackConfigTransaction
 event counter name DoRollback entry-val 1 entry-op eq exit-val 1 exit-op gt
 action 1.0 cli command "Configuration rollback triggered"
 action 1.1 cli command "configure replace nvram:startup-config force"
 action 1.2 syslog msg "Configuration rolled back to startup-config"
```

To add icing on the cake, you can define two command aliases (*start* and *commit* in my example) to make it easier for the operators to use the new functionality (Listing 11).

{{<cc>}}Listing 11: Exec-mode aliases{{</cc>}}
```
alias exec start event manager run BeginConfigTransaction
alias exec commit event manager run CommitConfigTransaction
```
