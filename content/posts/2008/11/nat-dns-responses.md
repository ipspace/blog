---
date: 2008-11-26 07:00:00+01:00
tags: [ NAT, DNS ]
title: Network Address Translation of DNS Responses
rescued: 2026-12-19 08:00:00
---
{{<ct3_rescue>}}

Several NAT implementations, including Cisco IOS, perform 
Application Level Gateway (ALG) translations (modifications of packet payload based on translated NAT addresses).

For example, Cisco IOS can translate the *inside* IP addresses in DNS responses to match the corresponding *outside* (global) IP addresses. Not surprisingly, it can only do DNS ALG translation for the static NAT translations configured with **ip nat inside source static** and **ip nat outside source static** commands without the **route-map** option.
<!--more-->
{{<note warn>}}
NAT DNS translation does not work for addresses specified in a NAT pool if the NAT translation using the pool specifies the **overload** option. It also doesn't work for overloaded interface addresses, static PAT mappings, or static NAT mappings with a **route-map** option.
{{</note>}}

### Sample Network

All the printouts in this were generated in a simple network with an inside DNS server (dnsmasq container) and an outside DNS client server (Linux container). The network topology is displayed in Figure 1; the corresponding *netlab* topology is at the end of the blog post.

{{<figure src="/2008/11/NAT_DNS_Topology.png" caption="Figure 1: Simple network using NAT">}}

_netlab_ deploys the following configuration on the NAT router:

{{<cc>}}Cleaned-up NAT router configuration{{</cc>}}
```
version 17.18
service timestamps debug datetime msec
service timestamps log datetime msec
!
hostname nat
!
ip host client 172.16.0.2
ip host server 10.0.10.3
no ip domain lookup
ip domain name lab
ip cef
!
interface Loopback0
 ip address 10.0.0.1 255.255.255.255
!
interface Ethernet0/1
 description nat -> client [stub]
 ip address 172.16.0.1 255.255.255.0
 ip nat outside
!
interface Ethernet0/2
 description nat -> server
 ip address 10.0.10.1 255.255.255.0
 ip nat inside
!
ip nat log translations syslog
ip nat inside source static 10.0.10.3 172.16.0.5 extendable
ip nat inside source list Inside interface Ethernet0/1 overload
!
ip access-list standard Inside
 10 permit 10.0.10.0 0.0.0.255
!
end
```

### DNS Requests to Inside DNS Server

If an outside client makes a DNS request to an inside DNS server, the router translates local inside IP addresses in the response to corresponding global inside IP addresses in the translated response (Figure 2).

{{<figure src="/2008/11/NAT_DNS_Inside_Server.png" caption="Figure 2: DNS query to inside server">}}

You can observe the details of the translation in the next two screenshots from Wireshark. The first one (Figure 3) was taken on the Inside LAN; the IP address in the DNS response is still the original inside local address (10.0.0.5). The second screenshot (Figure 4) was taken on the Outside LAN; the IP address in the DNS response has been translated to the inside global address (192.168.0.2) corresponding to the local address 10.0.0.5.

{{<figure src="/2008/11/NAT_DNS_Inside_Reply.png" caption="Figure 3: DNS reply captured at the DNS server's Ethernet interface">}}

{{<figure src="/2008/11/NAT_DNS_Outside_Reply.png" caption="Figure 4: DNS reply captured at the client's Ethernet interface">}}

{{<note>}}
The Cisco IOS NAT ALG would also change the TTL field in the DNS response to zero (the change is not visible in the screenshots because *dnsmasq*  already sets the TTL to zero). The change prevents any outside DNS resolvers from caching the response. This behavior might significantly increase the load on the inside DNS server.
{{</note>}}

The translations of DNS requests can also be monitored on the router with the **debug ip nat detailed** command. The DNS query from an outside client to the inside DNS server resulted in the following printout:

{{<cc>}}Translation of DNS queries (A and AAAA){{</cc>}}
```
%IPNAT-6-NAT_CREATED: Created udp 10.0.10.3:53 172.16.0.5:53 172.16.0.2:45253 172.16.0.2:45253
NAT: Entry assigned id 10
NAT*: o: udp (172.16.0.2, 45253) -> (172.16.0.5, 53) [58008]
NAT*: o: udp (172.16.0.2, 45253) -> (172.16.0.5, 53) [58009]
NAT: o: udp (172.16.0.2, 45253) -> (172.16.0.5, 53) [58008]
NAT: s=172.16.0.2, d=172.16.0.5->10.0.10.3 [58008]
NAT: o: udp (172.16.0.2, 45253) -> (172.16.0.5, 53) [58009]
NAT: s=172.16.0.2, d=172.16.0.5->10.0.10.3 [58009]
```

