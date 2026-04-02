# Network Automation Testing Script

A simple python scripts that uses paramiko to automate Stratix 5700/52000 switch configuration

## Description

This script was developed to automated the testing of the switcn configuration configuration of Stratix 5700/5200. The design intention is to automate the output so that cross reference of design document and evidence gathering is simpler.  The following outsput are returned:

* A1 - Spanning Tree
* A2 - Port Interface Configurations
* A3 - SSH
* A4 - VLAN
* A5 - IGMP
* A6 - Manangement 
* A7 - Host Name
* A8 - Etherchannel



### Dependencies

* Paramiko

### Executing program


```
Python3 configTS.py
```



## Authors

Contributors names and contact info

OTNetworkGuy

## Version History
* 0.1
    * Initial Release

