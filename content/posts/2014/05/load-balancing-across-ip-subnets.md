---
date: 2014-05-16T09:00:00.000+02:00
tags: [ data center, load balancing ]
title: Load Balancing Across IP Subnets
url: /2014/05/load-balancing-across-ip-subnets/
---
One of my readers sent me this question:

> I have a data center with huge L2 domains. I would like to move routing down to the top of the rack, however I'm stuck with a load-balancing question: how do load-balancers work if you have routed network and pool members that are multiple hops away? How is that possible to use with Direct Return?

There are multiple ways to make load balancers work across multiple subnets:
<!--more-->
- Make sure the load balancer is in the forwarding path from the server to the client, so the return traffic hits the load balancer, which translates the source (server) IP address.

{{<note>}}You usually need multiple forwarding domains (VLANs or VRFs) to make this work.{{</note>}}

- Use *source NAT*, where the load balancer changes the client's IP address to the load balancer's IP address. As the return IP address belongs to the load balancer, the return (server-to-client) traffic goes through the load balancer even when it's not in the forwarding path.
- With Direct Server Return (DSR), use IP-over-IP tunneling (or whatever tunneling mechanism is supported by both the load balancer and the server) to get the client packets from the load balancer to the desired server. The return traffic is sent from the server straight to the client anyway.

Haven't heard about Direct Server Return? Don't worry, you'll find all you need to know in [this short video](https://my.ipspace.net/bin/get?watch=yes&id=X1%20-%20Direct%20Server%20Return.mp4):

{{<figure src="/2014/05/s400-DSR.png" link="https://my.ipspace.net/bin/get?watch=yes&id=X1%20-%20Direct%20Server%20Return.mp4">}}

### More Information

- The [Data Center 3.0 webinar](https://www.ipspace.net/Data_Center_3.0_for_Networking_Engineers) has a whole (2-hour) section on [scale-out architectures and load balancing](https://www.ipspace.net/Load_Balancing_and_Scale-Out_Application_Architectures);
- You'll find in-depth details of DSR in [Linux Virtual Server documentation](https://www.linuxvirtualserver.org/Documents.html).
