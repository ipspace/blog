---
kb_section: OSPF
minimal_sidebar: true
pre_scroll: true
title: Conditional OSPF Default Route Origination
url: /kb/tag/OSPF/Conditional_Default_Route/
date: "2010-06-17 07:00:00"
tags: [ OSPF ]
ospf_tag: default
---
**Symptom:** The early implementations of the *Conditional OSPF default route origination* feature expected a route-map which referred to an IP access-list. The IP access list could match only classful prefixes (class-A, class-B, or class-C networks).
<!--more-->
**Solution:** A **route-map** used in the **default-information originate route-map** OSPF router configuration command can use an IP prefix list with the **match ip address prefix-list** ***name*** route map configuration command. The IP prefix-list can match classless IP prefixes, as long as the match is exact (the **le** and **ge** keywords are not allowed).

{{<note warn>}}

The Conditional OSPF default route advertisement feature recognizes only a very small subset of **match** conditions in the specified route map. BGP-related tests (including BGP communities and AS-path access lists) or source routing protocol tests (**match source-protocol bgp**) do not work.

{{</note>}}

{{<note info>}}

Internal BGP routes are ignored by the *Conditional OSPF default route origination* feature; even though an internal BGP route is matched by the specified route map, OSPF process does not originate the default route.

{{</note>}}

### Sample Configuration

Router X2 is an ASBR running OSPF and BGP. It inserts a default route into OSPF only when the IP prefix 172.18.64.0/18 is present in its routing table. As the 172.18.64.0/18 prefix is advertised by its BGP peer, X2 inserts a default route into OSPF only if its BGP session is operational and its BGP peer advertises the expected IP prefix.

{{<figure src="/kb/tag/OSPF/OSPF_Default_Sample_Network_Diagram.png" caption="Sample network diagram">}}

{{<note>}}

The BGP prefix used in the conditional OSPF default route feature should be a stable prefix in the upstream ISP's core network.

{{</note>}}

{{<printout caption="Relevant parts of router configuration">}}
hostname X2
!
router ospf 1
 log-adjacency-changes
 default-information originate always metric 15 route-map CoreRoutes
!
router bgp 65000
 no synchronization
 bgp log-neighbor-changes
 neighbor 10.0.1.4 remote-as 65000
 neighbor 10.0.1.4 update-source Loopback0
 neighbor 10.0.7.58 remote-as 65101
 no auto-summary
!
ip prefix-list CorePrefix seq 5 permit 172.18.64.0/18
!
route-map CoreRoutes permit 10
 match ip address prefix-list CorePrefix 
{{</printout>}}

### Debugging Conditional OSPF Default Route Origination

You can use the following **debug** commands to debug the conditional OSPF default route origination:

- Use **debug ip bgp updates** ***access-list*** to track BGP updates related to the prefixes on which the OSPF default route is based;
- Use **debug ip routing** ***access-list*** to track updates to the IP routing table.
- Use **debug ip ospf spf external** ***access-list*** to track origination of the OSPF default route.

{{<note warn>}}

Always use an IP access list in these **debug** commands; otherwise, the debugging printouts might saturate the router's CPU. Also make sure you've disabled console logging.

{{</note>}}

The following access lists have to be configured on X2 to support the debugging process:

{{<cc>}}IP access lists configured on X2{{</cc>}}
```
X2#show access-list
Standard IP access list 95
    10 permit 172.18.64.0
Standard IP access list 96
    10 permit 0.0.0.0 
```

The debugging is enabled with these commands:

```
X2#debug ip bgp updates 95
BGP updates debugging is on for access list 95 for address family: IPv4 Unicast
X2#debug ip routing 95
IP routing debugging is on for access list 95
X2#debug ip ospf spf external 96
OSPF spf external events debugging is on for access list 96
```

When the external BGP neighbor advertises IP prefix 172.18.64.0/18, X2 generates the following debugging printouts:

{{<cc>}}BGP debugging printouts{{</cc>}}
```
58.351: BGP(0): 10.0.7.58 rcvd UPDATE w/ attr: nexthop 10.0.7.58, origin i, metric 0, path 65101 65100
58.359: BGP(0): 10.0.7.58 rcvd 172.18.64.0/18
58.363: BGP(0): Revise route installing 1 of 1 routes for 172.18.64.0/18 -> 10.0.7.58(main) to main IP table 
```

