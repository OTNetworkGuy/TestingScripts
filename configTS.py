#! /usr/local/Python_envs/Python3/bin/python3
import paramiko
import time
from getpass import getpass
import re
import datetime
ExecTime = datetime.datetime.now().strftime("%d-%b-%y %H:%M:%S")

output =""


version_pattern = re.compile(r' Version (\S+)')
model_pattern = re.compile(r'cisco (\S+).+bytes of memory\.')
serial_no_pattern = re.compile(r'Processor board ID (\S+)')
uptime_pattern = re.compile(r'(.+) uptime is (.*)')
stree_vlan_pattern = re.compile(r'\bVLAN\w+\b')
#stree_pri_pattern = re.compile(r'Bridge ID  Priority(.*)' )
print('Please Enter IP Address of switch:')
IP =  input()
lab_csr = {
	'host': IP,
	'username': 'admin',
	'password': 'switch'
}
print(f"\n{'#' * 55}\n Network Factory Acceptance Test \n{'#' * 55} ")
print('Enter Tester Name:')
Name  = input()
print('Enter Document Reference:')
DocRef = input()
print('Completed by'.ljust(18)+':'+ Name)
print('Executed On'.ljust(18)+':'+ ExecTime)
print('Executed By'.ljust(18)+':'+ Name)
print('Document Reference'.ljust(18)+':'+ DocRef)
print(f"\n{'#' * 55}\n  \n{'#' * 55} ")




def cisco_parse_version(host,username,password):
	try:
		#! setup file with host name and date

		print(f"\n{'#' * 55}\nConnecting to the Device {host}\n{'#' * 55} ")
		SESSION = paramiko.SSHClient()
		SESSION.set_missing_host_key_policy(paramiko.AutoAddPolicy())
		SESSION.connect(host, port=22,
						username=username,
						password=password,
						look_for_keys=False,
						allow_agent=False)

		DEVICE_ACCESS = SESSION.invoke_shell()
		#! Appendix A1 - Spanning Tree #!
		print(f"\n{'#' * 55}\nAppendix A1 - Spanning Tree Configuration\n{'#' * 55} ")
		DEVICE_ACCESS.send(b'term length 0\n')
		DEVICE_ACCESS.send(b'show spanning-tree\n')
		
		time.sleep(1)
		output = (DEVICE_ACCESS.recv(65000).decode('ascii'))
		stree_vlan_match = stree_vlan_pattern.findall(output)
		
		command_pattern = re.compile(r'(.+#show.*)')
		command_match = command_pattern.search(output)
		print(command_match.group(0))


		for x in stree_vlan_match:

			print ('Spanning Tree Configuration for ' + x)

			#! Get Bridge priority for all vlans
			stree_pri_pattern = re.compile(r'%s.*(?:\n[\t ]+.*)+\r\n\r\n(.*)priority( \d\d\d\d\d)'% x)
			stree_pri_match =stree_pri_pattern.search(output)
			print('Spanning Tree Priorty'.ljust(18)+': '+stree_pri_match.group(2))
			
			#! Get spannin tree mode for all vlans
			stree_mode_pattern = re.compile(r'%s\r\n (.* protocol(.*))'% x)
			stree_mode_match =stree_mode_pattern.search(output)
			print('Spanning Tree Mode'.ljust(18)+':'+ stree_mode_match.group(2))
		
		DEVICE_ACCESS.send(b'term length 0\n')
		DEVICE_ACCESS.send(b'show spanning-tree summary\n')
	
		time.sleep(1)
		output = (DEVICE_ACCESS.recv(6500).decode('ascii'))
		SpanTreeMode_pattern = re.compile(r'\r\n(.*)+\r\n(.*)')
		SpanTreeMode_Match = SpanTreeMode_pattern.search(output)
		command_pattern = re.compile(r'(.+#show.*)')
		command_match  = command_pattern.search(output)
		#!print('\n'+ command_match.group(0)+'\n')
		print('\n'+ SpanTreeMode_Match.group(0) + '\n')
	
		#! Appendix A2 - Port Interface Configurations #!
		print(f"\n{'#' * 55}\nAppendix A2 - Port Interface  Configuration\n{'#' * 55} ")
		DEVICE_ACCESS.send(b'term length 0\n')
		DEVICE_ACCESS.send(b'show run\n')
		time.sleep(5)
		output = (DEVICE_ACCESS.recv(65000).decode('ascii'))
		PortConf_Fa_pattern = re.compile(r'interface FastEthernet.*(?:\n[\t ]+.*)*')
		PortConf_Fa_match = PortConf_Fa_pattern.findall(output)
		command_pattern = re.compile(r'(#show.*)')
		command_match = command_pattern.search(output)
		print(command_match.group(0))
		

		for x in PortConf_Fa_match:
			
			print(x+'\n')
		

		PortConf_Gi_pattern = re.compile(r'interface GigabitEthernet.*(?:\n[\t ]+.*)*')
		PortConf_Gi_match = PortConf_Gi_pattern.findall(output)

		for x in PortConf_Gi_match:

			print(x+'\n')




		#! Appendix 3 - SSH  #!
		print(f"\n{'#' * 55}\nAppendix A3 - SSH\n{'#' * 55} ")
		DEVICE_ACCESS.send(b'term length 0\n')
		DEVICE_ACCESS.send(b'show ip ssh\n')
		time.sleep(1)
		output = (DEVICE_ACCESS.recv(65000).decode('ascii'))
		command_pattern = re.compile(r'(#show.*)')
		command_match = command_pattern.search(output)
		print(command_match.group(0))
		ssh_pattern = re.compile(r'SSH (.+)')
		ssh_match = ssh_pattern.search(output)
		print(ssh_match.group())

		   #! Appendix 4 - Firmware  #!
