---
date: 2008-10-21 07:00:00+02:00
tags: [ RIP ]
title: RIP Interface Summaries Cause Routing Loops
lastmod: 2026-12-23 09:24:00+01:00
---
{{<ct3_rescue>}}

When a RIP summary address is configured on an interface with the **ip** **summary-address rip** ***network mask*** configuration command, a corresponding summary route pointing to *Null 0* is not installed in the IP routing table, resulting in routing loops in networks where the summarization is improperly configured.
<!--more-->
{{<long-quote>}}
**Update 2023-12-23**: The article describes two independent undesired behaviors:

1. A Cisco IOS router advertises a RIP summary address without having a corresponding summary route (pointing to *null0*) in its routing table. That's a perfect recipe for a routing loop.
2. Older versions of Cisco IOS accepted the locally configured RIP summary in incoming RIP updates, resulting in an immediate routing loop.

The latter behavior (which caused the routing loop described in this article) is still present in Cisco IOS 15.9(3)M9, but has been fixed in Cisco IOS XE release 17. The latest version of Cisco IOS XE still does not generate a RIP summary route, which can cause a routing loop when combined with other summary routes (for example, the default route).

The _netlab_ topology you can use to reproduce this behavior is [available on GitHub](https://github.com/ipspace/netlab-examples/tree/master/RIP/summary).
{{</long-quote>}}

In the network shown in the following diagram, the RIP summary address is configured only on a single core-to-access link:

{{<figure src="/2008/10/RIP_ImproperSummary.png" caption="Figure 1: Simple RIP network with incorrect summary-address design">}}

```
hostname A1
!
interface Loopback0
 ip address 10.0.1.1 255.255.255.255
!
interface FastEthernet0/0
 description LAN 0 (A1-A2)
 ip address 10.2.1.1 255.255.255.0
!
interface Serial1/0
 description Link to R1(ROUTER) S1/0
 ip address 10.0.7.9 255.255.255.252
 ip summary-address rip 10.0.1.0 255.255.255.0
!
router rip
 version 2
 network 0.0.0.0
```

The summary prefix 10.0.1.0/24 advertised from A1 to R1 is propagated to R2 and A2, which accepts it, as there is no corresponding summary address configured on the A2-R2 link (see the [inbound processing rules](/2008/08/rip-route-database/) section of the [RIP route database](/2008/08/rip-route-database/) document) and propagates it back to A1.

```
A2#show ip route rip
     10.0.0.0/8 is variably subnetted, 9 subnets, 3 masks
R       10.0.7.8/30 [120/1] via 10.2.1.1, 00:00:01, FastEthernet0/0
R       10.0.1.1/32 [120/1] via 10.2.1.1, 00:00:01, FastEthernet0/0
R       10.0.1.0/24 [120/3] via 10.0.7.14, 00:00:04, Serial1/0
R       10.0.1.5/32 [120/1] via 10.0.7.14, 00:00:04, Serial1/0
R       10.0.1.4/32 [120/2] via 10.2.1.1, 00:00:01, FastEthernet0/0
                    [120/2] via 10.0.7.14, 00:00:04, Serial1/0
R       10.0.7.20/30 [120/1] via 10.0.7.14, 00:00:04, Serial1/0
```

Since the summary prefix is received through the Ethernet interface, A1 accepts it and the routing loop is complete.

```
A1#show ip route rip
      10.0.0.0/8 is variably subnetted, 11 subnets, 3 masks
R        10.0.1.0/24 [120/4] via 10.2.1.2, 00:00:02, FastEthernet0/0
R        10.0.1.2/32 [120/1] via 10.2.1.2, 00:00:02, FastEthernet0/0
R        10.0.1.4/32 [120/1] via 10.0.7.10, 00:00:04, Serial1/0
R        10.0.1.5/32 [120/2] via 10.2.1.2, 00:00:02, FastEthernet0/0
                     [120/2] via 10.0.7.10, 00:00:04, Serial1/0
R        10.0.7.12/30 [120/1] via 10.2.1.2, 00:00:02, FastEthernet0/0
R        10.0.7.20/30 [120/1] via 10.0.7.10, 00:00:04, Serial1/0
```

If you perform a trace from any of the routers to an unreachable destination in the summary address range, the packet will loop around the network continuously.

```
A1#trace 10.0.1.18

Type escape sequence to abort.
Tracing the route to 10.0.1.18

  1 10.2.1.2 4 msec 4 msec 4 msec
  2 10.0.7.14 16 msec 4 msec 4 msec
  3 10.0.7.22 4 msec 8 msec 8 msec
  4 10.0.7.9 16 msec 12 msec 8 msec
  5 10.2.1.2 20 msec 12 msec 12 msec
  6 10.0.7.14 20 msec 24 msec 20 msec
  7 10.0.7.22 28 msec 32 msec 28 msec
  8 10.0.7.9 24 msec 24 msec 16 msec
  9 10.2.1.2 28 msec 40 msec 20 msec
 10 10.0.7.14 28 msec 24 msec 32 msec
 11 10.0.7.22 28 msec 32 msec 36 msec
 12 10.0.7.9 36 msec 60 msec 32 msec
 13 10.2.1.2 40 msec 36 msec 36 msec
 14 10.0.7.14 40 msec 40 msec 36 msec
```

To fix the routing loop, you have to configure a summary address on the A2-R2 link. The summarization prefix has to be identical to the one configured on the A1-R1 link.

{{<figure src="/2008/10/RIP_CorrectSummary.png" caption="Figure 2: Valid design -- summary address is configured on all core-access links">}}

After the **ip summary-address rip 10.0.1.0 255.255.255.0** has been configured, A2 ignores the 10.0.1.0/24 prefix received from R2, breaking the routing loop.

```
A2#show ip route rip
     10.0.0.0/8 is variably subnetted, 8 subnets, 3 masks
R       10.0.7.8/30 [120/1] via 10.2.1.1, 00:00:05, FastEthernet0/0
R       10.0.1.1/32 [120/1] via 10.2.1.1, 00:00:05, FastEthernet0/0
R       10.0.1.5/32 [120/1] via 10.0.7.14, 00:00:07, Serial1/0
R       10.0.1.4/32 [120/2] via 10.2.1.1, 00:00:05, FastEthernet0/0
                    [120/2] via 10.0.7.14, 00:00:07, Serial1/0
R       10.0.7.20/30 [120/1] via 10.0.7.14, 00:00:07, Serial1/0
```

<!--
Source code of the diagrams (SVG generator, recreated in December 2026)

#!/usr/bin/env python3
#
# Figures for "RIP Interface Summaries Cause Routing Loops" (netlab graph look).
# Generate the SVG files, then convert them to PNG:
#
#   python3 rip-summary-figures.py .
#   for f in RIP_ImproperSummary RIP_CorrectSummary; do rsvg-convert -z 1.5 $f.svg -o $f.png; done
#
import sys

ORANGE, GREY, BORDER = '#ff9f01', '#e8e8e8', '#b0b0b0'
RED, GREEN, BLUE = '#b22222', '#2e7d32', '#1f5fa8'
FONT = "'Source Sans Pro','Source Sans 3','Helvetica Neue',Helvetica,Arial,sans-serif"
W, H = 900, 540
RX, RY = 80, 36
R1, R2, A1, A2 = (230, 120), (670, 120), (230, 370), (670, 370)
COLORS = {'red': RED, 'green': GREEN}

def area(x, y, w, h, label, bottom=False):
  ty = y + h - 14 if bottom else y + 28
  return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{GREY}" stroke="{BORDER}" stroke-width="2"/>',
          f'<text x="{x+14}" y="{ty}" font-size="20" fill="#333">{label}</text>']