The DNS response sent by the inside DNS server produced this printout:

{{<cc>}}Translation of DNS response{{</cc>}}
```
NAT*: i: udp (10.0.10.3, 53) -> (172.16.0.2, 45253) [12921]
NAT*: i: udp (10.0.10.3, 53) -> (172.16.0.2, 45253) [12922]
NAT: i: udp (10.0.10.3, 53) -> (172.16.0.2, 45253) [12921]
NAT: DNS resource record 10.0.10.3 -> 172.16.0.5
NAT: s=10.0.10.3->172.16.0.5, d=172.16.0.2 [12921]
NAT: i: udp (10.0.10.3, 53) -> (172.16.0.2, 45253) [12922]
NAT: s=10.0.10.3->172.16.0.5, d=172.16.0.2 [12922]
```

#### Usage Scenarios

The translation of inside-to-outside DNS responses can be used when the same inside (or DMZ) DNS serves both internal clients and external visitors. In most cases, the same effects can be achieved more easily with external hosted DNS services (most DNS registrars offer hosted DNS services); you might need this functionality only in NAT-based multihoming.

{{<note warn>}}
Do not forget that the NAT translation of DNS replies works only when the inside server uses NAT (not PAT) translation. Static NAT translations or dynamic translations using pools without the **overload** option can be used.
{{</note>}}

### DNS Requests to Outside DNS Server

When a DNS reply traverses the outside-to-inside boundary, the router performing NAT translates all statically mapped inside global addresses into inside local addresses. The translation is performed only if you use static unconditional NAT translation for the inside server (identical to the inside-to-outside scenario).

{{<figure src="/2008/11/NAT_DNS_Outside_Server.png" caption="Figure 5: DNS query to outside server">}}

#### Usage Scenarios

Translation of outside-to-inside DNS responses allows you to design networks where the outside DNS server is used to resolve the IP address of an inside server. For example, the www.example.com in the Figure 5 could be used as the company's public web server (hopefully in a more secure environment, not connected to the same inside LAN as the workstations) and the inside clients could access it using the same public DNS server they use to access the Internet.

{{<note>}}

This technique works only if the publicly-accessible inside server uses static NAT translation with no extra options.

{{</note>}}

### Appendix: netlab Lab Topology

I used the following lab topology to create the printouts and packet captures in this article:

{{<printout>}}
provider: clab

plugin: [ files ]

nodes:
  nat:
    device: iol
    config.inline: |
      interface {{ interfaces[0].ifname }}
        ip nat outside
        !
      interface {{ interfaces[1].ifname }}
        ip nat inside
        !
      ip nat log translations syslog
      ip nat inside source list Inside interface {{ interfaces[0].ifname }} overload
      ip nat inside source static {{ 
         hostvars.server.interfaces[0].ipv4|ipaddr('address') }} {{ 
         interfaces[0].ipv4|ipaddr(5)|ipaddr('address') }} extendable
      !
      ip access-list standard Inside
        permit {{ interfaces[1].ipv4|ipaddr('address') }} 0.0.0.255

  client:
    device: linux
    module: [ services ]
    services.dns.ipv4: 172.16.0.5
  server:
    device: dnsmasq

links:
- interfaces: [ nat, client ]
  name: Outside
  prefix.ipv4: 172.16.0.0/24
- interfaces: [ nat, server ]
  name: Inside
  prefix.ipv4: 10.0.10.0/24
{{</printout>}}

**Notes:**

* The lab has a Cisco IOL NAT gateway, an outside Linux client, and an inside dnsmasq DNS server.
* I assigned **names** to links to remember their NAT roles
* Static IPv4 prefixes are used on the links, as we need a static IPv4 address in the `client.services.dns.ipv4` parameter.
* The **config.inline** NAT parameter specifies the parts of the Cisco IOS configuration that _netlab_ doesn't handle yet, including a NAT static mapping between the inside DNS server and the fifth IP address on the outside interface (172.16.0.5)
* The outside (global) IP address assigned to the DNS server is used as the DNS server IP address on the client.

<!--
Source code of the diagrams in Figures 1, 2, and 5 (SVG generator, December 2026)

#!/usr/bin/env python3
#
# Figures for "Network Address Translation of DNS Responses" (netlab graph look),
# drawn from the netlab lab topology at the end of the blog post.
# Generate the SVG files, then convert them to PNG:
#
#   python3 nat-dns-figures.py .
#   for f in NAT_DNS_Topology NAT_DNS_Inside_Server NAT_DNS_Outside_Server; do rsvg-convert -z 1.5 $f.svg -o $f.png; done
#
import sys

