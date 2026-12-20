---
kb_section: MultiVRF
minimal_sidebar: true
pre_scroll: true
title: Implementing the Central Gateway
date: 2009-09-02 08:00:00+0200
---
The central gateway implementation is as straightforward as the remote site implementation: you have to configure the global interfaces, the global routing process, the VRF interfaces, and the VRF routing. Static routes will be used for the VRF routing. The VRF default route points to the interface connecting the enterprise network with the external vendor. A static host route pointing to the correct tunnel interface is used for each remote site video camera. The relevant parts of the central gateway configuration are included in Listing 10.

{{<note>}}

Using static host routes instead of subnet routes further limits the number of devices the external vendor can access in your network. For example, the external vendor cannot access remote site routers due to routing constraints.

{{</note>}}

{{<cc>}}Listing 10: Configuration of the central gateway{{</cc>}}
```
hostname CGW
!
ip vrf Video
 rd 65000:0
 route-target export 65000:0
 route-target import 65000:0
!
interface Loopback0
 ip address 10.0.1.3 255.255.255.255
!
interface Tunnel0
 description Remote Site
 ip vrf forwarding Video
 ip unnumbered FastEthernet0/1
 tunnel source Loopback0
 tunnel destination 10.0.1.1
!
interface FastEthernet0/0
 description Data Center LAN interface
 ip address 10.2.2.2 255.255.255.0
!
interface FastEthernet0/1
 description Link to physical security vendor
 ip vrf forwarding Video
 ip address 192.168.0.1 255.255.255.0
!
router ospf 1
 log-adjacency-changes
 network 0.0.0.0 255.255.255.255 area 0
!
ip route vrf Video 0.0.0.0 0.0.0.0 192.168.0.2
ip route vrf Video 192.168.3.2 255.255.255.255 Tunnel0
!
end
```
