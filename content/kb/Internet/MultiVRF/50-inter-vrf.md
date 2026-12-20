---
kb_section: MultiVRF
minimal_sidebar: true
pre_scroll: true
title: Implementing Local Inter-VRF Connectivity
date: 2009-09-02 08:00:00+0200
---
Sometimes users local to a particular site will need access to the video equipment located at that site. In our scenario, users connected to the LAN interface of the *Site* router would like to access the web camera connected to the VLAN interface belonging to the *Video* VRF. The desired traffic flow is displayed in Figure 7.

{{<figure src="/kb/Internet/MultiVRF/InterVRFConnectivity.png" caption="Figure 7: Desired inter-VRF traffic flow">}}

Traditionally, you could implement this request in the MPLS VPN framework with an *overlapping VPN* solution or route leaking between VRFs. In this section, you'll see how you can use Network Address Translation (NAT) to achieve the same results.

To allow communication between the LAN users and the camera, the router needs to forward packets sent to IP address *192.168.3.2* from the global IP routing table to the *FastEthernet0/0.20* subinterface. The easiest way to implement this requirement is with a static host route installed in the global IP routing table pointing to the VRF interface. You can see the relevant router configuration in Listing 11 and the resulting entry in the IP routing table in Listing 12.

{{<cc>}}Listing 11: Static host route from the global IP routing table to the Video VRF{{</cc>}}
```
Site#show run | include ip route
ip route 192.168.3.2 255.255.255.255 FastEthernet0/0.20 192.168.3.2
```

{{<cc>}}Listing 12: The host route toward the camera in the global IP routing table{{</cc>}}
```
Site#show ip route 192.168.3.2
Routing entry for 192.168.3.2/32
  Known via "static", distance 1, metric 0
  Routing Descriptor Blocks:
  * 192.168.3.2, via FastEthernet0/0.20
      Route metric is 0, traffic share count is 1
```

Next, we have to configure network address translation (NAT) between source hosts in the global routing table and a service in the VRF (we don't want the VRF to have a route back to the local corporate LAN). On Cisco IOS, that cannot be done with the classic NAT configuration commands; you have to use the *NAT Virtual Interface* (NVI) configuration commands.

The NVI configuration commands are similar to the traditional NAT configuration commands, but do not impose a strict *inside/outside* view; every interface on which NAT has to be performed is marked with the **ip nat enable** command. Furthermore, the **ip nat inside source** command is replaced with the **ip nat source** command. As you can see from the NAT-related configuration of the Site router (Listing 13), NAT configuration using NVI configuration commands is no more complex than traditional NAT.

{{<cc>}}Listing 13: NAT configuration on the Site router{{</cc>}}
```
interface FastEthernet0/0
 ip address 10.5.3.1 255.255.255.0
 ip nat enable
!
interface FastEthernet0/0.20
 encapsulation dot1Q 20
 ip vrf forwarding Video
 ip address 192.168.3.1 255.255.255.0
 ip nat enable
!
ip nat log translations syslog
ip nat source list Camera interface FastEthernet0/0.20 overload
!
ip access-list extended Camera
 permit ip any host 192.168.3.2
```
