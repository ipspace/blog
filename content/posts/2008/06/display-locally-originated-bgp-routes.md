---
bgp-config_tag: show
date: 2008-06-18 07:28:00.001000+02:00
series: bgp-config
tags: [ command line interface, BGP, show filters ]
title: Display Locally Originated BGP Routes
url: /2008/06/display-locally-originated-bgp-routes/
rescued: 2026-12-18 08:00:00
---
Displaying the BGP routes originated in the local AS is simple: you just filter the BGP table with a regular expression matching an empty AS path. Displaying routes originated by the local router is tougher. You could use the fact that the local routes have the weight set to 32768:

``` code
PE-A#show ip bgp quote-regexp "^$" | inc Network|32768
   Network          Next Hop            Metric LocPrf Weight Path
*> 10.0.1.1/32      0.0.0.0                  0         32768 i
```

This would work if you don't play with BGP weights in **network** statements. If you've changed the weights, you should filter the routes based on the BGP next-hop: locally originated routes have the next-hop 0.0.0.0 and all other routes should have a non-zero BGP next-hop. To filter BGP routes based on the next-hop you have to:
<!--more-->
- Define an **access-list** that matches desired next-hop (0.0.0.0)
- Define a **route-map** that uses the **access-list** to match IP next hop.
- Display BGP routes matched by a **route-map**.

A sample configuration and **show** command printout is included below:

``` code
ip access-list standard AllZeros
 permit 0.0.0.0
!
route-map NextHopSelf permit 10
 match ip next-hop AllZeros

PE-A#show ip bgp route-map NextHopSelf | begin Network
   Network          Next Hop            Metric LocPrf Weight Path
*> 10.0.1.1/32      0.0.0.0                  0         32768 i
```

To make this command simpler to use, define an alias: **alias exec mybgp show ip bgp route-map NextHopSelf | begin Network**.

{{<ct3_rescue>}}

Cisco IOS has no **show** command that would display the BGP routes originated by the local router. You could use the fact that these routes usually have the weight set to 32768 (unless you reset it with a **route-map**) and use the **show ip bgp \| include 32768\_\[i?\]** show filter to display them. This solution requires that the router generates the whole BGP routing table and filters the printout, which could be a slow operation on a router with full Internet routing.

It's probably much better to rely on the fact that the locally-originated routes have no BGP next-hop unless you've manually set it with the **set ip next-hop** command within a **route-map** used in **network route-map** or **redistribute route-map** router configuration command. BGP routes with no next-hop can be matched with a **route-map** using **match ip next-hop** option that matches the next-hop 0.0.0.0. This route-map is then used to filter the BGP table in the **show ip bgp route-map** command. The configuration of the route-map and associated IP access-list is shown in the following printout:

```
route-map LocalBGPRoutes permit 10
 match ip next-hop AllZero
!
ip access-list standard AllZero
 permit 0.0.0.0
!
alias exec localbgp show ip bgp route-map LocalBGPRoutes
```

After configuring a handy alias, you can display the locally-originated BGP routes with a simple **localbgp** command:

```
RTR#localbgp
BGP table version is 12, local router ID is 10.0.1.1
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal,
              r RIB-failure, S Stale
Origin codes: i - IGP, e - EGP, ? - incomplete

   Network          Next Hop            Metric LocPrf Weight Path
*> 10.0.1.1/32      0.0.0.0                  0         32768 i
*> 10.2.17.0/24     0.0.0.0                  0         32768 ?
```