{{<cc>}}IP routing debugging printouts{{</cc>}}
```
58.371: RT: add 172.18.64.0/18 via 10.0.7.58, bgp metric [20/0] 
58.371: RT: NET-RED 172.18.64.0/18 
```

{{<cc>}}OSPF debugging printouts{{</cc>}}
```
58.407: OSPF: Schedule partial SPF - type 5 id 0.0.0.0 adv rtr 10.0.1.5
58.411: OSPF: Service partial SPF 0/1/0
58.411: OSPF process partial spfQ entry
58.411: OSPF process partial spfQ entry
58.411: OSPF process partial spfQ LSA id 0.0.0.0: mask 0.0.0.0, type 5 adv_rtr 10.0.1.5, age 0,
  seq 0x80000001 (Area dummy area)
58.415: OSPF: Start partial processing Type 5 External LSA 0.0.0.0, mask 0.0.0.0, adv 10.0.1.5,
  age 0, seq 0x80000001, metric 15, metric-type 2
58.419: OSPF process partial spfQ entry 
```

When the BGP prefix is revoked, the following printouts are generated:

{{<cc>}}BGP debugging printouts{{</cc>}}
```
55.923: BGP(0): 10.0.7.58 rcv UPDATE about 172.18.64.0/18 -- withdrawn
55.923: BGP(0): no valid path for 172.18.64.0/18
55.923: BGP(0): nettable_walker 172.18.64.0/18 no best path 
```

{{<cc>}}IP routing debugging printouts{{</cc>}}
```
55.923: RT: del 172.18.64.0/18 via 10.0.7.58, bgp metric [20/0] 
55.923: RT: delete subnet route to 172.18.64.0/18
55.923: RT: NET-RED 172.18.64.0/18 
```

{{<cc>}}OSPF debugging printouts{{</cc>}}
```
55.927: OSPF: Schedule partial SPF - type 5 id 0.0.0.0 adv rtr 10.0.1.5
55.927: OSPF: Service partial SPF 0/1/0
55.927: OSPF process partial spfQ entry
55.927: OSPF process partial spfQ entry
55.927: OSPF process partial spfQ LSA id 0.0.0.0: mask 0.0.0.0, type 5 adv_rtr 10.0.1.5,
  age 3600, seq 0x80000002 (Area dummy area)
55.927: OSPF: Start partial processing Type 5 External LSA 0.0.0.0, mask 0.0.0.0, adv 10.0.1.5,
  age 3600, seq 0x80000002, metric 16777215, metric-type 2
55.927: OSPF process partial spfQ entry 
```

<!--
Source code of the sample network diagram (SVG generator, recreated in December 2026)

#!/usr/bin/env python3
#
# Figure for "Conditional OSPF default route origination based on classless
# IP prefixes" (netlab graph look). Generate the SVG file, then convert it:
#
#   python3 ospf-conditional-default-figure.py .
#   rsvg-convert -z 1.5 OSPF_Default_Sample_Network_Diagram.svg -o OSPF_Default_Sample_Network_Diagram.png
#
import sys

ORANGE, GREY, BORDER = '#ff9f01', '#e8e8e8', '#b0b0b0'
RED, BLUE, BROWN = '#b22222', '#1f5fa8', '#613913'
FONT = "'Source Sans Pro','Source Sans 3','Helvetica Neue',Helvetica,Arial,sans-serif"
W, H = 1060, 460
RX, RY = 78, 38

def box(x, y, w, h, label):
  return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{GREY}" stroke="{BORDER}" stroke-width="2"/>',
          f'<text x="{x+14}" y="{y+30}" font-size="22" fill="#333">{label}</text>']

def node(x, y, name, sub=''):
  o = [f'<ellipse cx="{x}" cy="{y}" rx="{RX}" ry="{RY}" fill="{ORANGE}" stroke="black" stroke-width="2"/>']
  if sub:
    o += [f'<text x="{x}" y="{y-4}" font-size="24" font-weight="bold" text-anchor="middle">{name}</text>',
          f'<text x="{x}" y="{y+22}" font-size="18" font-weight="bold" text-anchor="middle">{sub}</text>']
  else:
    o.append(f'<text x="{x}" y="{y+8}" font-size="24" font-weight="bold" text-anchor="middle">{name}</text>')
  return o

