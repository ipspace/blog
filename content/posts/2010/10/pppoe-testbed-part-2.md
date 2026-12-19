---
date: 2010-10-14 13:50:00+02:00
tags: [ IPv6, workshop, service providers ]
title: PPPoE Testbed
url: /2010/10/pppoe-testbed-part-2/
rescued: 2026-12-18 08:00:00
---
During my last [*Building IPv6 Service Provider Core*](https://www.ipspace.net/Building_IPv6_Service_Provider_Core) webinar, I got a lot of questions about IPv6 over PPPoE (obviously we're close to widespread IPv6 implementation; I never got PPPoE questions before). I wanted to test various scenarios in my IPv6 lab and thus enabled PPPoE on an Ethernet link between CE and PE routers.

This time I wanted to test multiple configurations in parallel ... no problem thanks to the versatile PPPoE implementation in Cisco.
<!--more-->
On the server:

- Define multiple PPPoE server groups bound to different virtual templates;
- Attach a PPPoE server group to a VLAN subinterface;

On the client:

- Use multiple *dialer pools* to connect to different PPPoE servers over VLAN subinterfaces;
- Tie dialer interfaces to different dialer pools.

The relevant parts of the router configurations are included below:

### PPPoE Server Configuration

``` code
bba-group pppoe SPA
 virtual-template 10
!
bba-group pppoe SPB
 virtual-template 20
!
interface FastEthernet0/0
 no ip address
 no shutdown
!
interface FastEthernet0/0.100
 encapsulation dot1Q 100
 pppoe enable group SPA
!
interface FastEthernet0/0.200
 encapsulation dot1Q 200
 pppoe enable group SPB
!
interface Virtual-Template10
 description *** Template for PPPoE group A (VLAN 100) ***
 mtu 1480
 ... 
!
interface Virtual-Template20
 description *** Template for PPPoE group B (VLAN 200) ***
 mtu 1480
 ... 
```

### PPPoE Client Configuration

``` code
interface FastEthernet0/1
 no ip address
 no shutdown
!
interface FastEthernet0/1.100
 description *** PPPoE toward server group A ***
 encapsulation dot1Q 100
 pppoe-client dial-pool-number 1
!
interface FastEthernet0/1.200
 description *** PPPoE toward server group B ***
 encapsulation dot1Q 200
 pppoe-client dial-pool-number 2
!
interface Dialer1
 mtu 1480
 no ip address
 encapsulation ppp
 dialer pool 1
 dialer-group 1
 ...
!
interface Dialer2
 mtu 1480
 ip address negotiated
 encapsulation ppp
 dialer pool 2
 dialer-group 2
 ...
```

And the IPv6 support over PPPoE? Works surprisingly well. I was able to configure IPv6 autoconfiguration (each virtual access interface gets a /64; DHCP is used to propagate the DNS information) and prefix delegation with DHCP (the virtual access interface remains unnumbered; a /64 is delegated to the CPE router via DHCP).

The following article explains the step-by-step PPPoE configuration process:

{{<ct3_rescue>}}

A router running Cisco IOS can act as a PPPoE client or server, allowing you to set up a simple PPPoE testbed consisting of just two routers (extra devices are needed if you want to simulate the actual transmission delay of a DSL connection).

{{<figure src="/2010/10/ct3-ADSL_Testbed.png" caption="PPPoE testbed">}}

#### Client Configuration

Use the following configuration commands to configure a PPPoE client:

Set the router's name (optional)

```
hostname PPPoE-Client
!
```

Create a *global* PPPoE group

```
bba-group pppoe global
!
```

Inside interface configuration

```
interface FastEthernet0/0
 description Inside interface
 ip address 10.0.0.5 255.255.255.0
 no ip redirects
!
```

Enable PPPoE in group *global* on the outside interface. Add the interface into a dialer pool (1) that can be used in Dialer interfaces.

```
interface FastEthernet0/1
 description PPPoE interface
 no ip address
 pppoe enable group global
 pppoe-client dial-pool-number 1
!
```

Create the dialer interface

```
interface Dialer0
 description PPPoE dialer interface
 !
```

IP address will be negotiated with the PPPoE server

```
 ip address negotiated
 !
```

MTU size has to be reduced on the PPPoE interfaces due to PPPoE framing overhead

```
 ip mtu 1492
 !
```

Specify the encapsulation type (PPP is required for PPPoE)

```
 encapsulation ppp
 !
```

Associate the *dialer* interface with a dial pool (configured on the Fast Ethernet interface)

```
 dialer pool 1
 !
```

Associate the *dialer* interface with a dial-on-demand group

```
 dialer-group 1
 !
```

PPP will use CHAP authentication with *username*=test and *password*=test. Authentication will be used only on outgoing calls; the remote end does not need to authenticate.

```
 ppp authentication chap callout optional
 ppp chap hostname test
 ppp chap password 0 test
!
```

Static default route points to the PPPoE interface

```
ip route 0.0.0.0 0.0.0.0 Dialer0
!
```

The dialer list object is required to complete the dial-on-demand configuration.

```
dialer-list 1 protocol ip permit
```

#### Server Configuration

The server configuration is similar to the client configuration; the major differences are:

- A virtual template used for incoming PPPoE requests is configured within the **bba-group**.
- A **VirtualTemplate** interface is used instead of the **Dialer** interface.
- A local IP address pool is defined for the clients that request an IP address from the server.

Set the router's name (optional)

```
hostname PPPoE-Server
!
```

Define the username and password used by the PPPoE client.

```
username test password 0 test
!
```

Create the *global* PPPoE group that uses **virtual-template 1** for incoming PPPoE requests.

```
bba-group pppoe global
 virtual-template 1
!
```

The **Loopback0** interface is used as the source IP address for virtual access interfaces.

```
interface Loopback0
 ip address 172.16.0.12 255.255.255.255
!
```

PPPoE group *global* is enabled on the **FastEthernet** interface. Since this group specifies a virtual template for incoming PPPoE sessions, the router becomes a PPPoE server.

```
interface FastEthernet0/0
 ip address 10.0.0.6 255.255.255.0
 pppoe enable group global
!
```

Virtual template for incoming PPPoE sessions. The interface is unnumbered and has MTU set to 1492 (see above).

```
interface Virtual-Template1
 ip unnumbered Loopback0
 ip mtu 1492
 !
```

The IP addresses for remote PPPoE clients will be taken from the *PPPoE* address pool

```
 peer default ip address pool PPPoE
 !
```

Incoming calls use CHAP authentication

```
 ppp authentication chap callin
 !
```

The PPPoE server refuses to authenticate on incoming calls, preventing potential authentication failures on clients that have not configured a username for the PPPoE server's hostname.

```
 ppp chap refuse callin
 !
```

Address pool for PPPoE clients

```
ip local pool PPPoE 172.16.0.20 172.16.0.29
```

### Complete Router Configurations

{{<printout caption="Client configuration">}}
version 12.4
service timestamps debug uptime
service timestamps log uptime
no service password-encryption
!
hostname PPPoE-Client
!
no aaa new-model
ip cef
!
archive
 log config
  hidekeys
!
bba-group pppoe global
!
interface Loopback0
 ip address 172.16.0.11 255.255.255.255
!
interface FastEthernet0/0
 description Inside interface
 ip address 10.0.0.5 255.255.255.0
 no ip redirects
!
interface FastEthernet0/1
 description PPPoE interface
 no ip address
 pppoe enable group global
 pppoe-client dial-pool-number 1
!
interface Dialer0
 description PPPoE dialer interface
 ip address negotiated
 ip mtu 1492
 encapsulation ppp
 dialer pool 1
 dialer-group 1
 ppp authentication chap callout optional
 ppp chap hostname test
 ppp chap password 0 test
!
ip route 0.0.0.0 0.0.0.0 Dialer0
!
no ip http server
no ip http secure-server
!
dialer-list 1 protocol ip permit
!
control-plane
!
line con 0
 exec-timeout 0 0
 privilege level 15
 logging synchronous
 ip netmask-format decimal
line aux 0
line vty 0 4
!
end 
{{</printout>}}

{{<printout caption="Server configuration">}}
version 12.4
service timestamps debug uptime
service timestamps log uptime
no service password-encryption
!
hostname PPPoE-Server
!
no aaa new-model
ip cef
!
username test password 0 test
!
archive
 log config
  hidekeys
!
ip tcp synwait-time 5
!
bba-group pppoe global
 virtual-template 1
!
interface Loopback0
 ip address 172.16.0.12 255.255.255.255
!
interface FastEthernet0/0
 ip address 10.0.0.6 255.255.255.0
 pppoe enable group global
!
interface Virtual-Template1
 ip unnumbered Loopback0
 ip mtu 1492
 peer default ip address pool PPPoE
 ppp authentication chap callin
 ppp chap refuse callin
!
router ospf 1
 log-adjacency-changes
!
ip local pool PPPoE 172.16.0.20 172.16.0.29
!
no ip http server
no ip http secure-server
!
!
control-plane
!
line con 0
 exec-timeout 0 0
 privilege level 15
 logging synchronous
 ip netmask-format decimal
line aux 0
line vty 0 4
!
end 
{{</printout>}}

<!--
Source code of the PPPoE testbed diagram (SVG generator, recreated in December 2026)

#!/usr/bin/env python3
#
# Figure for "PPPoE testbed" (netlab graph look). Generate the SVG file,
# then convert it to PNG:
#
#   python3 pppoe-testbed-figure.py .
#   rsvg-convert -z 1.5 ct3-ADSL_Testbed.svg -o ct3-ADSL_Testbed.png
#
import sys

ORANGE, GREY, BORDER = '#ff9f01', '#e8e8e8', '#b0b0b0'
PPP, IFC = '#b22222', '#333'
FONT = "'Source Sans Pro','Source Sans 3','Helvetica Neue',Helvetica,Arial,sans-serif"
W, H = 1060, 330
RX, RY = 100, 42
CLIENT, SERVER, LAN = (350, 190), (800, 190), (110, 190)

def node(x, y, name, sub):
  return [f'<ellipse cx="{x}" cy="{y}" rx="{RX}" ry="{RY}" fill="{ORANGE}" stroke="black" stroke-width="2"/>',
          f'<text x="{x}" y="{y-5}" font-size="23" font-weight="bold" text-anchor="middle">{name}</text>',
          f'<text x="{x}" y="{y+22}" font-size="17" font-weight="bold" text-anchor="middle">{sub}</text>']

def text(x, y, lines, anchor='middle', color=IFC, size=16, bold=False):
  w = ' font-weight="bold"' if bold else ''
  return [f'<text x="{x}" y="{y+k*(size+4)}" font-size="{size}" text-anchor="{anchor}" fill="{color}"{w}>{l}</text>'
          for k, l in enumerate(lines)]

def figure():
  (cx, cy), (sx, sy), (lx, ly) = CLIENT, SERVER, LAN
  o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
       '<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" '
       f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{PPP}"/></marker></defs>',
       f'<rect x="0" y="0" width="{W}" height="{H}" fill="white"/>',
       f'<rect x="20" y="20" width="{W-40}" height="{H-40}" fill="{GREY}" stroke="{BORDER}" stroke-width="2"/>']
  # inside LAN
  o += [f'<rect x="{lx-70}" y="{ly-36}" width="140" height="72" rx="10" fill="white" stroke="#888" stroke-width="2"/>']
  o += text(lx, ly - 4, ['inside LAN'], size=20, color='#333')
  o += text(lx, ly + 20, ['10.0.0.0/24'], size=17, color='#333')
  # Ethernet links
  o += [f'<line x1="{lx+70}" y1="{ly}" x2="{cx-RX}" y2="{cy}" stroke="#555" stroke-width="3"/>',
        f'<line x1="{cx+RX}" y1="{cy}" x2="{sx-RX}" y2="{sy}" stroke="#555" stroke-width="3"/>']
  o += text(cx - RX - 8, cy + 30, ['Fa0/0', '10.0.0.5/24'], anchor='end')
  o += text(cx + RX + 8, cy + 30, ['Fa0/1', 'PPPoE client'], anchor='start')
  o += text(sx - RX - 8, sy + 30, ['Fa0/0', '10.0.0.6/24', 'PPPoE server'], anchor='end')
  # PPP session over the PPPoE link
  y = cy - RY - 42
  o += [f'<path d="M{cx+40},{cy-RY+4} C{cx+40},{y} {cx+80},{y} {cx+120},{y} L{sx-120},{y} '
        f'C{sx-80},{y} {sx-40},{y} {sx-40},{sy-RY+4}" fill="none" stroke="{PPP}" stroke-width="5" '
        f'marker-start="url(#a)" marker-end="url(#a)"/>']
  o += text((cx + sx) / 2, y - 12, ['PPPoE session (CHAP user test)'], color=PPP, size=19, bold=True)
  o += text(cx + 20, y - 26, ['Dialer0', 'address from server'], anchor='end', color=PPP)
  o += text(sx - 20, y - 26, ['Virtual-Template1', 'unnumbered Lo0', 'pool 172.16.0.20-29'], anchor='start', color=PPP)
  o += node(cx, cy, 'PPPoE-Client', 'Lo0 172.16.0.11')
  o += node(sx, sy, 'PPPoE-Server', 'Lo0 172.16.0.12')
  o += text(cx, cy + RY + 60, ['default route via Dialer0'], color='#333', size=16)
  return '\n'.join(o + ['</svg>'])

with open(f'{sys.argv[1]}/ct3-ADSL_Testbed.svg', 'w') as f:
  f.write(figure())
-->