def node(p, name, sub):
  x, y = p
  return [f'<ellipse cx="{x}" cy="{y}" rx="{RX}" ry="{RY}" fill="{ORANGE}" stroke="black" stroke-width="2"/>',
          f'<text x="{x}" y="{y-3}" font-size="24" font-weight="bold" text-anchor="middle">{name}</text>',
          f'<text x="{x}" y="{y+20}" font-size="16" font-weight="bold" text-anchor="middle">{sub}</text>']

def link(a, b, label, t=0.5):
  (x1, y1), (x2, y2) = a, b
  lx, ly = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
  return [f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#555" stroke-width="3"/>',
          f'<rect x="{lx-62}" y="{ly-14}" width="124" height="26" rx="5" fill="white" stroke="{BORDER}"/>',
          f'<text x="{lx}" y="{ly+5}" font-size="16" text-anchor="middle" fill="#333">{label}</text>']

def summary(x, y, anchor):
  """Summary address configured on the access router's uplink."""
  return [f'<text x="{x}" y="{y}" font-size="16" text-anchor="{anchor}" fill="{BLUE}" font-weight="bold">S1/0: ip summary-address rip</text>',
          f'<text x="{x}" y="{y+20}" font-size="16" text-anchor="{anchor}" fill="{BLUE}" font-weight="bold">10.0.1.0 255.255.255.0</text>']

