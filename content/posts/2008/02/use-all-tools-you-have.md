---
bgp-config_tag: policy
date: 2008-02-21 07:33:00.003000+01:00
series: bgp-config
tags: [ BGP ]
title: Use All the Tools You Have
url: /2008/02/use-all-tools-you-have/
---
BGP implementation on Cisco IOS gives you a number of filtering options, including prefix filters, AS path filters and route maps. While it might be tempting to learn just the most versatile tool available (route maps) and discard all the others, judicious use of all available tools can simplify your router configurations.

For example, an Internet Service Provider might want to filter incoming updates received from the customers to ensure they're not advertising transit routes and advertise only IP prefixes they actually own. Inbound route maps might also be needed to attach BGP communities to inbound routes or set BGP attributes (for example, local preference) based on communities attached to incoming routing updates.
<!--more-->
You can perform all these tasks with **route-maps**, but then you'd probably have to create a dedicated **route-map** for each customer (as the inbound prefix filter has to be customer-specific). Changing your routing policies or community definitions would require changing a lot of route maps.

{{<note update>}}Update 21-feb-08@15:39: distribute lists and prefix lists can't coexist (they cannot be configured in the same direction on the same neighbor){{</note>}}

On the other hand, if you use all the filters available in the BGP routing process, you could:

- Use **neighbor filter-list in** to check the [customer-specific AS path requirements](/2008/02/as-path-based-filter-of-customer-bgp/);
- Use **neighbor prefix-list in** to filter customer prefixes, reject too long prefixes or prefixes not belonging to the customer;
- Use **neighbor route-map in** to drop prefixes belonging to your own address space, implement various routing policies and set BGP communities.

{{<note info>}}The solution scales even better if you configure common filters (**route-map in** and **filter-list in** in our scenario) in a [BGP peer session template](/2008/01/bgp-essentials-peer-session-templates/).{{</note>}}
