def crc(bits, poly=0x11021):
    val, n = int(bits, 2), len(bits) - poly.bit_length() + 1
    for i in range(n - 1, -1, -1):
        if val & (1 << (i + poly.bit_length() - 1)):
            val ^= poly << i
    return f"{val:0{poly.bit_length() - 1}b}"

ip = input("Enter the input message in binary:\n")
print("The transmitted message is:", ip + crc(ip + "0" * 16))

rx = input("\nEnter the received message in binary:\n")
print("No error in data" if int(crc(rx), 2) == 0 else "Error in data transmission has occurred")