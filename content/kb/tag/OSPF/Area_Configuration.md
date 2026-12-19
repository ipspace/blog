---
kb_section: OSPF
minimal_sidebar: true
pre_scroll: true
title: OSPF Area Configuration Best Practices
url: /kb/tag/OSPF/Area_Configuration/
date: "2008-10-25 07:00:00"
tags: [ OSPF ]
ospf_tag: areas
---
A major part of OSPF routing configuration in Cisco IOS is specifying the interfaces on which you want to run OSPF and the OSPF areas to which these interfaces belong. IOS gives you two configuration mechanisms:
<!--more-->
- The **network** command within in the OSPF routing process configuration. The **network** command allows you to specify an ACL-like filter that can match multiple interfaces with a single command, significantly reducing the configuration complexity.

{{<note>}}

In IOS release 12.4T, you can use either the wildcard mask (low-end bits set to one) or subnet mask (high-end bits set to one) in the **network** command.

{{</note>}}

- The **ip ospf area** command in the interface configuration mode. The **ip ospf area** command gives you very granular control over interface-to-area mappings.

### Building the List of OSPF Interfaces

The following steps are taken when the OSPF routing process decides whether to use an interface and in which area to place it:

1.  If the interface configuration contains **ip ospf** ***number*** **area** ***area*** command with the *number* matching the OSPF process number, the interface is used by the OSPF process and placed in the specified area.
2.  For all other interfaces configured on the router, the IP address of the interface is matched with the **network** statements, starting with the most specific ones. The first **network** statement that matches the IP address of the interface is used to determine the OSPF area.

These steps are repeated every time you change the routing process configuration or IP-related interface configuration (change in IP address or configuration/removal of the **ip ospf area** interface configuration command).

### Best Practices

Whenever possible, minimize the amount of OSPF configuration. For example, all interfaces on a stub remote site router with two upstream WAN links should usually belong to the same OSPF area (Figure 1).

{{<figure src="/kb/tag/OSPF/OSPF_Area_RemoteSite.png" caption="Figure 1: Simple remote site design">}}

You can use the following minimum configuration on the stub router:

```
interface Loopback0
 ip address 10.0.0.1 255.255.255.255
!
interface FastEthernet0/0
 description site LAN
 ip address 10.2.0.1 255.255.255.0
!
interface Serial1/1
 description primary WAN
 ip address 10.1.0.1 255.255.255.252
!
interface Serial1/2
 description backup WAN
 ip address 10.1.0.5 255.255.255.252
!
router ospf 1
 log-adjacency-changes
 network 0.0.0.0 255.255.255.255 area 1
```

The **network 0.0.0.0 255.255.255.255 area 1** router configuration command ensures that all the new interfaces configured on the router after the OSPF process has been configured (for example, additional VLAN subnets) get included in OSPF area 1 automatically.

#### Securing the Interfaces

In most cases, you want to include all interfaces on a router in the OSPF routing process, but only run OSPF on transit interfaces. To make your OSPF configuration safer, use the **passive-interface default** router configuration command and enable OSPF hello protocol on individual interfaces with the **no passive-interface** router configuration command. For example, a host on the remote site LAN in Figure 1 should not be able to form an OSPF adjacency with the router and insert bogus routes into the OSPF area. To increase the security of the remote site router, use the following configuration:

```
interface Loopback0
 ip address 10.0.0.1 255.255.255.255
!
interface FastEthernet0/0
 ip address 10.2.0.1 255.255.255.0
!
interface Serial1/1
 ip address 10.1.0.1 255.255.255.252
!
interface Serial1/2
 ip address 10.1.0.5 255.255.255.252
!
router ospf 1
 log-adjacency-changes
 network 0.0.0.0 255.255.255.255 area 1
 passive-interface default
 no passive-interface Serial1/1
 no passive-interface Serial1/2
```

#### Multi-Area Configuration

In most cases, majority of the router's interfaces belong to one area. For example, a distribution-layer router might have all access links in one area and a few core links in another (backbone) area, as shown in Figure 2.

{{<figure src="/kb/tag/OSPF/OSPF_Area_Regional.png" caption="Figure 2: Regional router design">}}

If the access links in area 1 use different parts of IP address space than the core links, you can use two **network** statements (the most specific one will take precedence):