ORANGE, GREY, BORDER = '#ff9f01', '#e8e8e8', '#b0b0b0'
BLUE, RED, GREEN = '#1f5fa8', '#b22222', '#2e7d32'
FONT = "'Source Sans Pro','Source Sans 3','Helvetica Neue',Helvetica,Arial,sans-serif"
W = 1000
RX, RY = 80, 36
COLORS = {'blue': BLUE, 'red': RED, 'green': GREEN}

def svg(body, height):
  o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" '
       f'viewBox="0 0 {W} {height}" font-family="{FONT}">', '<defs>']
  for name, col in COLORS.items():
    o.append(f'<marker id="a-{name}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4" markerHeight="4" '
             f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{col}"/></marker>')
  o += ['</defs>', f'<rect x="0" y="0" width="{W}" height="{height}" fill="white"/>']
  return '\n'.join(o + body + ['</svg>'])

def area(x, y, w, h, label):
  return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{GREY}" stroke="{BORDER}" stroke-width="2"/>',
          f'<text x="{x+14}" y="{y+h-14}" font-size="20" fill="#333">{label}</text>']

def node(p, name, sub):
  x, y = p
  return [f'<ellipse cx="{x}" cy="{y}" rx="{RX}" ry="{RY}" fill="{ORANGE}" stroke="black" stroke-width="2"/>',
          f'<text x="{x}" y="{y-3}" font-size="24" font-weight="bold" text-anchor="middle">{name}</text>',
          f'<text x="{x}" y="{y+20}" font-size="15" font-weight="bold" text-anchor="middle">{sub}</text>']

def link(a, b, label):
  (x1, y), (x2, _) = a, b
  lx = (x1 + x2) / 2
  return [f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="#555" stroke-width="3"/>',
          f'<rect x="{lx-80}" y="{y-14}" width="160" height="26" rx="5" fill="white" stroke="{BORDER}"/>',
          f'<text x="{lx}" y="{y+5}" font-size="16" text-anchor="middle" fill="#333">{label}</text>']

def text(x, y, lines, color='#333', size=16, anchor='middle', bold=False):
  w = ' font-weight="bold"' if bold else ''
  col = COLORS.get(color, color)
  return [f'<text x="{x}" y="{y+k*(size+4)}" font-size="{size}" text-anchor="{anchor}" fill="{col}"{w}>{l}</text>'
          for k, l in enumerate(lines)]

def arrow(x1, x2, y, color):
  return [f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{COLORS[color]}" stroke-width="4" '
          f'marker-end="url(#a-{color})"/>']

def boxed(x, y, w, lines, color):
  """Bold label in a white box centered at x, top edge at y."""
  h = 12 + 21 * len(lines)
  return [f'<rect x="{x-w/2}" y="{y}" width="{w}" height="{h}" rx="6" fill="white" stroke="{BORDER}"/>'] + \
         text(x, y + 23, lines, color, size=17, bold=True)

def packet(x, y, lines, color):
  """Packet contents box centered at x, top edge at y."""
  h = 10 + 20 * len(lines)
  return [f'<rect x="{x-110}" y="{y}" width="220" height="{h}" rx="6" fill="white" stroke="{COLORS[color]}" stroke-width="2"/>'] + \
         text(x, y + 22, lines, color, size=15)

Y = 0
def topology(y, height):
  """Client, NAT router, and DNS server; returns node positions and drawing."""
  C, N, S = (150, y), (500, y), (850, y)
  o = area(20, 20, 480, height - 40, 'Outside') + area(500, 20, 480, height - 40, 'Inside')
  o += link(C, N, 'Outside 172.16.0.0/24') + link(N, S, 'Inside 10.0.10.0/24')
  o += text(N[0] - RX - 8, y + 34, ['Eth0/1 .1', 'ip nat outside'], anchor='end', size=15)
  o += text(N[0] + RX + 8, y + 34, ['Eth0/2 .1', 'ip nat inside'], anchor='start', size=15)
  nodes = node(C, 'client', '172.16.0.2') + node(N, 'nat', 'Lo0 10.0.0.1') + node(S, 'server', '10.0.10.3')
  return C, N, S, o, nodes

def figure1():
  C, N, S, o, nodes = topology(150, 330)
  o += boxed(N[0], 40, 300, ['static NAT: 10.0.10.3 (inside local)', '= 172.16.0.5 (inside global)'], 'blue')
  o += text(C[0], C[1] + 62, ['DNS server: 172.16.0.5'], size=15)
  o += text(S[0], S[1] + 62, ['dnsmasq DNS server'], size=15)
  return svg(o + nodes, 330)

