---
date: 2017-02-01T08:21:00.000+01:00
tags: [ automation, data center, Ansible ]
title: Managing Network Services Configuration with Ansible
url: /2017/02/managing-network-services-configuration/
---
In the last few weeks, I've seen numerous questions along the lines of "*how do I manage VLANs on my switch with Ansible*". You can look at this question from two perspectives: the low-level details (*which modules do I use, how do I push commands to the box...*) or the high-level challenges (*how do I make sure actual device state matches desired device state*). Obviously I'm interested in the latter.
<!--more-->
{{<note warn>}}
This article was written in January 2017 for Ansible release 2.2. Ansible networking has changed a lot since then (for example, you would use the **network_cli** connection and the standard Ansible authentication variables with network devices), so don't expect the examples to work with recent Ansible releases.
{{</note>}}

Tools like Puppet or Chef are great at managing *desired device state*, making sure the *actual state of a device* (for example, a list of VLANs configured on server-facing ports) eventually matches the specifications in a manifest (Puppet) or recipe (Chef).

Both of these tools manage only the parts of the device state supported by Puppet or Chef agents running on the device (or on a proxy node). While some vendors support a plethora of parameters (see, for example, [Nexus OS Puppet agent documentation](https://github.com/cisco/cisco-network-puppet-module/tree/master#resource-by-tech)), others support the minimum viable subset that gets them a tick-in-the-RFP (interfaces, port channels and VLANs).

### Device State Management with Ansible

You can manage any component of a network device's state with Ansible. Ideally, you'd manage the whole device configuration with Ansible and replace the old configuration with a new one on every change, making it exceedingly simple to add or remove services or other components of device state. The "only" component required on the device is *configuration replace* functionality available in [numerous network operating systems](/2016/10/network-automation-rfp-requirements/) including Arista EOS, Cisco IOS, Cisco IOS-XR, Cumulus Linux and Junos.

Unfortunately, most brownfield environments cannot use the *replace configuration on every change* approach, either due to existing processes, inconsistent device configuration management (changes being implemented manually), or non-unified device configurations.

The best one can do in such environments is to manage individual service state (VLANs, VXLAN, BGP neighbors, VRF…) with Ansible.

### Service State Management with Ansible

Simplistic implementations of service state management use a service (or device) data model to create device configurations and push them to the devices regardless of what's already configured on the device and what potential conflicts might arise.

More sophisticated solutions usually implement an algorithm similar to the same mechanisms used by Puppet or Chef agents:

- Check the current device state (*assert your assumptions*)
- Execute commands that modify or add device state using tools like NAPALM, `<vendor>_config` Ansible code modules, or service-specific modules like `nxos_vlan`.

{{<note info>}}For more information about Ansible networking modules and numerous hands-on examples, watch the [Ansible for Networking Engineers](https://www.ipspace.net/Ansible_for_Networking_Engineers) webinar.{{</note>}}

- Check the new device state and verify it matches the desired state.

The crucial element in these approaches is the answer to the question *what happens to other services that are not listed in the desired state*. There are at least four possible answers:

- *Desired state as specified in a data model* describes only the services that have to be added. The above three steps are good enough to implement this approach;
- *Desired state explicitly lists new/modified and obsolete (to be removed) services* similar to how you delete files with Ansible using a **state: absent** parameter in the **file** module. The above three steps need to be modified with extra configuration elements for deleting obsolete services;
- *Desired state is authoritative but not enforced*. Services not listed in the desired state should not be configured on the box, but they are not removed. Ansible playbook could report them, or fail when encountering them;
- *Desired state is authoritative and enforced*. Extra services configured on the devices are automatically removed.

#### Examples

Assuming the following VLAN services data model…

```
vlans:
  - { id: "1", name: "default" }
  - { id: "100", name: "mgmt", subnet: "172.16.1.0/24"}
  - { id: "101", name: "web",  subnet: "192.168.201.0/24"}
  - { id: "110", name: "db",   subnet: "192.168.202.0/24"}
```

… this simple playbook configures the desired VLANs on a Nexus OS switch (approach #1)

```
---
- hosts: all
  tasks:
  - nxos_vlan:
      provider: "{{cli}}"
      vlan_id: "{{item.id}}"
      state:   "{{item.state | default('present') }}"
      admin_state: "{{ item.admin | default('up') }}"
      name:    "{{item.name}}"
    with_items: "{{vlans}}"
```

The **nxos_vlan** module already supports the **state** parameter. Deleting a VLAN is as simple as adding a **state** key to a VLAN dictionary:

```
vlans:
  - { id: "1", name: "default" }
  - { id: "100", name: "mgmt", subnet: "172.16.1.0/24"}
  - { id: "101", name: "web",  subnet: "192.168.201.0/24", state: absent}
  - { id: "110", name: "db",   subnet: "192.168.202.0/24"}
```

If you want to identify extraneous VLANs configured on a switch, use the **existing_vlans_list** list returned by the **nxos_vlan** module and do a set difference between the desired VLAN list and the existing VLAN list. This playbook uses that approach:

```
---
- hosts: all
  name:  configure VLANs
  tasks:
  - nxos_vlan:
      provider: "{{cli}}"
      vlan_id: "{{item.id}}"
      state:   "{{item.state | default('present') }}"
      admin_state: "{{ item.admin | default('up') }}"
      name:    "{{item.name}}"
    with_items: "{{vlans}}"
    register: vlan_state
  - set_fact: vlans_list="{{vlan_state.results[0].existing_vlans_list}}"
  - set_fact: target_list="{{ vlans|map(attribute='id')|list }}"
  - fail:
      msg: >
        Extra VLANs configured on {{inventory_hostname}} -
        {{vlans_list | difference(target_list)}}
    when: "{{ vlans_list | difference(target_list) }}"
```

Finally, you can remove extraneous VLANs with another **nxos_vlan** call:

```
---
- hosts: all
  name:  configure VLANs
  tags:  VLAN
  tasks:
  - nxos_vlan:
      provider: "{{cli}}"
      vlan_id: "{{item.id}}"
      state:   "{{item.state | default('present') }}"
      admin_state: "{{ item.admin | default('up') }}"
      name:    "{{item.name}}"
    with_items: "{{vlans}}"
    register: vlan_state
#
# Merging the three set_fact calls into a single convoluted expression
# is left as an exercise for the reader
#
  - set_fact: vlans_list="{{vlan_state.results[0].existing_vlans_list}}"
  - set_fact: target_list="{{ vlans|map(attribute='id')|list }}"
  - set_fact: extra_vlans="{{ vlans_list|difference(target_list) }}"
  - nxos_vlan:
      provider: "{{cli}}"
      vlan_id: "{{item }}"
      state:   absent
    with_items: "{{extra_vlans}}"
    when: "{{ extra_vlans }}"
```

### Overlapping Services

In some cases, special considerations should be given to replacing already-configured services, for example:

- Configuring VRF on an interface belonging to a different VRF;
- Configuring **access-vlan** on an interface belonging to another VLAN.

In both cases, one should ask, "*Is this a valid service replacement request or a potentially crippling typo?"* and act accordingly. The answer to this dilemma depends solely on the business logic and service decommissioning/provisioning processes.

If, however, the service management process requires an explicit decommissioning of old services before a new service can be configured on the same set of resources (example: interfaces), then the Ansible playbooks implementing the service provisioning process SHOULD check the resource state (for example: *is there a VRF configured on this interface*) before changing the network device configuration.

### Useful Links

- [Ansible for Networking Engineers](https://www.ipspace.net/Ansible_for_Networking_Engineers) webinar
- [Ansible networking modules](https://web.archive.org/web/20170212131020/https://docs.ansible.com/ansible/list_of_network_modules.html) (archived)
- [Manage DHCP pools](https://github.com/ipspace/ansible-examples/tree/master/DHCP-Pools) with Ansible
- [Create VLANs on Nexus OS](https://github.com/ipspace/NetOpsWorkshop/blob/552cb6509a71b2251c3feef37b8e8dc1d3a648d4/Ansible/Networking/nexus-vlan.yml)
