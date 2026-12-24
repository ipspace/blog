---
date: 2018-04-27T08:22:00.000+02:00
tags: [ automation, Ansible ]
title: Avoid Write-Only Code
url: /2018/04/avoid-write-only-code/
---
You probably know that fantastic feeling when you think your newly-discovered tool is a Hammer of Thor, capable of solving every problem (or at least crashing through it). I guess you're also familiar with that sinking feeling when you're trying to use your beloved hammer to whitewash a bikeshed.

Not surprisingly, the cruder the tool is, the quicker you'll hit its limits, like when you try to do data processing in Jinja2 (hint: don't).
<!--more-->
Just to give you an idea what I'm talking about: this is how I "solved" the generation of don't care bits in IOS access lists:

``` code
{% set allone = "255.255.255.255" | ipaddr('int') %}
ip access-list extended LocalPrefixes
{% for intf in interfaces %}
  {% set netmask = intf.prefix | ipaddr('netmask') 
                               | ipaddr('int') %}
  {% set invmask = (allone - netmask) | ipaddr('address') %}
  {% set prefix = intf.prefix | ipaddr(0) %}
  permit {{prefix | regex_replace('/.*','') }} {{invmask}}
{% endfor %}
```

Although I [explained how it worked a while ago](https://my.ipspace.net/bin/list?id=Ansible#JINJA2) (watch the *IP Address Handling* video), I would be hard-pressed to figure it out today.

Here's another gem I received from an attendee of the [Building Network Automation Solutions](https://www.ipspace.net/Building_Network_Automation_Solutions) online course:

``` code
{% set jq = "[?name=='" + p.port + "'].{ myip: ip, peer: peer }" %}
{% set el = ports | json_query(jq) %}
{% set peer_ip = hostvars[el.0.peer] | json_query('ports[*].ip') | ipaddr(el.0.myip) %}
```

When reviewing his solution, I told him that...

> That is [write-only code](https://web.archive.org/web/20180419132651/http://www.catb.org/jargon/html/W/write-only-language.html) (archived). Good luck trying to remember what you did when you have to fix the template in 6 months. It might be way better to write a custom Jinja2 filter to do the lookups.

{{<note>}}I've been programming in Perl for decades, so it's easy for me to recognize write-only code.{{</note>}}

Not surprisingly, this is what I got back a few days later:

> You are of course right. I spent a good 5 minutes deciphering this today.

Long story short: whenever your Jinja2 templates or Ansible playbooks start getting complex, it's time to find someone with Python skills and ask her to write a custom Jinja2 filter or Ansible module... assuming you don't want to open that particular can of worms. Of course, you can do it yourself if you're so inclined.

Speaking of custom Jinja2 filters: I [covered them](https://my.ipspace.net/bin/list?id=AnsibleOC#EXTEND) in the [Ansible for Networking Engineers](https://www.ipspace.net/Ansible_for_Networking_Engineers) webinar and online course, and [Mat Wood](https://www.ipspace.net/Author:Mat_Wood) explained how [Facebook uses them in their configuration management projects](https://my.ipspace.net/bin/list?id=NetAutSol&module=6#M6S2) in [Building Network Automation Solutions](https://www.ipspace.net/Building_Network_Automation_Solutions) online course.
