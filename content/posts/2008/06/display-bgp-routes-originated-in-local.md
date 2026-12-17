---
bgp-config_tag: show
date: 2008-06-10 06:44:00.001000+02:00
series: bgp-config
tags: [ command line interface, BGP, show filters ]
title: Display BGP Routes Originated in the Local AS
url: /2008/06/display-bgp-routes-originated-in-local/
---
The easiest way to display BGP routes originating in the local autonomous system is to use the regular expression **^$** (empty AS-path) in the **show ip bgp regexp** command, for example:

``` code
PE-A#show ip bgp regexp ^$
BGP table version is 10, local router ID is 10.0.1.1
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal,
              r RIB-failure, S Stale
Origin codes: i - IGP, e - EGP, ? - incomplete

   Network          Next Hop            Metric LocPrf Weight Path
*> 10.0.1.1/32      0.0.0.0                  0         32768 i
r>i10.0.1.2/32      10.0.1.2                 0    100      0 i
```

If you want to apply a show filter to the printout of this command, you have to use the **quote-regexp** variant; otherwise the rest of the line is interpreted as regular expression. To skip the header explaining the BGP status code (we know them by heart by now, don't we?), use ...
<!--more-->
``` code
PE-A#show ip bgp quote-regexp "^$" | begin Network
   Network          Next Hop            Metric LocPrf Weight Path
*> 10.0.1.1/32      0.0.0.0                  0         32768 i
r>i10.0.1.2/32      10.0.1.2                 0    100      0 i
```

... and end with the eye candy -- define this command as an alias: **alias exec localbgp show ip bgp quote-regexp \"^$\" | begin Network**.
