import socket
import os
import time	
import sys

def port_scan():
	
	device_ip = input("Enter device ip: ").strip()
	port = 0
	ports_closed = 0
	
	try:
		while True:
			start_port = int(input("Start Port (1-65,536): "))
			end_port = int(input("End Port (1-65,536): "))
		
			if start_port > end_port :
				os.system("clear")
				print("Start port must be less than or equal to end port. try again")
				time.sleep(2)
				os.system("clear")
			else :
				break
		
		os.system("clear")
	
		for port in range(start_port, end_port +1):
			s = socket.socket(socket.AF_INET , socket.SOCK_STREAM)
			s.settimeout(1)
			result_port = s.connect_ex((device_ip, port))
			s.close()

			if result_port == 0 :
				try:
					service = socket.getservbyport(port,"tcp")
				except OSError:
					service = "unknown"
				print(f"Port {port} is OPEN! ({service})")
			
			else:
				ports_closed +=1
			
		print(f"\nClosed ports: {ports_closed}")
	
	except ValueError:
		print("Please enter valid numbers for ports.")
	
	while True:	
		enter_port = str(input("\nEnter exit or return: "))
	
		if enter_port == "exit":
			os.system("clear")
			print("EXIT")
			sys.exit()
		elif enter_port == "return":
			os.system("clear")
			break
		else:
			print("\nwrong writing")
			time.sleep(1.5)
			os.system("clear")
			pass
			

def network_scan():
	wifi_ip = input("Enter wifi ip (e.g. 192.168.1.1): ").strip()
	subnet = wifi_ip.rsplit(".", 1)[0] + "."
	
	if wifi_ip.endswith("."):
		wifi_ip += "."
	os.system("clear")
	
	try:
		start_host = int(input("Start HOST (e.g. 1): "))
		end_host = int(input("End HOST (e.g. 30): "))
		os.system("clear")
	except ValueError:
		print("Please enter valid numbers for hosts.")
		time.sleep(2)
		return
	
	devices = 0
	probe_port = 443
	
	print(f"Scaning: {wifi_ip} | Start HOST: {start_host} , End HOST: {end_host} | Port Scaning: {probe_port} ")
	
	for host in range(start_host, end_host + 1):
		ip =f"{wifi_ip}{host}"
		s = socket.socket(socket.AF_INET , socket.SOCK_STREAM)
		s.settimeout(0.2)
		result_host = s.connect_ex((ip, probe_port))
		s.close()
		
		if result_host == 0:
			print(f"[+] Active host found: {ip}")
			devices += 1
	print(f"\nDevices found: {devices}")
	
	while True:
		enter_host = str(input("\nEnter exit or return: "))
	
		if enter_host == "exit":
			os.system("clear")
			print("EXIT")
			sys.exit()
		elif enter_host == "return":
			break
		else:
			print("\nwrong writing")
			time.sleep(1.5)
			os.system("clear")
			pass
			
	

	

def question_one():
	while True:
		question = str(input("Do you want to scan the network or the ports? (network,port): ")).strip().lower()
		os.system("clear")
		
		if question == "network":
			network_scan()
		elif question == "port":
			port_scan()
		else :
			break
			
			
	
	
	


question_one()
