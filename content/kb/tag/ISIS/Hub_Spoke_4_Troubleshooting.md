---
kb_section: ISIS
minimal_sidebar: true
pre_scroll: true
title: Missing Routes When Running IS-IS over Hub-and-Spoke Subnets
url: /kb/tag/ISIS/Hub_Spoke_Troubleshooting/
date: "2008-12-04 07:00:00"
tags: [ IS-IS ]
is-is_tag: hub
---
**Symptom:** When running IS-IS over a hub-and-spoke (partially meshed) multi-access subnet, some routes from the remote IS-IS routers are not inserted in the IP routing table even though the adjacencies have been established and the LSPs are received from the remote routers.

**Potential diagnosis:** A router that does not have direct connectivity to all other routers attached to the same partially meshed subnet was elected the Designated Intermediate System (DIS; equivalent to Designated Router).

**Verification:** Check the DIS election with the **show clns interface** command executed on the hub router.

**Solution:** Increase the DIS election priority of the hub router with the **isis** **priority** interface configuration command. See [IS-IS on multi-access hub-and-spoke subnets](/kb/tag/ISIS/Hub_Spoke_Design/) and [IS-IS on hub-and-spoke subnets: sample configuration](/kb/tag/ISIS/Hub_Spoke_Example/) for more details.

### In-Depth Description

The router functioning as DIS on a partially meshed WAN subnet (or any other IP subnet with limited connectivity between adjacent routers) must have direct connectivity with all other routers connected to the same subnet. The DIS includes only its neighbors in the network LSP it advertises; if one of the routers in the same subnet is not a neighbor of DIS, it is not listed in the network LSP, resulting in a broken topology graph.

For example, assume all routers in Figure 1 have the same DIS election priority (see the Sample configurations section for detailed router configurations).

{{<figure src="/kb/tag/ISIS/Hub_Spoke_Topology.png">}}

When the routers have equal priority, the router with the highest CLNS address (S3 in the sample network) becomes DIS and advertises a network LSP connected to its neighbors. Due to limited connectivity, multiple routers in the same subnet can become DIS, resulting in multiple network LSPs for the same IP subnet residing in the IS-IS topology database.

In the network shown in Figure 1, S3 and S1 become DIS (S3 because it has a higher NET than any other router in the same subnet and S1 because it has a higher NET than the hub router), resulting in the network topology displayed in Figure 2.

{{<figure src="/kb/tag/ISIS/Hub_Spoke_Topology_Database.png" caption="Figure 2: IS-IS topology database">}}

As there is no link from the hub router to S1 (the link between S1.02 and HUB is unidirectional), the hub router will not insert routes advertised by S1 into its routing table:

```
HUB#show ip route isis
     10.0.0.0/32 is subnetted, 3 subnets
i L1    10.0.1.3 [115/20] via 192.168.0.12, Serial1/0
i L1    10.0.1.4 [115/20] via 192.168.0.13, Serial1/0
```

### Verification

Use the **show clns interface** command on the hub router. Verify that the hub router acts as DIS for the WAN subnet. In the sample network, the **show clns interface** on the hub router displays S3 as DIS, confirming the diagnosis.

```
HUB#show clns interface serial 1/0
Serial1/0 is up, line protocol is up
  Checksums enabled, MTU 1500, Encapsulation FRAME-RELAY
  ERPDUs enabled, min. interval 10 msec.
  CLNS fast switching enabled
  CLNS SSE switching disabled
  DEC compatibility mode OFF for this interface
  Next ESH/ISH in 46 seconds
  Routing Protocol: IS-IS
    Circuit Type: level-1-2
    Interface number 0x1, local circuit ID 0x2
    Level-1 Metric: 10, Priority: 64, Circuit ID: S3.02
    DR ID: S3.02
    Level-1 IPv6 Metric: 10
    Number of active level-1 adjacencies: 3
    Level-2 Metric: 10, Priority: 64, Circuit ID: S3.02
    DR ID: S3.02
    Level-2 IPv6 Metric: 10
    Number of active level-2 adjacencies: 3
    Next IS-IS LAN Level-1 Hello in 2 seconds
    Next IS-IS LAN Level-2 Hello in 3 seconds
```

