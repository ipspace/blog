---
kb_section: ConfigReplace
minimal_sidebar: true
pre_scroll: true
title: Rollback Failures
date: 2007-03-01 08:00:00+0100
---
Since the Contextual Configuration Diff feature is not aware that the **policy-map** commands are order-dependent, one would expect the configuration rollback to have a problem with the **class** statement reordering in a **policy-map**. Indeed, the reordering is not identified, and thus the configuration rollback is incomplete. Consider, for example, the configuration snippets in Table 2: as the classes have been reordered, all web traffic toward the server will be treated the same as Internet web surfing. However, the configuration rollback does not identify any changes and does not fix the **policy-map** configuration (Listing 5).

{{<cc table>}}Table 2: Policy map change{{</cc>}}

<table class="fmtTable">
<tr><th>Startup configuration</th><th>Running configuration</th></tr>
<tr><td><pre><code>Policy-map Shaping
 class TrafficToServer
  set precedence 3
 class WWW
  set precedence 0
  police rate percent 50
    conform-action transmit
    exceed-action drop</code></pre></td><td><pre><code>policy-map Shaping
 class WWW
  set precedence 0
  police rate percent 50
    conform-action transmit
    exceed-action drop
 class TrafficToServer
  set precedence 3</code></pre></td></tr>
</table>

{{<cc>}}Listing 5: Policy map rollback{{</cc>}}
```
fw#configure replace nvram:startup-config list force
Total number of passes: 0
Rollback Done
```

When faced with IOS configuration that cannot be changed (for example, the IP Service Level Agreement -- SLA -- configuration in Table 3), configuration rollback fares a lot better. It aborts the rollback process after five passes and gives you the list of commands it has attempted to execute in the last pass (Listing 6). You can then use the command list to fix the remaining configuration changes manually.

{{<note update>}}
**2026-12-20:** The *configuration replace* functionality has become much more reliable since I wrote the original article, but there are still [exceptions it cannot handle](/2026/11/cisco-ios-crypto-replace/).
{{</note>}}

{{<cc table>}}Table 3: IP SLA change{{</cc>}}

<table class="fmtTable">
<tr><th>Startup configuration</th><th>Running configuration</th></tr>
<tr><td><pre><code>ip sla 1
 <strong>icmp-echo 1.2.3.4</strong>
<strong> timeout 3</strong>
ip sla schedule 1 life forever start-time now</code></pre></td><td><pre><code>ip sla 1
 <strong>icmp-echo 2.3.4.5</strong>
<strong> timeout 6</strong>
ip sla schedule 1 life forever start-time now</code></pre></td></tr>
</table>

{{<cc>}}Listing 6: Configuration rollback aborts when unable to change IP SLA configuration in five passes{{</cc>}}
```
fw#configure replace nvram:startup-config list force
Entry already running and cannot be modified
        (only can delete (no) and start over)
        (check to see if the probe has finished exiting)

… text deleted …

!Pass 1
!List of Commands:
ip sla 1
 no icmp-echo 2.3.4.5
 no timeout 6
ip sla 1
 icmp-echo 1.2.3.4
 timeout 3
end

… text deleted …

The rollback configlet from the last pass is listed below:
********
!List of Commands:
ip sla 1
 no icmp-echo 2.3.4.5
 no timeout 6
ip sla 1
 icmp-echo 1.2.3.4
 timeout 3
end
********
Rollback aborted after 5 passes
```
