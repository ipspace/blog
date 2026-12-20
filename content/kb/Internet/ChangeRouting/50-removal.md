---
kb_section: ChangeRouting
minimal_sidebar: true
pre_scroll: true
title: Slow Removal of the Old Protocol
date: 2007-10-01 08:00:00+0200
---
After you have verified that the new routing protocol runs between all routers in your network and produces similar results to the old routing protocol, it's time to start removing the old routing protocol.

{{<note>}}

If you're migrating between OSPF and IS-IS, it's possible to closely match the old and the new network topology (as long as you set the IS-IS costs manually and use long IS-IS metrics), as they are both cost-based link-state routing protocols. Migrating from EIGRP to OSPF or IS-IS might slightly change the routing topology due to different cost calculation algorithms.

{{</note>}}

The removal of the old routing protocol should be done in small chunks using the following steps:

1. Select a contiguous set of routers to be migrated. Ensure that the old routing protocol remains in one contiguous piece.

{{<note>}}

When you're migrating from OSPF to another routing protocol, it's best to eliminate OSPF area by area and remove area 0 last.

{{</note>}}

2. Decide on a maintenance window. Prepare the execution and test timeline and decide on the rollback deadline.
3. Completely remove the old routing protocol from the selected routers (it's a single configuration command: **no router *protocol id***).
4. Wait a few seconds for the routing tables to be adjusted throughout the network.
5. Check the routing tables on all routers in your network. They should still contain the same IP prefixes as before, but some of them would be derived from the new routing protocol, as they are no longer present in the old one.
6. Check the end-to-end connectivity between critical points in your network.

If the checks fail and you are not able to troubleshoot the problem before the rollback deadline, simply revert back to the previous configuration. You might want to store the router configurations in NVRAM ([or on an archive server](/kb/Internet/ConfigArchive/)) before the start of the migration process and use the [configuration rollback feature of Cisco IOS](/kb/Internet/ConfigReplace/) to revert to the pre-migration configuration.

After all the checks have been successfully completed, commit the new router configuration to NVRAM and save it on a central server (you use one, right?). When the whole network has been successfully migrated, and there are no remains of the old routing protocol left, change the administrative distance of the new routing protocol to its default value.

{{<note warn>}}

Do not change the administrative distance of the new routing protocol until the migration is finished. Never change the administrative distance of the new routing protocol on routers still running both protocols.

{{</note>}}