### Solution

Set the IS-IS interface priority on the non-hub routers (routers that are not directly connected to all other routers in the same subnet) to zero. See the Corrected configurations section for a working example. After the IS-IS interface priority has been configured on the WAN interface, the hub router is elected as the DIS as displayed in the following printout.

```
HUB#show clns interface serial 1/0
Serial1/0 is up, line protocol is up
  Checksums enabled, MTU 1500, Encapsulation FRAME-RELAY
  ERPDUs enabled, min. interval 10 msec.
  CLNS fast switching enabled
  CLNS SSE switching disabled
  DEC compatibility mode OFF for this interface
  Next ESH/ISH in 28 seconds
  Routing Protocol: IS-IS
    Circuit Type: level-1-2
    Interface number 0x1, local circuit ID 0x2
    Level-1 Metric: 10, Priority: 127, Circuit ID: HUB.02
    DR ID: HUB.02
    Level-1 IPv6 Metric: 10
    Number of active level-1 adjacencies: 3
    Level-2 Metric: 10, Priority: 127, Circuit ID: HUB.02
    DR ID: HUB.02
    Level-2 IPv6 Metric: 10
    Number of active level-2 adjacencies: 3
    Next IS-IS LAN Level-1 Hello in 1 seconds
    Next IS-IS LAN Level-2 Hello in 340 milliseconds
```

Using the correct IS-IS topology, every router in the network installs all routes advertised by IS-IS:

```
HUB#show ip route isis
     10.0.0.0/32 is subnetted, 4 subnets
i L1    10.0.1.3 [115/20] via 192.168.0.12, Serial1/0
i L1    10.0.1.2 [115/20] via 192.168.0.11, Serial1/0
i L1    10.0.1.4 [115/20] via 192.168.0.13, Serial1/0
```

```
S3#show ip route isis
     10.0.0.0/32 is subnetted, 4 subnets
i L1    10.0.1.3 [115/20] via 192.168.0.12, Serial1/0
i L2    10.0.1.2 [115/30] via 192.168.0.1, Serial1/0
i L1    10.0.1.1 [115/20] via 192.168.0.1, Serial1/0
```

### Sample Configurations

{{<printout caption="Hub initial configuration">}}
hostname HUB
!
interface Loopback0
 ip address 10.0.1.1 255.255.255.255
 ip router isis
!
interface Serial1/0
 description Link to FR(FRSW) 1
 ip address 192.168.0.1 255.255.255.0
 ip router isis
 encapsulation frame-relay
 frame-relay map clns 100 broadcast
 frame-relay map clns 101 broadcast
 frame-relay map clns 102 broadcast
 frame-relay lmi-type ansi
!
router isis
 net 49.0001.0000.0000.0001.00
 log-adjacency-changes 
{{</printout>}}

{{<printout caption="S1 initial configuration">}}
hostname S1
!
interface Loopback0
 ip address 10.0.1.2 255.255.255.255
 ip router isis
!
interface Serial1/0
 description Link to FR(FRSW) 2
 ip address 192.168.0.11 255.255.255.0
 ip router isis
 encapsulation frame-relay
 frame-relay map clns 100 broadcast
 frame-relay lmi-type ansi
!
router isis
 net 49.0001.0000.0000.0011.00
 log-adjacency-changes 
{{</printout>}}

{{<printout caption="S2 initial configuration">}}
hostname S2
!
interface Loopback0
 ip address 10.0.1.3 255.255.255.255
 ip router isis
!
interface Serial1/0
 description Link to FR(FRSW) 3
 ip address 192.168.0.12 255.255.255.0
 ip router isis
 encapsulation frame-relay
 serial restart-delay 0
 frame-relay map clns 105 broadcast
 frame-relay map clns 101 broadcast
 frame-relay lmi-type ansi