```
interface Loopback0
 ip address 10.0.0.1 255.255.255.255
!
interface Serial1/1
 description Core link #1
 ip address 10.2.0.1 255.255.255.252
!
interface Serial1/2
 description Core link #2
 ip address 10.2.0.5 255.255.255.252
!
interface Serial2/0.101
 ip address 10.1.0.1 255.255.255.0
!
router ospf 1
 log-adjacency-changes
 network 10.2.0.0 0.0.0.255 area 0
 network 0.0.0.0 255.255.255.255 area 1
```

Alternatively, you can assign individual interfaces to the backbone area with the **ip ospf area** interface configuration command:

```
interface Loopback0
 ip address 10.0.0.1 255.255.255.255
!
interface Serial1/1
 description Core link #1
 ip address 10.2.0.1 255.255.255.252
 ip ospf 1 area 0
!
interface Serial1/2
 description Core link #2
 ip address 10.2.0.5 255.255.255.252
 ip ospf 1 area 0
!
interface Serial2/0.101
 ip address 10.1.0.1 255.255.255.0
!
router ospf 1
 log-adjacency-changes
 network 0.0.0.0 255.255.255.255 area 1
```

#### Complex Scenarios

In networks without a clear IP addressing design that would separate the core links from the access links, it's best to avoid the **network** router configuration command and assign individual interfaces to specific OSPF areas.

{{<note warn>}}

This approach is maintenance-intensive (but also slightly more secure), as you have to specify OSPF area number each time you configure a new interface on the router. It's also harder to deduce the scope of OSPF routing solely from the router configuration.

{{</note>}}

The regional router's configuration from the previous section could be rewritten as follows:

```
interface Loopback0
 ip address 10.0.0.1 255.255.255.255
 ip ospf 1 area 1 
!
interface Serial1/1
 description Core link #1
 ip address 10.2.0.1 255.255.255.252
 ip ospf 1 area 0
!
interface Serial1/2
 description Core link #2
 ip address 10.2.0.5 255.255.255.252
 ip ospf 1 area 0
!
interface Serial2/0.101
 ip address 10.1.0.1 255.255.255.0
 ip ospf 1 area 1
!
router ospf 1
 log-adjacency-changes
```

### Bad Recommendations

Several training courses and textbooks promote yet another OSPF configuration practice: you should list the subnet and inverse mask of each individual interface with the **network** statement. Using this recommendation, the configuration of the regional router becomes unnecessarily complex:

```
interface Loopback0
 ip address 10.0.0.1 255.255.255.255
!
interface Serial1/1
 description Core link #1
 ip address 10.2.0.1 255.255.255.252
!
interface Serial1/2
 description Core link #2
 ip address 10.2.0.5 255.255.255.252
!
interface Serial2/0.101
 ip address 10.1.0.1 255.255.255.0
!
router ospf 1
 network 10.0.0.1 0.0.0.0 area 1
 network 10.1.0.0 0.0.0.255 area 1
 network 10.2.0.0 0.0.0.3 area 0
 network 10.2.0.4 0.0.0.3 area 0
 log-adjacency-changes
```

Listing the subnet of each individual interface with the **network** statement does not result in any advantage. This practice presents significant opportunities for errors, as you have to calculate IP subnet and reverse subnet mask, which is often a non-trivial operation.

### More Information

- [Network statements are no longer needed in OSPF configuration](/2007/07/network-statements-are-no-longer-needed/)
- [Be smart when using the OSPF network statement](/2007/07/be-smart-when-using-ospf-network/)
- [Network statements in the OSPF process are no longer order-dependent](/2006/11/network-statements-in-ospf-process-are/)
- [Configure OSPF on unnumbered interfaces](/2008/02/configure-ospf-on-unnumbered-interfaces/)
- [AI (Artificial Intelligence) in Cisco IOS release 12.4T](/2008/04/ai-artificial-intelligence-in-cisco-ios/)

<!--
Source code of the diagrams (SVG generator, recreated in December 2026)

#!/usr/bin/env python3
#
# Figures for "OSPF Area Configuration Best Practices" (netlab graph look).
# Generate the SVG files, then convert them to PNG:
#
#   python3 ospf-area-config-figures.py .
#   for f in OSPF_Area_RemoteSite OSPF_Area_Regional; do rsvg-convert -z 1.5 $f.svg -o $f.png; done
#
import sys

ORANGE, GREY, BORDER = '#ff9f01', '#e8e8e8', '#b0b0b0'
FONT = "'Source Sans Pro','Source Sans 3','Helvetica Neue',Helvetica,Arial,sans-serif"
W = 900
RX, RY = 78, 38

