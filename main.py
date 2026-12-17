import ipaddress

print("=" * 40)
print("       IP ADDRESS CALCULATOR")
print("=" * 40)

while True:
    ip = input("\nEnter IP Address: ")
    mask = input("Enter Subnet Mask: ")

    try:
        network = ipaddress.IPv4Network(
            f"{ip}/{mask}",
            strict=False
        )

        print("\n--- Network Information ---")
        print("Network Address:", network.network_address)
        print("Broadcast Address:", network.broadcast_address)
        print("Subnet Mask:", network.netmask)
        print("CIDR:", network.prefixlen)
        print("Total Addresses:", network.num_addresses)

        if network.num_addresses > 2:
            print("Usable Hosts:", network.num_addresses - 2)
            print("First Usable IP:", network.network_address + 1)
            print("Last Usable IP:", network.broadcast_address - 1)
        else:
            print("Usable Hosts:", network.num_addresses)

    except ValueError:
        print("Invalid IP or Subnet Mask!")

    again = input("\nCalculate another network? (yes/no): ")

    if again.lower() != "yes":
        print("Thank you for using IP Calculator!")
        break