def line(a, b, color='#555', width=3, extra=''):
  return [f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{color}" stroke-width="{width}" {extra}/>']

def text(x, y, lines, color='#333', size=17, anchor='middle', bold=False):
  w = ' font-weight="bold"' if bold else ''
  return [f'<text x="{x}" y="{y+k*(size+4)}" font-size="{size}" text-anchor="{anchor}" fill="{color}"{w}>{l}</text>'
          for k, l in enumerate(lines)]

def figure():
  OSPF, X1, X2 = (150, 270), (420, 120), (420, 300)
  ISP, CORE = (690, 300), (930, 300)
  o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
       '<defs>']
  for name, col in (('red', RED), ('blue', BLUE), ('brown', BROWN)):
    o.append(f'<marker id="a-{name}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" '
             f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{col}"/></marker>')
  o += ['</defs>', f'<rect x="0" y="0" width="{W}" height="{H}" fill="white"/>']
  o += box(20, 20, 530, H - 40, 'AS 65000')
  o += box(590, 150, 200, H - 170, 'AS 65101')
  o += box(830, 150, 210, H - 170, 'AS 65100')
  # OSPF network
  o += [f'<rect x="{OSPF[0]-100}" y="{OSPF[1]-45}" width="200" height="90" rx="14" fill="white" stroke="#888" stroke-width="2"/>']
  o += text(OSPF[0], OSPF[1] - 5, ['OSPF network'], size=21)
  o += text(OSPF[0], OSPF[1] + 20, ['(area 0)'], size=17)
  # physical links
  o += line((OSPF[0] + 100, OSPF[1] - 30), (X1[0] - RX + 10, X1[1] + 15))
  o += line((OSPF[0] + 100, OSPF[1] + 20), (X2[0] - RX, X2[1]))
  o += line((X2[0] + RX, X2[1]), (ISP[0] - RX, ISP[1]))
  o += line((ISP[0] + RX, ISP[1]), (CORE[0] - RX, CORE[1]))
  # IBGP session between X1 and X2 loopbacks
  o += line((X1[0] - 20, X1[1] + RY), (X2[0] - 20, X2[1] - RY), BLUE, 3,
            'stroke-dasharray="4,5" marker-start="url(#a-blue)" marker-end="url(#a-blue)"')
  o += text(X1[0] - 32, (X1[1] + X2[1]) / 2 + 6, ['IBGP'], color=BLUE, anchor='end')
  # EBGP label
  o += text((X2[0] + ISP[0]) / 2, X2[1] - 12, ['EBGP'], color=BLUE)
  # prefix advertisement AS 65100 -> AS 65101 -> X2 (below the physical path)
  y = X2[1] + 80
  o += line((CORE[0], CORE[1] + RY + 4), (CORE[0], y), BROWN, 3)
  o += line((CORE[0], y), (X2[0] + 40, y), BROWN, 3)
  o += line((X2[0] + 40, y), (X2[0] + 40, X2[1] + RY + 2), BROWN, 3, 'marker-end="url(#a-brown)"')
  o += text(ISP[0], y + 26, ['172.18.64.0/18', 'AS path 65101 65100'], color=BROWN, bold=True)
  # conditional default route into OSPF
  o += line((X2[0] - RX - 4, X2[1] + 22), (OSPF[0] + 30, OSPF[1] + 50), RED, 4, 'marker-end="url(#a-red)"')
  o += text(OSPF[0] + 140, OSPF[1] + 95, ['default route (type-5 LSA, metric 15)',
                                            'only while 172.18.64.0/18 is in',
                                            'the routing table of X2'], color=RED, bold=True)
  o += node(*X1, 'X1', '10.0.1.4') + node(*X2, 'X2', '10.0.1.5')
  o += node(*ISP, 'ISP', '10.0.7.58') + node(*CORE, 'Core')
  return '\n'.join(o + ['</svg>'])

with open(f'{sys.argv[1]}/OSPF_Default_Sample_Network_Diagram.svg', 'w') as f:
  f.write(figure())
-->
