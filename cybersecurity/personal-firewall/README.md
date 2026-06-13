# Personal Firewall using Python

## Introduction
A lightweight personal firewall that monitors network traffic, filters packets based on configurable rules, and logs suspicious activity. Built for educational purposes to understand network security and firewall fundamentals.

## Abstract
This firewall uses scapy for packet capture and analysis. It supports rule-based filtering by IP address, port, and protocol. Default rules block known insecure services (Telnet, RDP) while allowing common services (HTTP, HTTPS, SSH). All traffic is logged for audit purposes.

## Tools Used
- Python 3.13
- scapy - Packet sniffing and manipulation
- argparse - CLI interface
- JSON - Rule persistence

## Steps Involved in Building
1. Built packet capture engine using scapy
2. Designed rule system (IP, port, protocol filtering)
3. Implemented default security rules
4. Created CLI for rule management (add/remove/list)
5. Added PCAP logging for captured packets
6. Implemented traffic statistics and reporting
7. Added real-time packet processing pipeline

## Conclusion
Demonstrates fundamental firewall concepts at the packet level. Provides hands-on understanding of how enterprise firewalls filter and monitor network traffic.

## How to Run
```bash
pip install -r requirements.txt
sudo python firewall.py list          # List rules
sudo python firewall.py add BLOCK TCP --dest-port 8080 --description "Block custom port"
sudo python firewall.py start         # Start monitoring
sudo python firewall.py stats         # View statistics
```

**Note:** Requires root/administrator privileges for packet capture.
