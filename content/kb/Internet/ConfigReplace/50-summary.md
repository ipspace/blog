---
kb_section: ConfigReplace
minimal_sidebar: true
pre_scroll: true
title: Summary
date: 2007-03-01 08:00:00+0100
---
The *Configuration Replace and Rollback* functionality is a tool that will help you in emergency situations when you need to change the router configuration to a previous known state without reloading the device. As the feature relies on the *Contextual Configuration Diff* feature, it's not absolutely bulletproof; while it can handle most order-dependent IOS configuration constructs (like **access-lists** or **community-lists**), it fails when faced with a reordered **policy-map** statement.

This IOS feature also contains provisions for large networks that prepare the router configurations with centralized network management tools, as it allows you to replace the current router configuration with a new one and perform a rollback if the new configuration is not confirmed within the specified timeframe. It does not, however, solve the problem we're commonly facing: how do you recover a router when your configuration change has cut you off from it? Fortunately, IOS already includes a simple scripting tool (Embedded Event Manager applets) that you can use to implement the automatic rollback.
