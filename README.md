# CodeAlpha - Basic Network Sniffer

## 📌 Project Description

This project is developed as part of the CodeAlpha Cyber Security Internship.

The Basic Network Sniffer captures live network packets using Python and the Scapy library. It displays useful packet information such as source IP address, destination IP address, protocol, port numbers, and payload.

---

## 🚀 Features

- Capture live network packets
- IPv4 and IPv6 Support
- Detect TCP, UDP and ICMP Protocols
- Display Source IP Address
- Display Destination IP Address
- Display Source Port
- Display Destination Port
- Display Payload (if available)
- Display Packet Summary
- Capture first 10 packets

---

## 🛠 Technologies Used

- Python 3
- Scapy
- Npcap
- Visual Studio Code

---

## 📂 Project Structure

```
CodeAlpha_BasicNetworkSniffer
│
├── sniffer.py
├── requirements.txt
├── README.md
├── screenshots
└── output
```

---

## ▶️ Installation

Install Scapy

```bash
pip install scapy
```

Install Npcap

https://npcap.com/

---

## ▶️ Run Project

```bash
python sniffer.py
```

---

## 📷 Sample Output

```
Packet Number : 1

Source IP : 192.168.x.x

Destination IP : 142.250.x.x

Protocol : TCP

Source Port : 54321

Destination Port : 443
```

---

## 👨‍💻 Author

Prem Sathvara

CodeAlpha Cyber Security Intern