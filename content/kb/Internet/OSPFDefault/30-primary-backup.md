---
kb_section: OSPFDefault
minimal_sidebar: true
pre_scroll: true
title: Primary/Backup Link Selection
date: 2008-07-01 08:00:00+0200
---
In the preceding section, the routers within the OSPF backbone area selected the closest exit point to the Internet based on internal OSPF cost toward the ASBR. If you want to implement the primary/backup Internet link design, you should change the metrics of the default routes advertised by X1 and X2. For example, if you want to use X1 as the primary Internet gateway (and X2 serving solely as a backup) as displayed in Figure 4, X1 should advertise the OSPF default route with a lower E2 metric than that of X2. (E2 metrics should be used because OSPF does not consider internal cost toward the ASBR when comparing E2 routes.)

{{<figure src="/kb/Internet/OSPFDefault/PrimaryBackupDefault.jpg" caption="Figure 4: Primary/backup Internet connection design">}}

To change the metric of the OSPF default route, use the **metric-type** and **metric** options of the **default-information originate** command. The configuration in Listing 7 changes the metric of the default route advertised by X1.

{{<note>}}

The **metric-type** parameter is missing from the configuration, as Cisco IOS does not include the default parameter values in the configuration even if you configure them.

{{</note>}}

{{<cc>}}Listing 7: Default route origination on X1{{</cc>}}
```
router ospf 1
 default-information originate metric 10
```

With the changed external default route LSAs in the OSPF topology database (Listing 8), all core routers use X1 as the primary Internet gateway (Listing 9).

{{<cc>}}Listing 8: Default routes with different metrics in the OSPF topology database{{</cc>}}
```
A3#show ip ospf data ext 0.0.0.0 | exc Options|LS|Check|TOS|Length

            OSPF Router with ID (10.0.1.1) (Process ID 1)

                Type-5 AS External Link States

  Link State ID: 0.0.0.0 (External Network Number )
  Advertising Router: X1
  Network Mask: /0
        Metric Type: 2 (Larger than any link state path)
        Metric: 10
        Forward Address: 0.0.0.0
        External Route Tag: 1

  Link State ID: 0.0.0.0 (External Network Number )
  Advertising Router: X2
  Network Mask: /0
        Metric Type: 2 (Larger than any link state path)
        Metric: 20
        Forward Address: 0.0.0.0
        External Route Tag: 1
```

{{<cc>}}Listing 9: A3 uses X1 as the exit point to the Internet{{</cc>}}
```
A3#show ip route 0.0.0.0
Routing entry for 0.0.0.0/0, supernet
  Known via "ospf 1", distance 110, metric 10, candidate default path
  Tag 1, type extern 2, forward metric 51
  Last update from 10.2.1.1 on FastEthernet0/0, 00:04:59 ago
  Routing Descriptor Blocks:
  * 10.2.1.1, from 10.0.1.4, 00:04:59 ago, via FastEthernet0/0
      Route metric is 10, traffic share count is 1
      Route tag 1
```
