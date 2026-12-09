import ipaddress

print("Subnet Calculator (type 'q' to quit)")

while True:
    user_input = input('Enter a network (e.g. 192.168.10.0/24): ')

    if user_input == 'q':
        break

    try:
        network = ipaddress.ip_network(user_input, strict=False)
    except ValueError:
        print("That doesn't look like a valid network. Try again.")
        continue

    print('Network Address: ', network.network_address)
    print('Subnet Mask: ', network.netmask)
    print('Broadcast address: ', network.broadcast_address)
    print('Total addresses: ', network.num_addresses)
    print('Usable hosts: ', network.num_addresses - 2)
    print()
