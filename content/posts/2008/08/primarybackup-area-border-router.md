---
date: 2008-08-13 07:25:00+02:00
ospf_tag: areas
tags:
- OSPF
title: Primary/Backup Area Border Router Designs
url: /2008/08/primarybackup-area-border-router/
rescued: 2026-12-18 08:00:00
---
**TL&DR:** It's possible to design OSPF area boundaries to have primary and backup Area Border Routers.

{{<ct3_rescue>}}
<!--more-->
Cisco IOS allows you to influence the cost of the default route advertised from an ABR into an OSPF stub area or NSSA area. This feature could be used in redundant designs where you need tight control over the exit point from a stub/NSSA area.

### Typical Primary/Backup ABR Design

The typical design scenario requires one of the ABRs to be the primary transit router, regardless of the intra-area OSPF cost (usually based on interface bandwidth).

{{<figure src="/2008/08/ct3-OSPF_ABR_PrimaryBackup.png" caption="Figure 1: Primary/Backup ABR design with equal intra-area costs">}}

You might encounter this scenario in the following designs:

#### Equal-Bandwidth Primary and Backup Links

If you have configured the stub area as a totally stubby area (no inter-area summaries are advertised into it), the total intra-area default route cost (the cost of the advertised default route summary + the path cost to the ABR) is the sole route selection criterion.

A totally stubby area is configured with the **area** ***number*** **stub no-summary** router configuration command.

If you want to ensure that one of the ABRs is used as the primary exit point from the area even though the intra-area cost to both ABRs is the same, you have to change the cost of the default route.

#### Suboptimal Routing in a Totally Stubby Area

The routers in a totally stubby area have no visibility of the overall network topology beyond the ABRs (routers in a stub area know the total cost toward OSPF prefixes and can select the optimum path to them). If there is a significant mismatch in the speed of the backbone links connected to the redundant ABRs, you might need to change the default route cost to minimize the amount of transit traffic received by the ABR with slower backbone links.

#### Change in Primary/Backup Link Role

A well-controlled WAN migration project within an OSPF area would have the following steps:

1.  Establish the links using the new WAN technology (for example, IPSec-over-Internet tunnels)
2.  Test the OSPF routing across the new links while the traffic still flows over the old links (this requires a higher OSPF cost on the new links).
3.  Switch over from the old links to the new ones.
4.  Remove the old links (or retain them for backup purposes).

In a regular OSPF area, you have to change the OSPF cost of the WAN links on all site routers when you want to switch the traffic from the old WAN technology to the new one. In a totally stubby area, you simply have to change the OSPF default cost on the ABR routers, and the traffic will shift toward the new ABR immediately.

### Selecting Default ABR for External Destinations

In some cases, you might want to influence selection of the ABR used to reach external (non-OSPF) destinations. As the external prefixes (including the LSA type-5 default route used in regular OSPF areas) are not propagated within a stub or NSSA area, you have to change the cost of the default route to influence ABR selection within the area.

For example, an OSPF stub area might have a redundant design where the links to the core (backbone) router are faster than the links to the Internet gateway.

{{<figure src="/2008/08/ct3-OSPF_ABR_InternetGateway.png" caption="Figure 2: Internet gateway with higher intra-area cost">}}

In this design, all Internet traffic will flow to the backbone router unless the core router advertises the default route with higher cost than the Internet gateway.

### Primary/Backup ABR Selection in Stub or NSSA Areas

The cost of the default route advertised into a stub area from an ABR is controlled with the **area** ***number*** **default-cost** ***cost*** router configuration command. The default route cost is an internal OSPF cost; each router in the stub area adds the intra-area cost to the ABR to the default route cost to get the total cost used in the route selection process. For example, to make A2 from Figure 2 the default ABR for external destinations, use the following router configurations on A1 and A2:

```
A1#show run | section router ospf
router ospf 1
 log-adjacency-changes
 area 11 stub
 area 11 default-cost 50000
```

