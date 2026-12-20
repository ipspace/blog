---
kb_section: ConfigArchive
minimal_sidebar: true
pre_scroll: true
title: Configuration Archive Example
date: 2007-01-01 08:00:00+0100
---
Let's assume you have configured a web server to support PUT requests. To use that web server for Configuration Archive, use the Cisco IOS configuration commands from Listing 1.

{{<cc>}}Listing 1: Sample Configuration Archive configuration{{</cc>}}
```
! Web server host name (optional)
ip host WebServer 192.168.0.2
!
archive
 path http://WebServer/config/$h.cfg
 write-memory
!
! HTTP username+password; can also appear as part of path URL
!
ip http client username student
```

After the Configuration Archive has been configured, you can store the current router configuration into the archive with the **archive config** privileged mode command (Listing 2). The command displays the archived configuration file name and (if it fails) the error status.

{{<cc>}}Listing 2: Archiving current configuration{{</cc>}}
```
test#archive config
Storing http://WebServer/config/test.cfg-7 !
```

Similarly, the configuration is archived (if you've enabled the **write-memory** option) whenever the running configuration is stored into NVRAM (Listing 3).

{{<cc>}}Listing 3: Archiving the configuration during the write memory operation{{</cc>}}
```
fw#write memory
Building configuration...
[OK]
Storing http://WebServer/config/test.cfg-8 !
```

The names of the latest archived configurations can always be listed with the **show archive** command (Listing 4).

{{<cc>}}Listing 4: Circular buffer of archived configurations' file names{{</cc>}}
```
fw#show archive
The next archive file will be named http://WebServer/config/fw.cfg-11
 Archive #  Name
   0
   1       http://WebServer/config/fw.cfg-1
   2       http://WebServer/config/fw.cfg-2
   3       http://WebServer/config/fw.cfg-3
   4       http://WebServer/config/fw.cfg-4
   5       http://WebServer/config/fw.cfg-5
   6       http://WebServer/config/fw.cfg-6
   7       http://WebServer/config/fw.cfg-7
   8       http://WebServer/config/fw.cfg-8
   9       http://WebServer/config/fw.cfg-9
   10       http://WebServer/config/fw.cfg-10 <- Most Recent
   11
   12
   13
   14
```
