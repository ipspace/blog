---
kb_section: GracefulShutdown
minimal_sidebar: true
pre_scroll: true
title: Automating Graceful Shutdown
date: 2007-12-01 08:00:00+0100
---
If you want a consistent implementation of the reliable graceful shutdown in your network, you have to address the following caveats:

* The network operators shall not be allowed to execute the **reload** command.
* The router configuration modified to enable the graceful shutdown (with the **max-metric router-lsa** command) should not be saved to NVRAM; otherwise, the router will still not be used for packet forwarding after the reload.

The Embedded Event Manager (EEM) applets can help you to fix both issues. You can [disable the **reload** command](/2007/03/can-you-disable-reload-command/) with the TACACS+ command authorization if you use the Authentication, Authorization and Accounting (AAA) framework and a TACACS+ server, or you could define an EEM applet that triggers on the **reload** command and disables it (Listing 5).

{{<cc>}}Listing 5: EEM applet that disables the reload command{{</cc>}}
```
event manager applet noReload
 event cli pattern "^reload" sync no skip yes occurs 1 period 1
 action 1.0 syslog priority informational msg "Reload is disabled"
```

{{<note>}}

It's very important that the **cli pattern** defined in the *noReload* applet contains the beginning-of-line symbol (the caret); otherwise, all configuration commands having the *reload* substring anywhere in them would be disabled.

{{</note>}}

The graceful shutdown process can be automated with another EEM applet that configures the OSPF stub router advertisement and triggers a router reload after a specified time period (Listing 6).

{{<cc>}}Listing 6: Shutdown process{{</cc>}}
```
event manager applet Shutdown
 event none
 action 1.0 cli command "enable"
 action 1.1 cli command "configure terminal"
 action 2.0 cli command "router ospf 1"
 action 2.1 cli command "max-metric router-lsa"
 action 3.0 cli command "event manager applet doReload"
 action 3.1 cli command "event timer countdown time 20"
 action 3.2 cli command "action 1.0 syslog msg shutting-down"
 action 3.3 cli command "action 1.1 reload"
 action 4.0 syslog msg "shutdown has been triggered"
```

{{<note>}}

You can create the *doReload* EEM applet that will trigger the actual reload within the *Shutdown* applet, or you could configure it in advance with the **event none** option and just change the triggering event (highlighted in Listing 6) in the *Shutdown* applet.

{{</note>}}

After defining the *shutdown* alias (with the **alias exec shutdown event manager run Shutdown** configuration command), you can start reloading your router with the **shutdown** command. A sample printout generated with that command is included in Listing 7.

{{<cc>}}Listing 7: Triggering graceful shutdown{{</cc>}}
```
X2#shutdown
X2#
%HA_EM-6-LOG: Shutdown: shutdown has been triggered
%SYS-5-CONFIG_I: Configured from console by vty0
%HA_EM-6-FMS_RELOAD_SYSTEM: fh_io_msg: Policy has requested a system
 reload; -Process= "EEM Server", ipl= 0, pid= 230
%SYS-5-RELOAD: Reload requested  by EEM. Reload Reason: Embedded Event Manager action.
```
