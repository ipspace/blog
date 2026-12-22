---
date: 2014-03-25T08:18:00.000+01:00
tags: [ IPv6, data center ]
title: Facebook Is Close to Having an IPv6-Only Data Center
url: /2014/03/facebook-is-close-to-having-ipv6-only/
---
Whenever I mention the idea of [IPv6-only data centers](https://www.ipspace.net/IPv6-Only_Data_Centers), I get the usual question: "*Sounds great, but is anyone actually using it?*" So far, my answer was: "*Yeah, I know* [*a great guy in Norway*](https://toreanderson.no/) *that runs this in production.*" As of last week, the answer is way more persuasive: "*Facebook is almost there.*"
<!--more-->
**Background**: Paul Saab from Facebook [had a great presentation](https://www.facebook.com/groups/2234775539/10152303014725540/) during last week's [V6 World Congress](https://www.uppersideconferences.com/v6world2014/v6world2014introduction.html) describing Facebook's IPv6 deployment plans and the gotchas they encountered on the way.

**Why**: They ran out of RFC 1918 address space in their data center (that's a nice problem to have). IPv6 was the only way forward. Also, they wanted to encourage developers to stop writing IPv4-only code (and taking IPv4 away seems to be the only way to do that).

**How**: They decided an IPv6-only data center is the way to go. It's much easier to handle two protocols at the edge (where they have load balancers anyway) than throughout the data center.

**Problems**: Plenty of them, from switches falling back to process switching (lovely, isn't it?) to TCAM limits ([told you](/2012/12/ipv6-prefixes-longer-than-64-might-be/)), software crashes, BGP problems, Linux kernel cache trashing, *glibc* and *curl* errors... The usual when you're the first one pushing the envelope.

**How far did they get**: They had IPv6 throughout the data center in 2011. All hosts support IPv6 now; 75% of internal traffic (including 100% of *memcached* traffic) is already IPv6.

**What next**: Plans to remove IPv4 from the first clusters by the end of 2014.

**Why does it matter**: Facebook proved *it can be done* at scale, and discovered (and helped fix) a lot of bugs along the way. Everyone might eventually have a slightly easier transition to IPv6 because of their efforts. Thank you!

**Related technical details**: Watch the [IPv6-only data center videos](https://my.ipspace.net/bin/list?id=IPv6DC#Videos) (free) and [other IPv6 webinars](https://www.ipspace.net/IPv6).