!
router isis
 net 49.0001.0000.0000.0012.00
 log-adjacency-changes 
{{</printout>}}

{{<printout caption="S3 initial configuration">}}
hostname S3
!
interface Loopback0
 ip address 10.0.1.4 255.255.255.255
 ip router isis
!
interface Serial1/0
 description Link to FR(FRSW) 4
 ip address 192.168.0.13 255.255.255.0
 ip router isis
 encapsulation frame-relay
 serial restart-delay 0
 frame-relay map clns 105 broadcast
 frame-relay map clns 102 broadcast
 frame-relay lmi-type ansi
!
router isis
 net 49.0001.0000.0000.0013.00
 log-adjacency-changes 
{{</printout>}}

### Corrected Configurations

{{<printout caption="Hub final configuration">}}
hostname HUB
!
interface Loopback0
 ip address 10.0.1.1 255.255.255.255
 ip router isis
!
interface Serial1/0
 description Link to FR(FRSW) 1
 ip address 192.168.0.1 255.255.255.0
 ip router isis
 encapsulation frame-relay
 frame-relay map clns 100 broadcast
 frame-relay map clns 101 broadcast
 frame-relay map clns 102 broadcast
 frame-relay lmi-type ansi
 isis priority 127
!
router isis
 net 49.0001.0000.0000.0001.00
 log-adjacency-changes 
{{</printout>}}

{{<printout caption="S1 final configuration">}}
hostname S1
!
interface Loopback0
 ip address 10.0.1.2 255.255.255.255
 ip router isis
!
interface Serial1/0
 description Link to FR(FRSW) 2
 ip address 192.168.0.11 255.255.255.0
 ip router isis
 encapsulation frame-relay
 frame-relay map clns 100 broadcast
 frame-relay lmi-type ansi
 isis priority 0
!
router isis
 net 49.0001.0000.0000.0011.00
 log-adjacency-changes 
{{</printout>}}

{{<printout caption="S2 final configuration">}}
hostname S2
!
interface Loopback0
 ip address 10.0.1.3 255.255.255.255
 ip router isis
!
interface Serial1/0
 description Link to FR(FRSW) 3
 ip address 192.168.0.12 255.255.255.0
 ip router isis
 encapsulation frame-relay
 serial restart-delay 0
 frame-relay map clns 105 broadcast
 frame-relay map clns 101 broadcast
 frame-relay lmi-type ansi
 isis priority 0
!
router isis
 net 49.0001.0000.0000.0012.00
 log-adjacency-changes 
{{</printout>}}

{{<printout caption="S3 final configuration">}}
hostname S3
!
interface Loopback0
 ip address 10.0.1.4 255.255.255.255
 ip router isis
!
interface Serial1/0
 description Link to FR(FRSW) 4
 ip address 192.168.0.13 255.255.255.0
 ip router isis
 encapsulation frame-relay
 serial restart-delay 0
 frame-relay map clns 105 broadcast
 frame-relay map clns 102 broadcast
 frame-relay lmi-type ansi
 isis priority 0
!
router isis
 net 49.0001.0000.0000.0013.00
 log-adjacency-changes 
{{</printout>}}

<!--
Source code of the IS-IS topology database diagram (SVG generator, recreated in December 2026)

#!/usr/bin/env python3
#
# Figure 2 for "Missing Routes When Running IS-IS over Hub-and-Spoke Subnets":
# IS-IS topology database (netlab graph look). Generate the SVG file,
# then convert it to PNG:
#
#   python3 isis-fr-topology-figure.py .
#   rsvg-convert -z 1.5 Hub_Spoke_Topology_Database.svg -o Hub_Spoke_Topology_Database.png
#
import sys

ORANGE, BORDER = '#ff9f01', '#b0b0b0'
RED, GREY = '#b22222', '#555'
FONT = "'Source Sans Pro','Source Sans 3','Helvetica Neue',Helvetica,Arial,sans-serif"
W, H = 900, 520
RX, RY = 90, 34