#!		print(f"\n{'#' * 55}\nAppendix A4 - Firmware\n{'#' * 55} ")
#!		DEVICE_ACCESS.send(b'term length 0\n')
#!		DEVICE_ACCESS.send(b'show ver\n')
#!		time.sleep(1)
#!		output = (DEVICE_ACCESS.recv(65000).decode('ascii'))
#!		command_pattern = re.compile(r'(#show.*)')
#!		command_match = command_pattern.search(output)
#!		print(command_match.group(0))
#!		print ("IOS")
#!		version_match = version_pattern.search(output)
#!		print('IOS Version'.ljust(18)+': '+version_match.group(1))		
	#!	model_match = model_pattern.search(output)
        #!       print('Model '.ljust(18)+': '+model_match.group(1))

        #!        serial_no_match = serial_no_pattern.search(output)
        #!        print('Serial Number '.ljust(18)+': '+serial_no_match.group(1))

        #!        uptime_match = uptime_pattern.search(output)
        #!        print('Host Name '.ljust(18)+': '+uptime_match.group(1))
        #!        print('Device Uptime '.ljust(18)+': '+uptime_match.group(2))



		#! Appendix 4 - VLAN  #!
		print(f"\n{'#' * 55}\nAppendix A4 - VLAN Configuration\n{'#' * 55} ")
		DEVICE_ACCESS.send(b'term length 0\n')
		DEVICE_ACCESS.send(b'show vlan\n')
		time.sleep(1)
		output = (DEVICE_ACCESS.recv(65000).decode('ascii'))
		vlan_pattern = re.compile(r'#.*(?:\n[^10]+.*)*')
		vlan_match = vlan_pattern.search(output)
		print(vlan_match.group(0))

		
		 #! Appendix 5 - IGMP  #!
		print(f"\n{'#' * 55}\nAppendix A5 - IGMP Configuration\n{'#' * 55} ")
		DEVICE_ACCESS.send(b'term length 0\n')
		DEVICE_ACCESS.send(b'show ip igmp snooping\n')
		time.sleep(1)
		output = (DEVICE_ACCESS.recv(65000).decode('ascii'))
		command_pattern = re.compile(r'(#show.*)')
		command_match = command_pattern.search(output)
		print(command_match.group(0))
		igmp_sno_vlan_pattern  = re.compile(r'Vlan \w+')
		igmp_sno_vlan_match = igmp_sno_vlan_pattern.findall(output)
		igmp_sno_glo_pattern = re.compile(r'Global.*?:.*\n.*\n.*')
		igmp_sno_glo_match = igmp_sno_glo_pattern.search(output)
		print(igmp_sno_glo_match.group())
		
		
		for x in igmp_sno_vlan_match:

			igmp_sno_pattern =  re.compile(r'%s.*?:.*\r\n.*\r\n.*'% x)
			igmp_sno_match = igmp_sno_pattern.search(output)
			print(igmp_sno_match.group()+'\n')

		DEVICE_ACCESS.send(b'term length 0\n')
		DEVICE_ACCESS.send(b'show ip igmp snooping querier\n')
		time.sleep(1)
		output = (DEVICE_ACCESS.recv(65000).decode('ascii'))
		command_pattern = re.compile(r'(#show.*)')
		command_match = command_pattern.search(output)
		print(command_match.group(0))
		igmp_que_pattern = re.compile('Vlan .*(?:[\n]+.*)*')
		igmp_que_match = igmp_que_pattern.search(output)
		print('IGMP Snooping Querier'+'\n'+igmp_que_match.group())

		#! Appendix 6 - Management
		print(f"\n{'#' * 55}\nAppendix A6 - Management\n{'#' * 55} ")
		DEVICE_ACCESS.send(b'term length 0\n')
		DEVICE_ACCESS.send(b'show interface vlan 70 \n')
		time.sleep(1)
		output = (DEVICE_ACCESS.recv(65000).decode('ascii'))
		command_pattern = re.compile(r'(#show.*)')
		command_match = command_pattern.search(output)
		print(command_match.group(0))
		mgmt_vlan_pattern  = re.compile(r'(.+)Internet address is (.*)')
		mgmt_vlan_match = mgmt_vlan_pattern.search(output)
		print(mgmt_vlan_match.group())


		 #! Appendix 7 - Host name  #!
		print(f"\n{'#' * 55}\nAppendix A7 - Host NAme\n{'#' * 55} ")
		DEVICE_ACCESS.send(b'term length 0\n')
		DEVICE_ACCESS.send(b'show ver\n')
		time.sleep(1)
		output = (DEVICE_ACCESS.recv(65000).decode('ascii'))
		command_pattern = re.compile(r'(#show.*)')
		command_match = command_pattern.search(output)
		print(command_match.group(0))
		uptime_match = uptime_pattern.search(output)
		print('Host Name '.ljust(18)+': '+uptime_match.group(1))

	
		 #! Appendix 8 - Etherchannel  #!
		print(f"\n{'#' * 55}\nAppendix A8 - EtherChannel\n{'#' * 55} ")
		DEVICE_ACCESS.send(b'term length 0\n')
		DEVICE_ACCESS.send(b'show etherchannel summary\n')
		time.sleep(1)
		output = (DEVICE_ACCESS.recv(65000).decode('ascii'))
		command_pattern = re.compile(r'(#show.*)')
		command_match = command_pattern.search(output)
		print(command_match.group(0))
		echan_pattern = re.compile('Group .*(?:[\n]+.*)*')
		echan_match = echan_pattern.search(output)
		print (echan_match.group())

	



		print(f"\n{'#' * 55}\nFinished Executing Script\n{'#' * 55} ")
		SESSION.close()
	except paramiko.ssh_exception.AuthenticationException:
		print("Authentication Failed")
	except AttributeError:
		print("Parsing Error, Please check the command")
#	except:
#		print("Can not connect to Device")
		
cisco_parse_version(**lab_csr)