def figure2():
  C, N, S, o, nodes = topology(250, 560)
  # DNS query: client -> 172.16.0.5, translated to 10.0.10.3
  o += arrow(C[0] + 20, N[0] - 30, 90, 'blue') + arrow(N[0] + 30, S[0] - 20, 90, 'blue')
  o += packet((C[0] + N[0]) / 2, 104, ['DNS query', '172.16.0.2 → 172.16.0.5'], 'blue')
  o += packet((N[0] + S[0]) / 2, 104, ['DNS query', '172.16.0.2 → 10.0.10.3'], 'blue')
  # DNS response: answer 10.0.10.3 translated to 172.16.0.5
  o += arrow(S[0] - 20, N[0] + 30, 330, 'red') + arrow(N[0] - 30, C[0] + 20, 330, 'green')
  o += packet((N[0] + S[0]) / 2, 344, ['DNS response', '10.0.10.3 → 172.16.0.2', 'answer: 10.0.10.3'], 'red')
  o += packet((C[0] + N[0]) / 2, 344, ['DNS response', '172.16.0.5 → 172.16.0.2', 'answer: 172.16.0.5'], 'green')
  o += boxed(N[0], 425, 270, ['DNS ALG translates the address', 'in the answer section'], 'green')
  return svg(o + nodes, 560)

def lan(x, y, label):
  """Multi-access segment, centered at (x, y)."""
  return [f'<rect x="{x-80}" y="{y-20}" width="160" height="40" rx="12" fill="white" stroke="#555" stroke-width="2"/>',
          f'<text x="{x}" y="{y+6}" font-size="16" text-anchor="middle" fill="#333">{label}</text>']

def figure5():
  D, N, L, C, Wb = (150, 330), (500, 330), (690, 330), (870, 330), (690, 500)
  height = 640
  o = area(20, 20, 480, height - 40, 'Outside') + area(500, 20, 480, height - 40, 'Inside')
  o += link(D, N, 'Outside 172.16.0.0/24')
  o += [f'<line x1="{N[0]}" y1="{N[1]}" x2="{C[0]}" y2="{C[1]}" stroke="#555" stroke-width="3"/>',
        f'<line x1="{L[0]}" y1="{L[1]}" x2="{Wb[0]}" y2="{Wb[1]}" stroke="#555" stroke-width="3"/>']
  o += lan(L[0], L[1], 'Inside 10.0.10.0/24')
  o += text(N[0] - RX - 8, N[1] + 34, ['Eth0/1 .1', 'ip nat outside'], anchor='end', size=15)
  o += text(N[0] + RX + 8, N[1] + 46, ['Eth0/2 .1', 'ip nat inside'], anchor='start', size=15)
  o += text(D[0], D[1] + 62, ['DNS server for', 'example.com'], size=15)
  o += text(C[0], C[1] + 62, ['DNS client'], size=15)
  o += text(Wb[0], Wb[1] + 62, ['www.example.com'], size=15)
  o += boxed(Wb[0] + 175, Wb[1] - 30, 180, ['static NAT: 10.0.10.3', '= 172.16.0.5'], 'blue')
  o += boxed(440, 440, 270, ['DNS ALG translates the address', 'in the answer section'], 'green')
  # DNS query: inside client -> outside DNS server (interface overload)
  o += arrow(C[0] - 20, N[0] + 30, 60, 'blue') + arrow(N[0] - 30, D[0] + 20, 60, 'blue')
  o += packet((N[0] + C[0]) / 2, 72, ['DNS query: www.example.com', '10.0.10.4 → 172.16.0.2'], 'blue')
  o += packet((D[0] + N[0]) / 2, 72, ['DNS query: www.example.com', '172.16.0.1 → 172.16.0.2'], 'blue')
  # DNS response: answer 172.16.0.5 translated to 10.0.10.3
  o += arrow(D[0] + 20, N[0] - 30, 160, 'red') + arrow(N[0] + 30, C[0] - 20, 160, 'green')
  o += packet((D[0] + N[0]) / 2, 172, ['DNS response', '172.16.0.2 → 172.16.0.1', 'answer: 172.16.0.5'], 'red')
  o += packet((N[0] + C[0]) / 2, 172, ['DNS response', '172.16.0.2 → 10.0.10.4', 'answer: 10.0.10.3'], 'green')
  nodes = node(D, 'dns', '172.16.0.2') + node(N, 'nat', 'Lo0 10.0.0.1') + \
          node(C, 'client', '10.0.10.4') + node(Wb, 'www', '10.0.10.3')
  return svg(o + nodes, height)

FIGURES = {'NAT_DNS_Topology': figure1(), 'NAT_DNS_Inside_Server': figure2(),
           'NAT_DNS_Outside_Server': figure5()}

for name, content in FIGURES.items():
  with open(f'{sys.argv[1]}/{name}.svg', 'w') as f:
    f.write(content)
-->
