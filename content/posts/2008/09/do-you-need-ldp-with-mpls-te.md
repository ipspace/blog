---
date: 2008-09-24 06:57:00+02:00
tags: [ MPLS, traffic engineering, MPLS VPN ]
title: Do You Need LDP with MPLS TE?
url: /2008/09/do-you-need-ldp-with-mpls-te/
needs_fix: true
lastmod: 2026-12-18 08:00:00
---
An [anonymous commenter](/2008/08/is-label-imposed-in-case-of-penultimate/#comments) to my [implicit NULL/PHP post](/2008/08/is-label-imposed-in-case-of-penultimate/) made a very valid point:

> Most Cisco documentation states that you must enable LDP before doing MPLS-TE, which is a complete fallacy.

If you\'re using MPLS TE simply to shift IP traffic around your network, he\'s absolutely right: there is no need to run LDP if you have an IP-only network. If you\'re running MPLS VPN or BGP on edges/MPLS in the core, the answer becomes "it depends." 
<!--more-->
{{<ct3_rescue>}}

The VPN data forwarding model in MPLS VPN technology requires an end-to-end LSP between each pair of PE routers. The end-to-end LSP is usually established automatically with LDP (or TDP) and selected based on the VPN route's next-hop as propagated with MP-BGP.

The large-scale network designs that [run BGP only on the edge (PE) routers and use MPLS to propagate IP traffic across the network core](/2012/01/bgp-free-service-provider-core-in/) have the same end-to-end LSP requirements.

When you introduce MPLS TE tunnels in an MPLS VPN network, the continuous end-to-end LSP must be preserved even when the traffic flows across the MPLS TE tunnel. There are several ways to ensure the continuous end-to-end LSP between PE routers:

- The MPLS TE tunnel is created on a PE router and terminates at another PE router. The end-to-end LSP required to forward MPLS VPN data is the tunnel LSP

{{<figure src="/2008/09/ct3-MPLS_TE_VPN_PE-PE.png" caption="Figure 1: PE-to-PE MPLS TE tunnel">}}

- The MPLS TE tunnel is created on a P router, but terminates on a PE router. The LDP-created LSP from an upstream PE router is automatically stitched together with the MPLS TE LSP, resulting in a continuous end-to-end LSP.

{{<figure src="/2008/09/ct3-MPLS_TE_VPN_P-PE.png" caption="Figure 2: P-to-PE MPLS TE tunnel">}}

- The MPLS TE tunnel is created on a P router or terminates on a P router. A directed LDP session (enabled with the **mpls ip** interface configuration command on the tunnel head-end) has to be run across the MPLS TE tunnel to ensure a continuous LSP across the tunnel

{{<figure src="/2008/09/ct3-MPLS_TE_VPN_P-P.png" caption="Figure 3: P-to-P MPLS TE tunnel">}}

If the LDP session is not run across a tunnel that ends on a P router, the MPLS VPN packet entering the tunnel will lose the top label when arriving at the tunnel tail end, and the tunnel tail end will try to switch the packet based on an MPLS VPN label which was assigned by another router (egress PE router), resulting in broken MPLS VPN connectivity (Figure 4). The packet might also get propagated in an unpredictable direction.

{{<figure src="/2008/09/ct3-MPLS_TE_VPN_P-P_Failure.png" caption="Figure 4: Data forwarding failure across a P-to-P tunnel with no LDP">}}

<!--
Source code of the Figure 1-4 diagrams (SVG generator, recreated in December 2026)

#!/usr/bin/env python3
#
# Figures for "MPLS Traffic Engineering in MPLS VPN environment"
# (netlab graph look). Generate the SVG files, then convert them to PNG:
#
#   python3 mpls-te-vpn-figures.py .
#   for f in ct3-MPLS_TE_VPN_*.svg; do rsvg-convert -z 1.5 $f -o ${f%.svg}.png; done
#
import sys

ORANGE, GREY, BORDER = '#ff9f01', '#e8e8e8', '#b0b0b0'
TE, LDP, TLDP, VPN = '#b22222', '#613913', '#1f5fa8', '#2e7d32'
FONT = "'Source Sans Pro','Source Sans 3','Helvetica Neue',Helvetica,Arial,sans-serif"

W = 1000
NODES = ['PE-A', 'P1', 'P2', 'PE-B']
X = [130, 383, 617, 870]                   # router positions
Y, RX, RY = 140, 70, 34                    # router row, ellipse radii

def svg(overlays, height=270):
  o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" '
       f'viewBox="0 0 {W} {height}" font-family="{FONT}">', '<defs>']
  for name, col in (('te', TE), ('ldp', LDP), ('tldp', TLDP)):
    o.append(f'<marker id="a-{name}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" '
             f'markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{col}"/></marker>')
  o += ['</defs>',
        f'<rect x="0" y="0" width="{W}" height="{height}" fill="white"/>',
        f'<rect x="20" y="20" width="{W-40}" height="{height-40}" fill="{GREY}" stroke="{BORDER}" stroke-width="2"/>']
  for a, b in zip(X, X[1:]):                # physical links
    o.append(f'<line x1="{a+RX}" y1="{Y}" x2="{b-RX}" y2="{Y}" stroke="#555" stroke-width="3"/>')
  o += overlays
  for x, n in zip(X, NODES):
    o += [f'<ellipse cx="{x}" cy="{Y}" rx="{RX}" ry="{RY}" fill="{ORANGE}" stroke="black" stroke-width="2"/>',
          f'<text x="{x}" y="{Y+9}" font-size="26" font-weight="bold" text-anchor="middle">{n}</text>']
  return '\n'.join(o + ['</svg>'])

