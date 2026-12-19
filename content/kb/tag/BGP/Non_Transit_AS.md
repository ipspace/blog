---
kb_section: BGP
minimal_sidebar: true
pre_scroll: true
title: (Non)Transit Autonomous System
url: /kb/tag/BGP/Non_Transit_AS/
date: "2008-10-29 07:00:00"
tags: [ BGP ]
series: multihoming
multihoming_tag: bgp
---
An autonomous system (AS) is a collection of IP networks and routers under the control of an entity that presents a common routing policy to the Internet ([Wikipedia](https://en.wikipedia.org/wiki/Autonomous_system_(Internet)), see also [RFC 1930](https://tools.ietf.org/html/rfc1930#page-2)). In the Internet ([Wikipedia](https://en.wikipedia.org/wiki/Internet)), an AS is usually a network of a Service Provider (SP), including all customers without their own AS, or a multi-homed end customer connected to multiple SPs.
<!--more-->
A *transit* autonomous system is a network that is passing transit traffic (traffic not originated nor terminated in the network) between remote autonomous systems. A *non-transit* AS is a network that transports only traffic originating or terminating on an IP host (or server) within the network.

{{<figure src="/kb/tag/BGP/TransitAS.png" caption="Transit and non-transit autonomous systems">}}

### Non-Transit AS Design

End-customers having multiple connections to the Internet usually use Border Gateway Protocol (BGP, [Wikipedia](https://en.wikipedia.org/wiki/Border_Gateway_Protocol)) to exchange routing information with their Service Providers.

{{<note info>}}

See the [Small Site Multihoming](/kb/Internet/MH_SOHO/) and [Redundant Small Site Multihoming](/kb/Internet/MH_Redundancy/) articles for a solution that does not need BGP

{{</note>}}

Unless agreed otherwise, ISPs provide full Internet routing to the end customers; the end customers then select the best routes and decide whether to send outbound traffic to one ISP or another. If the customer has multiple Internet-facing routers, these routers have to exchange the best paths (usually across an Internal BGP session) to build a consistent picture of their local Internet topology.

{{<figure src="/kb/tag/BGP/MultihomedSetup.png" caption="Multihomed end customer receiving full Internet routing">}}

{{<note>}}

The customers cannot reliably influence the flow of the return traffic; the final decisions on the return traffic flow are made by the ISPs

{{</note>}}

If an end-customer implements no output filters on the BGP-speaking routers, the best paths selected by the end-customer's routers will be advertised back to the ISPs due to the default BGP route propagation mechanisms. Most ISPs use inbound route filters on the BGP connections with their customers, so you might not be able to observe the results of transit route propagation across an end-user network. However, when faced with a lax ISP, the end users might inadvertently become a transit AS.

{{<figure src="/kb/tag/BGP/FullRoutingLeakage.png" caption="Without outbound filters, the customer becomes a transit AS">}}

If you're an end customer, you should always take the necessary precautions to prevent route leakage across your autonomous system; the proper means of doing that is to implement outbound BGP filters that pass only local routes (prefixes assigned to you by an Regional Internet Registry ([Wikipedia](https://en.wikipedia.org/wiki/Regional_Internet_Registry)) and originated in your AS). If your AS system does not advertise transit routes, the routers in neighboring AS (using solely BGP information to make their routing decisions) will not propagate transit traffic toward your AS.

{{<figure src="/kb/tag/BGP/NonTransitExchange.png" caption="Outbound filters advertise only the local prefixes">}}

### Implementing Non-Transit Autonomous System

A non-transit AS is usually implemented with route filters on all external BGP (EBGP) connections. At the very minimum, as described in the [design section](#non-transit-as-design), these filters should pass the routes originated in the non-transit AS and drop all other routes. A more complete implementation would also filter outbound IP prefixes to ensure that your AS is advertising only those prefixes that were assigned to you by your [RIR](https://en.wikipedia.org/wiki/Regional_Internet_Registry).

#### Simple AS-Path Filters

On a router running Cisco IOS, use the following commands to implement the desired route filters:

- Define an AS-path access list (a filter acting on the contents of the AS path attribute of BGP routes) that permits only routes originated in local AS (routes with empty AS path):

```
ip as-path access-list 1 permit ^$
```

- Apply the AS-path access list as an outbound filter on all external BGP connections with the **neighbor filter-list out** command:

```
router bgp 65000
 neighbor 10.1.1.1 description ISP-A
 neighbor 10.1.1.1 filter-list 1 out
 neighbor 10.2.2.2 description ISP-B
 neighbor 10.2.2.2 filter-list 1 out
```

#### Outbound Prefix Filters

Every autonomous system in the Internet should originate only those prefixes that were assigned to it by a [RIR](https://en.wikipedia.org/wiki/Regional_Internet_Registry). A failure to implement proper filters on the end-user and/or the ISP side can lead to [unintentional accidents with global reach](https://web.archive.org/web/20080919011310/http://www.renesys.com/blog/2005/12/internetwide_nearcatastrophela.shtml) (archived) or even [malicious attacks](/2008/02/building-customer-resilient-bgp/) like the one [launched on YouTube in February 2008](https://www.ripe.net/news/study-youtube-hijacking.html).

On Cisco IOS, IP prefixes can be filtered in outbound BGP advertisements with the *prefix-list* feature:

- Create an **ip prefix-list** that exactly matches those prefixes you want to advertise (there should be no range matches with **ge** or **le** keywords). For example, if you want to advertise 10.0.8.0/22 and 10.0.10.0/24, your prefix list should look like this:

```
ip prefix-list MyPublicPrefixes seq 5 permit 10.0.8.0/22
ip prefix-list MyPublicPrefixes seq 10 permit 10.0.10.0/24
```

- Apply the **ip prefix-list** to outbound EBGP updates with the **prefix-list out** router configuration command, for example:

```
router bgp 65000
 neighbor 10.1.1.1 prefix-list MyPublicPrefixes out
 neighbor 10.2.2.2 prefix-list MyPublicPrefixes out
```

#### Inbound Prefix Filters

An autonomous system should actively protect its address space from outside spoofing attempts. For example, if your AS accepts a very specific BGP route (for example, a host route) for an IP address in your own address space, the intruder can redirect all the traffic for that specific host (or server) from your own AS to an external IP host.

Like with the outbound prefix filters, the **ip prefix-list** should be used on a router running Cisco IOS to protect the address space of the AS. When used in the public Internet, the same *prefix-list* should also drop all prefixes from the [private IP address space](https://en.wikipedia.org/wiki/Private_network). The inbound *prefix-list* should drop all prefixes belonging to the specified address space regardless of their subnet mask (using the **le 32** keyword).

For example, if your AS has been assigned IP prefixes 10.0.8.0/22 and 10.0.10.0/24, the inbound **ip prefix-list** should start with the following **deny** statements:

```
ip prefix-list ProtectMyPrefixes seq 5 deny 10.0.8.0/22 le 32
ip prefix-list ProtectMyPrefixes seq 10 deny 10.0.10.0/24 le 32
```

Optionally, you could add entries that would drop all private IP addresses:

```
ip prefix-list ProtectMyPrefixes seq 20 deny 10.0.0.0/8 le 32
ip prefix-list ProtectMyPrefixes seq 21 deny 172.16.0.0/12 le 32
ip prefix-list ProtectMyPrefixes seq 22 deny 192.168.0.0/16 le 32
```

The last entry in the *prefix-list* should permit all other IP prefixes (like an *access-list* a *prefix-list* has an implicit *deny all* at the end):

```
ip prefix-list ProtectMyPrefixes seq 30 permit 0.0.0.0/0 le 32
```

The **ip prefix-list** is applied to inbound BGP updates with the **neighbor prefix-list in** router configuration command.

```
router bgp 65000
 neighbor 10.1.1.1 prefix-list ProtectMyPrefixes in 
 neighbor 10.2.2.2 prefix-list ProtectMyPrefixes in
```

<!--
Source code of the diagrams (SVG generator, recreated in December 2026)

#!/usr/bin/env python3
#
# Figures for "(Non)Transit Autonomous System" (netlab graph look).
# Generate the SVG files, then convert them to PNG:
#
#   python3 non-transit-as-figures.py .
#   for f in TransitAS MultihomedSetup FullRoutingLeakage NonTransitExchange; do
#     rsvg-convert -z 1.5 $f.svg -o $f.png; done
#
import sys

ORANGE, GREY, BORDER = '#ff9f01', '#e8e8e8', '#b0b0b0'
RED, BLUE, BROWN, GREEN = '#b22222', '#1f5fa8', '#613913', '#2e7d32'
FONT = "'Source Sans Pro','Source Sans 3','Helvetica Neue',Helvetica,Arial,sans-serif"
W = 1000
RX, RY = 74, 36
COLORS = {'red': RED, 'blue': BLUE, 'brown': BROWN, 'green': GREEN}

def svg(body, height):
  o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" '
       f'viewBox="0 0 {W} {height}" font-family="{FONT}">', '<defs>']
  for name, col in COLORS.items():
    o.append(f'<marker id="a-{name}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" '
             f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{col}"/></marker>')
  o += ['</defs>', f'<rect x="0" y="0" width="{W}" height="{height}" fill="white"/>']
  return '\n'.join(o + body + ['</svg>'])

def box(x, y, w, h, label, fill=GREY):
  return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{BORDER}" stroke-width="2"/>',
          f'<text x="{x+12}" y="{y+26}" font-size="20" fill="#333">{label}</text>']

def node(p, name, sub=''):
  x, y = p
  o = [f'<ellipse cx="{x}" cy="{y}" rx="{RX}" ry="{RY}" fill="{ORANGE}" stroke="black" stroke-width="2"/>']
  if sub:
    o += [f'<text x="{x}" y="{y-4}" font-size="22" font-weight="bold" text-anchor="middle">{name}</text>',
          f'<text x="{x}" y="{y+20}" font-size="16" font-weight="bold" text-anchor="middle">{sub}</text>']
  else:
    o.append(f'<text x="{x}" y="{y+8}" font-size="22" font-weight="bold" text-anchor="middle">{name}</text>')
  return o

def host(p, label):
  x, y = p
  return [f'<rect x="{x-40}" y="{y-24}" width="80" height="48" rx="6" fill="white" stroke="#555" stroke-width="2"/>',
          f'<text x="{x}" y="{y+6}" font-size="17" text-anchor="middle">{label}</text>']

def cloud(p, label):
  x, y = p
  bumps = [(-70, 4, 34), (-35, -22, 38), (10, -28, 38), (55, -16, 34), (80, 8, 30), (35, 20, 36), (-20, 22, 34)]
  o = [f'<circle cx="{x+dx}" cy="{y+dy}" r="{r}" fill="white" stroke="#888" stroke-width="2"/>' for dx, dy, r in bumps]
  o += [f'<circle cx="{x+dx}" cy="{y+dy}" r="{r-2}" fill="white"/>' for dx, dy, r in bumps]
  o.append(f'<text x="{x}" y="{y+8}" font-size="22" text-anchor="middle" fill="#333">{label}</text>')
  return o

def link(a, b):
  return [f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#555" stroke-width="3"/>']

def arrow(points, color, width=4, dash='', both=False):
  d = 'M' + ' L'.join(f'{x},{y}' for x, y in points)
  start = f'marker-start="url(#a-{color})"' if both else ''
  dash = f'stroke-dasharray="{dash}"' if dash else ''
  return [f'<path d="{d}" fill="none" stroke="{COLORS[color]}" stroke-width="{width}" {dash} {start} '
          f'marker-end="url(#a-{color})" stroke-linejoin="round"/>']

def text(x, y, lines, color='#333', size=17, anchor='middle', bold=True):
  w = ' font-weight="bold"' if bold else ''
  return [f'<text x="{x}" y="{y+k*(size+4)}" font-size="{size}" text-anchor="{anchor}" fill="{COLORS.get(color, color)}"{w}>{l}</text>'
          for k, l in enumerate(lines)]

def seg(a, b, off, t0=0.25, t1=0.75):
  """Segment from fraction t0 to t1 of a->b, shifted sideways by off (positive = left of travel)."""
  dx, dy = b[0] - a[0], b[1] - a[1]
  n = (dx * dx + dy * dy) ** 0.5
  nx, ny = dy / n * off, -dx / n * off
  return [(round(a[0] + dx * t + nx), round(a[1] + dy * t + ny)) for t in (t0, t1)]

# Figure 1: transit versus non-transit AS
def transit_as():
  X, T1, T2, Y = (130, 150), (420, 150), (640, 150), (870, 150)
  C, H = (420, 390), (420, 480)
  o = box(20, 70, 220, 160, 'AS 65101') + box(290, 70, 480, 160, 'Transit AS (ISP)')
  o += box(780, 70, 200, 160, 'AS 65102') + box(310, 300, 330, 260, '')
  o += text(322, 545, ['Non-transit AS 65000'], '#333', size=20, anchor='start', bold=False)
  o += link(X, T1) + link(T1, T2) + link(T2, Y) + link(T1, C) + link(C, H)
  o += arrow([(X[0], X[1]-RY-8), (X[0], 46), (Y[0]+40, 46), (Y[0]+40, Y[1]-RY+2)], 'red')
  o += text(W/2, 38, ['transit traffic between remote autonomous systems'], 'red')
  o += arrow([(X[0], X[1]+RY+8), (X[0], 265), (330, 265), (330, H[1]), (H[0]-48, H[1])], 'green', both=True)
  o += text(296, 350, ['traffic to and from', 'local hosts only'], 'green', anchor='end')
  o += node(X, 'X1') + node(T1, 'T1') + node(T2, 'T2') + node(Y, 'Y1') + node(C, 'C1')
  o += host(H, 'server')
  return svg(o, 580)

# Figures 2-4: multihomed end customer
IA, IB, C1, C2, NET = (200, 220), (800, 220), (330, 430), (670, 430), (500, 80)

def customer():
  o = box(150, 350, 700, 210, '')
  o += text(162, 545, ['AS 65000 (end customer)'], '#333', size=20, anchor='start', bold=False)
  o += link(NET, IA) + link(NET, IB) + link(IA, C1) + link(IB, C2)
  o += arrow([(C1[0]+RX+6, C1[1]), (C2[0]-RX-6, C2[1])], 'blue', width=3, dash='4,5', both=True)
  o += text(W/2, C1[1]-12, ['IBGP'], 'blue', bold=False)
  return o + cloud(NET, 'Internet')

def routers():
  return node(IA, 'ISP-A', '10.1.1.1') + node(IB, 'ISP-B', '10.2.2.2') + node(C1, 'C1') + node(C2, 'C2')

def multihomed():
  o = customer()
  o += arrow(seg(IA, C1, -28), 'brown') + arrow(seg(IB, C2, 28), 'brown')
  o += text(190, 325, ['full Internet routing'], 'brown', anchor='end')
  o += text(810, 325, ['full Internet routing'], 'brown', anchor='start')
  o += text(W/2, 500, ['C1 and C2 exchange their best paths over IBGP'], 'blue', bold=False)
  return svg(o + routers(), 580)

def leakage():
  o = customer()
  # routes from ISP-A leak through AS 65000 to ISP-B
  o += arrow(seg(IA, C1, 28), 'brown') + arrow(seg(C2, IB, 28), 'brown')
  o += text(W/2, 290, ['ISP-A routes advertised to ISP-B', '(no outbound filter)'], 'brown')
  # transit traffic from ISP-B through AS 65000 to ISP-A
  b1, b2 = seg(IB, C2, 28, 0.25, 0.85)
  a1, a2 = seg(C1, IA, 28, 0.15, 0.75)
  o += arrow([b1, b2, (C2[0]+30, 495), (C1[0]-30, 495), a1, a2], 'red')
  o += text(W/2, 520, ['transit traffic across AS 65000'], 'red')
  o += text(900, 300, ['lax ISP-B accepts', 'the leaked routes'], 'red', size=16)
  return svg(o + routers(), 580)

def non_transit():
  o = customer()
  o += arrow(seg(C1, IA, -28), 'green') + arrow(seg(C2, IB, 28), 'green')
  o += text(W/2, 270, ['outbound filters on C1 and C2:', 'only 10.0.8.0/22 and 10.0.10.0/24',
                       'are advertised to ISP-A and ISP-B'], 'green')
  o += text(W/2, 500, ['no transit routes, no transit traffic'], 'green')
  return svg(o + routers(), 580)

FIGURES = {'TransitAS': transit_as(), 'MultihomedSetup': multihomed(),
           'FullRoutingLeakage': leakage(), 'NonTransitExchange': non_transit()}

for name, content in FIGURES.items():
  with open(f'{sys.argv[1]}/{name}.svg', 'w') as f:
    f.write(content)
-->
