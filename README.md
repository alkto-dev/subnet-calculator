# subnet-calculator
A very simple and small command line tool written in Python that takes a network in CIDR notation and prints the details. It is my first Python project related to my networking studies. 

[WHAT IT DOES]

When prompted, enter a network like 192.168.23.4/17 and it will show:

-Network address
-Subnet mask
-Broadcast address
-Total addresses
-Usable host count

It will keep asking for networks until you type 'q', and it handles invalid input without crashing. 

[REQUIREMENTS]

-Python 3.6 or newer
-No external packages (uses the built in *ipaddress* module).

[HOW TO RUN]

python subnetcalc.py

[EXAMPLE]

Subnet Calculator (type 'q' to quit)
Enter a network (e.g. 192.168.10.0/24): 156.23.145.2/28
Network Address:  156.23.145.0
Subnet Mask:  255.255.255.240
Broadcast address:  156.23.145.15
Total addresses:  16
Usable hosts:  14

Enter a network (e.g. 192.168.10.0/24): hello
That doesn't look like a valid network. Try again.
Enter a network (e.g. 192.168.10.0/24):

Enter a network (e.g. 192.168.10.0/24): q