def area(x, y, w, h, label, bottom=False):
  ty = y + h - 16 if bottom else y + 30
  return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{GREY}" fill-opacity="0.75" stroke="{BORDER}" stroke-width="2"/>',
          f'<text x="{x+14}" y="{ty}" font-size="22" fill="#333">{label}</text>']

def node(p, name, sub=''):
  x, y = p
  o = [f'<ellipse cx="{x}" cy="{y}" rx="{RX}" ry="{RY}" fill="{ORANGE}" stroke="black" stroke-width="2"/>']
  if sub:
    o += [f'<text x="{x}" y="{y-4}" font-size="24" font-weight="bold" text-anchor="middle">{name}</text>',
          f'<text x="{x}" y="{y+22}" font-size="17" font-weight="bold" text-anchor="middle">{sub}</text>']
  else:
    o.append(f'<text x="{x}" y="{y+8}" font-size="24" font-weight="bold" text-anchor="middle">{name}</text>')
  return o

def link(a, b, width=3):
  return [f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#555" stroke-width="{width}"/>']

def text(x, y, lines, anchor='middle', size=17, color='#333', bold=False):
  w = ' font-weight="bold"' if bold else ''
  return [f'<text x="{x}" y="{y+k*(size+4)}" font-size="{size}" text-anchor="{anchor}" fill="{color}"{w}>{l}</text>'
          for k, l in enumerate(lines)]

def lan(p, lines):
  x, y = p
  return [f'<rect x="{x-90}" y="{y-30}" width="180" height="60" rx="10" fill="white" stroke="#888" stroke-width="2"/>'] + \
         text(x, y - 5, lines[:1], size=19) + text(x, y + 18, lines[1:], size=16)

def svg(body, height):
  return '\n'.join([f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" '
                    f'viewBox="0 0 {W} {height}" font-family="{FONT}">',
                    f'<rect x="0" y="0" width="{W}" height="{height}" fill="white"/>'] + body + ['</svg>'])

# Figure 1: simple remote site design
def remote_site():
  C, A1, A2, R, L = (450, 80), (230, 210), (670, 210), (450, 380), (450, 500)
  o = area(20, 20, W - 40, 230, 'Area 0')
  o += area(20, 170, W - 40, 400, 'Area 1', bottom=True)
  o += link(C, A1) + link(C, A2) + link(A1, R) + link(A2, R) + link(R, L)
  o += text(300, 300, ['primary WAN', 'Se1/1 10.1.0.1/30'], anchor='end')
  o += text(600, 300, ['backup WAN', 'Se1/2 10.1.0.5/30'], anchor='start')
  o += text(462, R[1] + RY + 28, ['Fa0/0'], anchor='start')
  o += node(C, 'Core') + node(A1, 'ABR-1') + node(A2, 'ABR-2')
  o += node(R, 'Remote', 'Lo0 10.0.0.1')
  o += lan(L, ['site LAN', '10.2.0.0/24'])
  return svg(o, 590)

# Figure 2: regional router design
def regional():
  C1, C2, R = (230, 90), (670, 90), (450, 290)
  S = [(200, 520), (450, 520), (700, 520)]
  BUS = 430
  o = area(20, 20, W - 40, 310, 'Area 0')
  o += area(20, 250, W - 40, 350, 'Area 1', bottom=True)
  o += link(C1, C2) + link(C1, R) + link(C2, R)
  o += text(296, 220, ['Core link #1', 'Se1/1 10.2.0.1/30'], anchor='end')
  o += text(604, 220, ['Core link #2', 'Se1/2 10.2.0.5/30'], anchor='start')
  # multipoint access subnet (Frame Relay subinterface)
  o += link(R, (R[0], BUS)) + link((S[0][0] - 60, BUS), (S[-1][0] + 60, BUS), width=5)
  for s in S:
    o += link((s[0], BUS), s)
  o += text(R[0] + 12, BUS - 46, ['Se2/0.101 10.1.0.1/24'], anchor='start')
  o += text(S[-1][0] + 66, BUS + 6, ['access links'], anchor='start')
  o += node(C1, 'Core-1') + node(C2, 'Core-2')
  o += node(R, 'Regional', 'Lo0 10.0.0.1')
  for k, s in enumerate(S):
    o += node(s, f'Site-{k+1}')
  return svg(o, 620)

FIGURES = {'OSPF_Area_RemoteSite': remote_site(), 'OSPF_Area_Regional': regional()}

for name, content in FIGURES.items():
  with open(f'{sys.argv[1]}/{name}.svg', 'w') as f:
    f.write(content)
-->