```
A2#show run | section router ospf
router ospf 1
 log-adjacency-changes
 area 11 stub
 area 11 default-cost 10
```

Although the path cost from S1 to A1 is lower than the path cost from S1 to A2, the default route advertised by A2 is used by S1 due to its lower total cost:

```
S2#show ip route 0.0.0.0
Routing entry for 0.0.0.0/0, supernet
  Known via "ospf 1", distance 110, metric 110, candidate default path, type inter area
  Last update from 10.0.7.33 on Serial1/1, 00:05:47 ago
  Routing Descriptor Blocks:
  * 10.0.7.33, from 10.0.1.2, 00:05:47 ago, via Serial1/1
      Route metric is 110, traffic share count is 1
S2#show ip ospf border-routers | begin Codes
Codes: i - Intra-area route, I - Inter-area route

i 10.0.1.2 [100] via 10.0.7.33, Serial1/1, ABR, Area 11, SPF 2
i 10.0.1.1 [50] via 10.0.7.17, Serial1/0, ABR, Area 11, SPF 2
S2#show ip ospf database summary 0.0.0.0 | exclude LS|Options|Check|OSPF

                Summary Net Link States (Area 11)

  Link State ID: 0.0.0.0 (summary Network Number)
  Advertising Router: 10.0.1.1
  Length: 28
  Network Mask: /0
        TOS: 0  Metric: 50000

  Link State ID: 0.0.0.0 (summary Network Number)
  Advertising Router: 10.0.1.2
  Length: 28
  Network Mask: /0
        TOS: 0  Metric: 10
```

### Primary/Backup ABR Selection in NSSA Areas