def node(p, name, sub):
  x, y = p
  return [f'<ellipse cx="{x}" cy="{y}" rx="{RX}" ry="{RY}" fill="{ORANGE}" stroke="black" stroke-width="2"/>',
          f'<text x="{x}" y="{y-3}" font-size="24" font-weight="bold" text-anchor="middle">{name}</text>',
          f'<text x="{x}" y="{y+20}" font-size="16" font-weight="bold" text-anchor="middle">{sub}</text>']

def pseudo(p, name):
  x, y = p
  return [f'<rect x="{x-70}" y="{y-30}" width="140" height="60" rx="30" fill="white" stroke="black" stroke-width="2" stroke-dasharray="6,4"/>',
          f'<text x="{x}" y="{y-2}" font-size="22" font-weight="bold" text-anchor="middle">{name}</text>',
          f'<text x="{x}" y="{y+19}" font-size="15" text-anchor="middle" fill="#333">pseudonode</text>']

def edge(a, b, color=GREY, both=True, dash=''):
  m = 'url(#a-red)' if color == RED else 'url(#a-grey)'
  start = f'marker-start="{m}"' if both else ''
  dash = f'stroke-dasharray="{dash}"' if dash else ''
  return [f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{color}" stroke-width="3" '
          f'{dash} {start} marker-end="{m}"/>']

def text(x, y, lines, color='#333', size=17, anchor='middle', bold=False):
  w = ' font-weight="bold"' if bold else ''
  return [f'<text x="{x}" y="{y+k*(size+4)}" font-size="{size}" text-anchor="{anchor}" fill="{color}"{w}>{l}</text>'
          for k, l in enumerate(lines)]

def shorten(a, b, da, db):
  """Shorten segment a-b by da pixels at a and db pixels at b."""
  dx, dy = b[0] - a[0], b[1] - a[1]
  n = (dx * dx + dy * dy) ** 0.5
  return ((round(a[0] + dx * da / n), round(a[1] + dy * da / n)),
          (round(b[0] - dx * db / n), round(b[1] - dy * db / n)))

def figure():
  HUB, P1, P3 = (450, 80), (280, 260), (650, 260)
  S1, S2, S3 = (170, 440), (540, 440), (780, 440)
  o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
       '<defs>']
  for name, col in (('grey', GREY), ('red', RED)):
    o.append(f'<marker id="a-{name}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" '
             f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{col}"/></marker>')
  o += ['</defs>', f'<rect x="0" y="0" width="{W}" height="{H}" fill="white"/>']
  # two-way links in the topology database (both ends list each other)
  for a, b in ((HUB, P3), (S2, P3), (S3, P3), (S1, P1)):
    o += edge(*shorten(a, b, 40, 36))
  # S1.02 lists HUB, but HUB lists only S3.02
  o += edge(*shorten(P1, HUB, 40, 44), color=RED, both=False, dash='9,6')
  o += text(300, 140, ['S1.02 lists HUB, but', 'HUB lists only S3.02:', 'one-way link'], color=RED, bold=True, anchor='end')
  o += text(P3[0] + 90, P3[1] - 6, ['DIS elected by', 'HUB, S2, and S3'], anchor='start')
  o += text(P1[0] - 80, P1[1] + 50, ['DIS elected by', 'S1 (sees only HUB)'], anchor='end')
  o += node(HUB, 'HUB', '0000.0000.0001')
  o += node(S1, 'S1', '0000.0000.0011') + node(S2, 'S2', '0000.0000.0012') + node(S3, 'S3', '0000.0000.0013')
  o += pseudo(P1, 'S1.02') + pseudo(P3, 'S3.02')
  return '\n'.join(o + ['</svg>'])

with open(f'{sys.argv[1]}/Hub_Spoke_Topology_Database.svg', 'w') as f:
  f.write(figure())
-->
