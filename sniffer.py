from scapy.all import sniff, Raw
from scapy.layers.inet import IP, TCP, UDP, ICMP
from scapy.layers.inet6 import IPv6

packet_count = 0

def process_packet(packet):
    global packet_count
    packet_count += 1

    print("\n" + "=" * 70)
    print(f"Packet Number      : {packet_count}")
    print(f"Packet Summary     : {packet.summary()}")

    # -------------------- IPv4 --------------------
    if IP in packet:
        print("IP Version         : IPv4")
        print(f"Source IP          : {packet[IP].src}")
        print(f"Destination IP     : {packet[IP].dst}")

    # -------------------- IPv6 --------------------
    elif IPv6 in packet:
        print("IP Version         : IPv6")
        print(f"Source IP          : {packet[IPv6].src}")
        print(f"Destination IP     : {packet[IPv6].dst}")

    else:
        print("No IP Layer Found")
        return

    # -------------------- Protocol --------------------
    if TCP in packet:
        print("Protocol           : TCP")
        print(f"Source Port        : {packet[TCP].sport}")
        print(f"Destination Port   : {packet[TCP].dport}")

    elif UDP in packet:
        print("Protocol           : UDP")
        print(f"Source Port        : {packet[UDP].sport}")
        print(f"Destination Port   : {packet[UDP].dport}")

    elif ICMP in packet:
        print("Protocol           : ICMP")

    else:
        print("Protocol           : Other")

    # -------------------- Payload --------------------
    if Raw in packet:
        try:
            payload = packet[Raw].load.decode(errors="ignore")
            print(f"Payload            : {payload[:100]}")
        except:
            print("Payload            : Binary Data")
    else:
        print("Payload            : No Payload")


print("=" * 70)
print("         CODEALPHA BASIC NETWORK SNIFFER")
print("=" * 70)
print("Capturing 10 packets...\n")

sniff(
    prn=process_packet,
    store=False,
    count=10
)







# from scapy.all import sniff
# from scapy.layers.inet import IP, TCP, UDP, ICMP

# packet_count = 0

# def process_packet(packet):
#     global packet_count
#     packet_count += 1

#     print("\n" + "=" * 60)
#     print(f"Packet Number : {packet_count}")

#     if packet.haslayer(IP):

#         print(f"Source IP      : {packet[IP].src}")
#         print(f"Destination IP : {packet[IP].dst}")

#         if packet.haslayer(TCP):
#             print("Protocol       : TCP")
#             print(f"Source Port    : {packet[TCP].sport}")
#             print(f"Destination Port : {packet[TCP].dport}")

#         elif packet.haslayer(UDP):
#             print("Protocol       : UDP")
#             print(f"Source Port    : {packet[UDP].sport}")
#             print(f"Destination Port : {packet[UDP].dport}")

#         elif packet.haslayer(ICMP):
#             print("Protocol       : ICMP")

# print("=" * 60)
# print("      CODEALPHA BASIC NETWORK SNIFFER")
# print("=" * 60)
# print("Press CTRL + C to stop...\n")

# sniff(prn=process_packet, store=False, count=10)