def tunnel(i, j, label):
  """MPLS TE tunnel from router i to router j, drawn above the routers."""
  x1, x2, y = X[i], X[j], Y - RY - 52
  return [f'<path d="M{x1},{Y-RY} C{x1},{y} {x1+40},{y} {x1+70},{y} L{x2-70},{y} '
          f'C{x2-40},{y} {x2},{y} {x2},{Y-RY-4}" fill="none" stroke="{TE}" stroke-width="6" marker-end="url(#a-te)"/>',
          f'<text x="{(x1+x2)/2}" y="{y-10}" font-size="20" text-anchor="middle" fill="{TE}" font-weight="bold">{label}</text>']

def row_y(row):
  return Y + RY + 30 + row * 38

def lsp(i, j, kind, label, row=0):
  """LSP segment from router i to router j, drawn below the routers."""
  x1, x2, y = X[i], X[j], row_y(row)
  col, dash = (TE, '') if kind == 'te' else (LDP, 'stroke-dasharray="10,6"')
  return [f'<line x1="{x1}" y1="{y}" x2="{x2-6}" y2="{y}" stroke="{col}" stroke-width="4" {dash} marker-end="url(#a-{kind})"/>',
          f'<circle cx="{x1}" cy="{y}" r="5" fill="{col}"/>',
          f'<text x="{(x1+x2)/2}" y="{y+24}" font-size="18" text-anchor="middle" fill="{col}">{label}</text>']

def tldp(i, j, row=0):
  """Directed LDP session between routers i and j."""
  x1, x2, y = X[i], X[j], row_y(row)
  return [f'<line x1="{x1+8}" y1="{y}" x2="{x2-8}" y2="{y}" stroke="{TLDP}" stroke-width="3" stroke-dasharray="4,5" '
          f'marker-start="url(#a-tldp)" marker-end="url(#a-tldp)"/>',
          f'<text x="{(x1+x2)/2}" y="{y+24}" font-size="18" text-anchor="middle" fill="{TLDP}">directed LDP session</text>']

def stack(x, y, labels):
  """Label stack (top label first) centered at x, top edge at y."""
  o, w, h = [], 92, 26
  for k, (txt, col) in enumerate(labels):
    o += [f'<rect x="{x-w/2}" y="{y+k*h}" width="{w}" height="{h}" fill="white" stroke="{col}" stroke-width="2.5"/>',
          f'<text x="{x}" y="{y+k*h+19}" font-size="17" text-anchor="middle" fill="{col}" font-weight="bold">{txt}</text>']
  return o

def cross(x, y, r=22):
  return [f'<line x1="{x-r}" y1="{y-r}" x2="{x+r}" y2="{y+r}" stroke="#d00000" stroke-width="7" stroke-linecap="round"/>',
          f'<line x1="{x-r}" y1="{y+r}" x2="{x+r}" y2="{y-r}" stroke="#d00000" stroke-width="7" stroke-linecap="round"/>']

def failure():
  """P-to-P tunnel without LDP: P2 receives a packet with the VPN label on top."""
  y = row_y(0)
  o = tunnel(1, 2, 'MPLS TE tunnel (no LDP session)')
  o += [f'<line x1="{X[0]}" y1="{y}" x2="{X[1]-6}" y2="{y}" stroke="{LDP}" stroke-width="4" marker-end="url(#a-ldp)"/>',
        f'<line x1="{X[1]}" y1="{y}" x2="{X[2]-6}" y2="{y}" stroke="{TE}" stroke-width="4" marker-end="url(#a-te)"/>',
        f'<line x1="{X[2]+30}" y1="{y}" x2="{X[3]-6}" y2="{y}" stroke="#999" stroke-width="3" stroke-dasharray="6,6"/>',
        f'<text x="{(X[0]+X[1])/2}" y="{y-10}" font-size="17" text-anchor="middle" fill="#333">packet</text>']
  o += stack((X[0]+X[1])/2, y + 14, [('LDP', LDP), ('VPN', VPN)])
  o += stack((X[1]+X[2])/2, y + 14, [('TE', TE), ('VPN', VPN)])
  o += stack(X[2], y + 14, [('VPN', VPN)])
  o += cross(X[2] + 58, Y - RY + 6)
  tx = X[2] + 62
  for k, line in enumerate(('P2 cannot switch a packet based on', 'the VPN label assigned by PE-B:',
                            'packet dropped (or misrouted)')):
    o.append(f'<text x="{tx}" y="{y+32+k*22}" font-size="17" fill="#d00000">{line}</text>')
  return o

FIGURES = {
  'ct3-MPLS_TE_VPN_PE-PE': svg(tunnel(0, 3, 'MPLS TE tunnel') +
                               lsp(0, 3, 'te', 'end-to-end LSP = MPLS TE tunnel LSP')),
  'ct3-MPLS_TE_VPN_P-PE': svg(tunnel(1, 3, 'MPLS TE tunnel') +
                              lsp(0, 1, 'ldp', 'LDP LSP') + lsp(1, 3, 'te', 'MPLS TE LSP')),
  'ct3-MPLS_TE_VPN_P-P': svg(tunnel(1, 2, 'MPLS TE tunnel') + tldp(1, 2) +
                             lsp(0, 1, 'ldp', 'LDP LSP', row=1) + lsp(1, 2, 'te', 'MPLS TE LSP', row=1) +
                             lsp(2, 3, 'ldp', 'LDP LSP', row=1) +
                             lsp(1, 2, 'ldp', 'LDP LSP across the tunnel', row=2), height=340),
  'ct3-MPLS_TE_VPN_P-P_Failure': svg(failure(), height=330),
}

for name, content in FIGURES.items():
  with open(f'{sys.argv[1]}/{name}.svg', 'w') as f:
    f.write(content)
-->
