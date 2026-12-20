---
kb_section: ConfigArchive
minimal_sidebar: true
pre_scroll: true
title: Advanced Deployment Scenarios
date: 2007-01-01 08:00:00+0100
---
Using a remote server as a file store for your routers is just the most basic integration of the Configuration Archive function into your network management framework. If you use traditional file transfer protocols (TFTP, FTP, RCP or SCP), that's also the maximum you can get, but if you use HTTP or HTTPS transport, the possibilities are virtually unlimited.

Once you've configured your web server to implement PUT requests with server-side scripts, the routers can request execution of those scripts when archiving their configuration. For example, the configuration in Listing 5 would execute the server-side script */config/save.php* with two parameters: the parameter **host** would be equal to the router's host name and the parameter **version** would contain the backup version number preceded by a dash (the backup version is always appended to the **path** parameter).

{{<cc>}}Listing 5: Using server-side scripts for configuration archive{{</cc>}}
```
archive
 path http://WebServer/config/save.php?host=$h&version=
```

{{<note>}}

You have to use the escape sequence Ctrl-V,? to enter a question mark into a configuration command.

{{</note>}}

The server-side script receiving the archived router configuration can simply store it into a text file, store it into an SQL database, possibly annotated with a list of differences from the previously saved configurations, or submit it to a Git repository.

You can also combine Configuration Archive with IOS Embedded Event Manager (EEM) to do a periodic Configuration Archive at preset times of low network activity (if you configure periodic Configuration Archive with the **time-period** command, it might start building the running configuration when your router is most busy). The simplest EEM applet to achieve that is a [*cron*](https://rootr.net/man/man/crontab/5)-based applet that executes the **archive configuration** every day at a fixed time (the example in Listing 6 would do the archive every morning at 1 AM).

{{<cc>}}Listing 6: Cron-based configuration archive{{</cc>}}
```
event manager applet ArchiveConfiguration
 event timer cron name ArchiveConfiguration cron-entry "0 1 * * *"
 action 1.0 cli command "archive config"
```

If you store the router configurations in a remote file store (you're not using *PUT scripts* as described above), you'd probably want to archive the router configuration only if something has actually changed. While this can easily be achieved with the EEM Tool Command Language (Tcl), not everyone is very fluent in that scripting language, so you might appreciate a solution with EEM applets (which does require a bit of creative gymnastics around the limitations of EEM applets):

1. Whenever a router configuration is changed, the router generates a *syslog* message containing the -CONFIG\_ substring. An EEM applet (*ConfigChange* applet in Listing 7) is run whenever such a *syslog* message is detected and sets the *ConfigCounter* EEM counter to two.
2. At predefined times, a *cron*-based EEM applet (*DailyConfigCheck* applet in Listing 7) decreases the *ConfigCounter* by one.

{{<note>}}

If there has been a configuration change in the previous time interval, the counter would be decreased to one; otherwise it would be decreased to zero (a counter value cannot go below zero).

{{</note>}}

3. A third EEM applet (*ArchiveModifiedConfig* applet in Listing 7) triggers on *ConfigCounter* transition from two to one (which only happens if the configuration has been changed) and starts the archiving process.

The complete set of EEM applets is shown in Listing 7. A very similar set of EEM applets could store the modified configurations a few minutes after the last change has been made.

{{<cc>}}Listing 7: Archive the router configuration if it has been changed in the last 24 hours{{</cc>}}
```
event manager applet ConfigChange
 event syslog pattern "-CONFIG_"
 action 1.0 counter name ConfigCounter op set value 2
!
event manager applet DailyConfigCheck
 event timer cron name DailyConfigCheck cron-entry "0 1 * * *"
 action 1.0 counter name ConfigCounter op dec value 1
!
event manager applet ArchiveModifiedConfig
 event counter name ConfigCounter entry-val 1 entry-op eq exit-val 1 exit-op gt
 action 1.0 cli command "archive config"
 action 2.0 syslog msg "Modified configuration archived "
```
