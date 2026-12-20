---
kb_section: ConfigReplace
minimal_sidebar: true
pre_scroll: true
title: In-Depth Look at Configuration Rollback
date: 2007-03-01 08:00:00+0100
---
The Configuration Rollback feature relies on the _Contextual Configuration Diff_ feature to identify changes between the running configuration and the target one. As Cisco IOS is [not perfect in identifying differences between two router configurations](/kb/Internet/ConfigDiff/), the Configuration Rollback has built-in safety measures:

* Configuration rollback is attempted in multiple passes, in each pass identifying the differences and thus gradually bringing the configuration toward the target one.

{{<note>}}

As the router has to generate running configuration in each pass, the configuration rollback might take a long time on a heavily loaded router with a large configuration.

{{</note>}}

* The rollback process is stopped after the fifth pass, potentially leaving the router configuration in a partially recovered state.

For example, [as described in a previous article](/kb/Internet/ConfigDiff/), Contextual Configuration Diff is not very good in generating commands needed to change the order of lines in an IP access list. The Configuration Rollback process handles this situation (as well as most other order-dependent configuration constructs) very gracefully -- when faced with a changed access list (Table 1), it deletes the access list in the first pass and recreates it in the second pass

{{<cc table>}}Table 1: Access list change{{</cc>}}

<table class="fmtTable">
<tr><th>Startup configuration</th><th>Running configuration</th></tr>
<tr><td><pre><code>ip access-list extended Test
 <strong>permit tcp any host 10.0.0.2</strong>
<strong> deny   tcp any any eq smtp</strong>
 permit tcp any any eq www
 permit tcp any any established
 deny   ip any any log</code></pre></td><td><pre><code>ip access-list extended Test
 <strong>deny   tcp any any eq smtp</strong>
<strong> permit tcp any host 10.0.0.2</strong>
 permit tcp any any eq www
 permit tcp any any established
 deny   ip any any log</code></pre></td></tr>
</table>

{{<cc>}}Listing 4: Access list rollback{{</cc>}}
```
fw#configure replace nvram:startup-config list force
!Pass 1
!List of Commands:
no ip access-list extended Test
end

!Pass 2
!List of Commands:
ip access-list extended Test
 permit tcp any host 10.0.0.2
 deny tcp any any eq smtp
 permit tcp any any eq www
 permit tcp any any established
 deny ip any any log
end

Total number of passes: 2
Rollback Done
```

{{<note>}}

The **force** option of the **configure replace** command eliminates all user prompting.

{{</note>}}
