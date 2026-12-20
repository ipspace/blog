---
kb_section: ChangeRouting
minimal_sidebar: true
pre_scroll: true
title: Summary
date: 2007-10-01 08:00:00+0200
---
In this article, you've seen one potential scenario that would help you change the routing protocol of your network. Although the process itself seems simple enough, it nevertheless requires thorough preparation and planning in larger networks:

* The old network topology has to be thoroughly documented (it's very important to discover all potential backdoor links between sites).
* The new routing protocol has to be designed and documented. Configuration changes for all routers should be prepared in advance, if possible using an automatic configuration generation tool.
* You should prepare automatic testing tools that would check migration readiness after the new routing protocol is deployed and correct network operation after the old routing protocol is removed from parts of your network.
* The whole process should be managed as a mission-critical project.