ABRs can insert a summary (LSA type-3) or external (LSA type-7) default route into an NSSA area (see the [IP corner](/kb/Internet/) article [*The OSPF Default Mysteries*](https://web.archive.org/web/20160623150352/https://learning.nil.com/tips-and-tricks/technical-articles/show/the-ospf-default-mysteries/) (archived) for more details). If you configure a totally-stubby area with the **area** **nssa** **no-summary** router configuration command, you can use the **area default-cost** router configuration command to set the cost of the summary (LSA type-3) default route. You can influence the cost of the external (type-7) default route with the **default-information-originate metric** parameter of the **area** **nssa** router configuration command. Sample primary/backup NSSA ABR router configurations can be found in the *Not-so-stubby area* section of the [*OSPF Default Mysteries*](https://web.archive.org/web/20160623150352/https://learning.nil.com/tips-and-tricks/technical-articles/show/the-ospf-default-mysteries/) (archived) article.

<!--
Source code of the Figure 1 and Figure 2 diagrams (SVG generator, recreated in December 2026)

#!/usr/bin/env python3
#
# Figures for "Primary/backup area border router designs" (netlab graph look).
# Generate the SVG files, then convert them to PNG:
#
#   python3 ospf-abr-figures.py .
#   for f in ct3-OSPF_ABR_*.svg; do rsvg-convert -z 1.5 $f -o ${f%.svg}.png; done
#
import sys

ORANGE, GREY, BORDER = '#ff9f01', '#e8e8e8', '#b0b0b0'
RED = '#b22222'
FONT = "'Source Sans Pro','Source Sans 3','Helvetica Neue',Helvetica,Arial,sans-serif"
W, H = 900, 520
RX, RY = 78, 38

def area(x, y, w, h, label, bottom=False):
  ty = y + h - 16 if bottom else y + 30
  return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{GREY}" fill-opacity="0.75" stroke="{BORDER}" stroke-width="2"/>',
          f'<text x="{x+14}" y="{ty}" font-size="22" fill="#333">{label}</text>']

def node(x, y, name, sub=''):
  o = [f'<ellipse cx="{x}" cy="{y}" rx="{RX}" ry="{RY}" fill="{ORANGE}" stroke="black" stroke-width="2"/>']
  if sub:
    o += [f'<text x="{x}" y="{y-4}" font-size="24" font-weight="bold" text-anchor="middle">{name}</text>',
          f'<text x="{x}" y="{y+22}" font-size="18" font-weight="bold" text-anchor="middle">{sub}</text>']
  else:
    o.append(f'<text x="{x}" y="{y+8}" font-size="24" font-weight="bold" text-anchor="middle">{name}</text>')
  return o

def link(a, b, label='', t=0.25, color='#555', width=3, dash=''):
  """Link between points a and b; label placed at fraction t from a."""
  (x1, y1), (x2, y2) = a, b
  o = [f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}" {dash}/>']
  if label:
    lx, ly = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
    o += [f'<rect x="{lx-36}" y="{ly-14}" width="72" height="26" rx="5" fill="white" stroke="{BORDER}"/>',
          f'<text x="{lx}" y="{ly+5}" font-size="17" text-anchor="middle" fill="#333">{label}</text>']
  return o

def note(x, y, lines, color=RED, anchor='middle'):
  return [f'<text x="{x}" y="{y+k*22}" font-size="18" text-anchor="{anchor}" fill="{color}" font-weight="bold">{l}</text>'
          for k, l in enumerate(lines)]

def cloud(x, y, label):
  bumps = [(-50, 0, 34), (-15, -22, 36), (25, -18, 32), (55, 4, 30), (10, 16, 36), (-30, 16, 30)]
  o = [f'<circle cx="{x+dx}" cy="{y+dy}" r="{r}" fill="white" stroke="#888" stroke-width="2"/>' for dx, dy, r in bumps]
  o += [f'<circle cx="{x+dx}" cy="{y+dy}" r="{r-2}" fill="white"/>' for dx, dy, r in bumps]
  o.append(f'<text x="{x}" y="{y+8}" font-size="22" text-anchor="middle" fill="#333">{label}</text>')
  return o

def svg(body, height=H):
  return '\n'.join([f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" '
                    f'viewBox="0 0 {W} {height}" font-family="{FONT}">',
                    f'<rect x="0" y="0" width="{W}" height="{height}" fill="white"/>'] + body + ['</svg>'])

A1, A2, S1, S2 = (250, 210), (650, 210), (250, 420), (650, 420)

def skeleton(cost1, cost2, area11):
  o = area(20, 20, W - 40, 240, 'Area 0')
  o += area(20, 160, W - 40, 340, area11, bottom=True)
  o += link(S1, A1, cost1, t=0.45) + link(S2, A2, cost2, t=0.45)
  o += link(S1, A2, cost2, t=0.3) + link(S2, A1, cost1, t=0.3)
  return o

def figure1():
  C = (450, 85)
  o = skeleton('cost 10', 'cost 10', 'Area 11 (totally stubby)')
  o += link(C, A1) + link(C, A2)
  o += node(*C, 'C1')
  o += node(*A1, 'A1', 'primary ABR') + node(*A2, 'A2', 'backup ABR')
  o += node(*S1, 'S1') + node(*S2, 'S2')
  return svg(o)

def figure2():
  INET = (800, 85)
  o = skeleton('cost 50', 'cost 100', 'Area 11 (stub)')
  o += link(A1, A2)
  o += link(A2, (INET[0] - 40, INET[1] + 20))
  o += cloud(*INET, 'Internet')
  o += node(*A1, 'A1', '10.0.1.1') + node(*A2, 'A2', '10.0.1.2')
  o += note(A1[0], A1[1] - 82, ['core router', 'default-cost 50000'], anchor='middle')
  o += note(A2[0] - 40, A2[1] - 82, ['Internet gateway', 'default-cost 10'], anchor='middle')
  o += node(*S1, 'S1') + node(*S2, 'S2')
  return svg(o)

FIGURES = {
  'ct3-OSPF_ABR_PrimaryBackup': figure1(),
  'ct3-OSPF_ABR_InternetGateway': figure2(),
}

for name, content in FIGURES.items():
  with open(f'{sys.argv[1]}/{name}.svg', 'w') as f:
    f.write(content)
-->