def arrow(points, color):
  d = 'M' + ' L'.join(f'{x},{y}' for x, y in points)
  return [f'<path d="{d}" fill="none" stroke="{COLORS[color]}" stroke-width="4" stroke-dasharray="10,6" '
          f'stroke-linejoin="round" marker-end="url(#a-{color})"/>']

def text(x, y, lines, color, anchor='middle', size=16):
  return [f'<text x="{x}" y="{y+k*(size+4)}" font-size="{size}" text-anchor="{anchor}" fill="{COLORS[color]}" font-weight="bold">{l}</text>'
          for k, l in enumerate(lines)]

def svg(body):
  o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">', '<defs>']
  for name, col in COLORS.items():
    o.append(f'<marker id="a-{name}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4" markerHeight="4" '
             f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{col}"/></marker>')
  o += ['</defs>', f'<rect x="0" y="0" width="{W}" height="{H}" fill="white"/>']
  return '\n'.join(o + body + ['</svg>'])

def skeleton():
  o = area(20, 20, W - 40, 200, 'Core') + area(20, 270, W - 40, 250, 'Access', bottom=True)
  o += link(R1, R2, '10.0.7.20/30') + link(R1, A1, '10.0.7.8/30') + link(R2, A2, '10.0.7.12/30')
  o += link(A1, A2, 'LAN 10.2.1.0/24')
  return o

def nodes():
  return node(R1, 'R1', 'Lo0 10.0.1.4') + node(R2, 'R2', 'Lo0 10.0.1.5') + \
         node(A1, 'A1', 'Lo0 10.0.1.1') + node(A2, 'A2', 'Lo0 10.0.1.2')

def improper():
  o = skeleton()
  o += summary(40, A1[1] + 72, 'start')
  # 10.0.1.0/24 propagates A1 -> R1 -> R2 -> A2 and back to A1
  o += arrow([(A1[0] - 70, A1[1] - 26), (R1[0] - 70, R1[1] + 26)], 'red')
  o += arrow([(R1[0] + RX - 10, R1[1] - 30), (R2[0] - RX + 10, R2[1] - 30)], 'red')
  o += arrow([(R2[0] + 70, R2[1] + 26), (A2[0] + 70, A2[1] - 26)], 'red')
  o += arrow([(A2[0] - RX + 10, A2[1] + 30), (A1[0] + RX - 10, A1[1] + 30)], 'red')
  o += text(A1[0] - 82, 250, ['10.0.1.0/24'], 'red', anchor='end')
  o += text(W / 2, 70, ['10.0.1.0/24'], 'red')
  o += text(A2[0] + 82, 240, ['10.0.1.0/24', '(accepted', 'by A2)'], 'red', anchor='start')
  o += text(W / 2, A1[1] + 62, ['10.0.1.0/24 back to A1:', 'routing loop'], 'red')
  return svg(o + nodes())

def correct():
  o = skeleton()
  o += summary(40, A1[1] + 72, 'start')
  o += summary(W - 40, A2[1] + 72, 'end')
  o += arrow([(A1[0] - 70, A1[1] - 26), (R1[0] - 70, R1[1] + 26)], 'green')
  o += arrow([(A2[0] + 70, A2[1] - 26), (R2[0] + 70, R2[1] + 26)], 'green')
  o += text(A1[0] - 82, 250, ['10.0.1.0/24'], 'green', anchor='end')
  o += text(A2[0] + 82, 250, ['10.0.1.0/24'], 'green', anchor='start')
  o += text(W / 2, A1[1] + 62, ['A2 ignores 10.0.1.0/24', 'received from R2'], 'green')
  return svg(o + nodes())

FIGURES = {'RIP_ImproperSummary': improper(), 'RIP_CorrectSummary': correct()}

for name, content in FIGURES.items():
  with open(f'{sys.argv[1]}/{name}.svg', 'w') as f:
    f.write(content)
-->
