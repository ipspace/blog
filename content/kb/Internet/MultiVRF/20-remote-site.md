---
kb_section: MultiVRF
minimal_sidebar: true
pre_scroll: true
title: Remote Site Implementation
date: 2009-09-02 08:00:00+0200
---
The initial router configuration of the *Site* router (Listing 1) should be familiar to any enterprise networking engineer: we need to configure the router's LAN and WAN interfaces, create a loopback interface, and start an IP routing process that will be used in the enterprise network.

{{<cc>}}Listing 1: Initial configuration of the Site router{{</cc>}}
```
hostname Site
!
interface Loopback0
 ip address 10.0.1.1 255.255.255.255
!
interface FastEthernet0/0
 ip address 10.5.3.1 255.255.255.0
!
interface Serial1/0
 description WAN uplink
 ip address 10.0.7.5 255.255.255.252
 encapsulation ppp
!
router ospf 1
 log-adjacency-changes
 network 0.0.0.0 255.255.255.255 area 0
!
end
```

The Multi-VRF configuration might be a bit unfamiliar if you have never configured MPLS VPN. Before working on anything else, we have to create the Virtual Routing and Forwarding table (VRF) with the **ip vrf** command. Each VRF needs a unique *route distinguisher* (RD) and (optionally) a set of *route targets* (RT). In most cases, RT and RD are specified in the *AS:nn* format, where *AS* is the autonomous system number allocated to your organization and *nn* is an internal 32-bit number identifying the VPN.

{{<note>}}

Route targets should not be required for proper operation of Multi-VRF functionality, but I still recommend that you configure them in order to avoid potential Cisco IOS bugs.

{{</note>}}

If you don't have a public AS number, you can use a private AS number (they range from 64512 to 65535). 65000 will be used as the AS number in the sample configurations. Now that we have the RD/RT values, we can configure VRF on the *Site* router (Listing 2).

{{<cc>}}Listing 2: VRF configuration on the Site router{{</cc>}}
```
ip vrf Video
 rd 65000:1
 route-target both 65000:1
```

When the VRF is configured, you can attach individual interfaces to it with the **ip vrf forwarding** interface configuration command. We have to create a VLAN subinterface for the VLAN (to which the camera will be connected) and a tunnel interface for the WAN uplink (Listing 3).

{{<cc>}}Listing 3: VPN interfaces on the Site router{{</cc>}}
```
interface Tunnel0
 ip vrf forwarding Video
 ip unnumbered FastEthernet0/0.20
 tunnel source Loopback0
 tunnel destination 10.0.1.3
!
interface FastEthernet0/0.20
 encapsulation dot1Q 20
 ip vrf forwarding Video
 ip address 192.168.3.1 255.255.255.0
```

Finally, we have to configure a dynamic routing protocol or static routing in the VRF to give the router the information it needs to forward the IP packets received through the VRF interfaces. A simple default route pointing to the tunnel interface is enough for our needs (Listing 4).

{{<cc>}}Listing 4: Static routing in the Video VRF{{</cc>}}
```
ip route vrf Video 0.0.0.0 0.0.0.0 Tunnel0
```

{{<note warn>}}

Although the devices connected to a VRF cannot access devices connected to other VRFs or global interfaces, they can nonetheless access the router's services, including its *Telnet*, *SSH*, or *HTTP* server. Whenever you connect an untrusted device to an interface of your router, you should protect the router.

{{</note>}}
