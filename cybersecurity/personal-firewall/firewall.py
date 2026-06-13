#!/usr/bin/env python3
"""
Personal Firewall using Python
Cyber Security Internship Project

INTRODUCTION:
A lightweight personal firewall that monitors incoming and outgoing network traffic,
filters packets based on configurable rules, and logs suspicious activity.
Built for educational purposes to understand network security fundamentals.

ABSTRACT:
This firewall uses scapy for packet capture and filtering, providing rule-based
traffic control at the application level. It supports IP/port/protocol filtering,
real-time logging, and a CLI interface for rule management.

TOOLS USED:
- Python 3.13
- scapy - packet sniffing and manipulation
- argparse - CLI interface
- json - rule storage
- datetime - timestamp logging

STEPS INVOLVED:
1. Capture packets using scapy sniffer
2. Apply rule-based filtering (block/allow)
3. Log all filtered and suspicious packets
4. Provide CLI for rule management (add/remove/list)
5. Generate traffic statistics

CONCLUSION:
This project demonstrates fundamental firewall concepts and packet-level
network security. It serves as a learning tool for understanding how
enterprise firewalls operate at the packet level.
"""

import os
import sys
import json
import time
import signal
import logging
import argparse
from datetime import datetime
from dataclasses import dataclass, field, asdict
from typing import List, Optional
from enum import Enum

# Scapy imports with error handling
try:
    from scapy.all import (
        sniff, IP, TCP, UDP, ICMP, ARP,
        conf, get_if_list, wrpcap, rdpcap
    )
    SCAPY_AVAILABLE = True
except ImportError:
    SCAPY_AVAILABLE = False
    print("[!] scapy not installed. Run: pip install scapy")

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)

RULES_FILE = "firewall_rules.json"
LOG_FILE = "firewall.log"
PCAP_LOG = "captured_packets.pcap"


class Action(Enum):
    ALLOW = "ALLOW"
    BLOCK = "BLOCK"
    LOG = "LOG"


class Protocol(Enum):
    TCP = "TCP"
    UDP = "UDP"
    ICMP = "ICMP"
    ALL = "ALL"


@dataclass
class FirewallRule:
    """Represents a single firewall rule."""
    rule_id: int
    action: Action
    protocol: Protocol
    source_ip: str = "any"
    dest_ip: str = "any"
    source_port: Optional[int] = None
    dest_port: Optional[int] = None
    description: str = ""
    enabled: bool = True
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

    def matches(self, packet) -> bool:
        """Check if a packet matches this rule."""
        if not SCAPY_AVAILABLE or not packet.haslayer(IP):
            return False

        ip_layer = packet[IP]

        # Check protocol
        if self.protocol != Protocol.ALL:
            if self.protocol == Protocol.TCP and not packet.haslayer(TCP):
                return False
            if self.protocol == Protocol.UDP and not packet.haslayer(UDP):
                return False
            if self.protocol == Protocol.ICMP and not packet.haslayer(ICMP):
                return False

        # Check source IP
        if self.source_ip != "any" and ip_layer.src != self.source_ip:
            return False

        # Check dest IP
        if self.dest_ip != "any" and ip_layer.dst != self.dest_ip:
            return False

        # Check ports
        if self.dest_port is not None:
            if packet.haslayer(TCP) and packet[TCP].dport != self.dest_port:
                return False
            if packet.haslayer(UDP) and packet[UDP].dport != self.dest_port:
                return False

        if self.source_port is not None:
            if packet.haslayer(TCP) and packet[TCP].sport != self.source_port:
                return False
            if packet.haslayer(UDP) and packet[UDP].sport != self.source_port:
                return False

        return True


class PersonalFirewall:
    """Main firewall class."""

    def __init__(self, rules_file=RULES_FILE):
        self.rules: List[FirewallRule] = []
        self.rules_file = rules_file
        self.packet_count = 0
        self.blocked_count = 0
        self.allowed_count = 0
        self.running = False
        self.captured_packets = []

        # Setup file logging
        file_handler = logging.FileHandler(LOG_FILE)
        file_handler.setFormatter(logging.Formatter(
            '%(asctime)s [%(levelname)s] %(message)s'
        ))
        logger.addHandler(file_handler)

        self.load_rules()
        self._setup_default_rules()

    def _setup_default_rules(self):
        """Add default rules if no rules exist."""
        if not self.rules:
            default_rules = [
                FirewallRule(1, Action.BLOCK, Protocol.ALL, source_ip="10.0.0.99",
                          description="Block known malicious IP"),
                FirewallRule(2, Action.BLOCK, Protocol.TCP, dest_port=23,
                          description="Block Telnet (insecure)"),
                FirewallRule(3, Action.BLOCK, Protocol.TCP, dest_port=3389,
                          description="Block RDP from external"),
                FirewallRule(4, Action.ALLOW, Protocol.TCP, dest_port=80,
                          description="Allow HTTP"),
                FirewallRule(5, Action.ALLOW, Protocol.TCP, dest_port=443,
                          description="Allow HTTPS"),
                FirewallRule(6, Action.ALLOW, Protocol.TCP, dest_port=22,
                          description="Allow SSH"),
                FirewallRule(7, Action.ALLOW, Protocol.ICMP,
                          description="Allow ICMP (ping)"),
                FirewallRule(8, Action.LOG, Protocol.ALL,
                          description="Log all unmatched traffic"),
            ]
            self.rules = default_rules
            self.save_rules()
            logger.info("Default rules loaded")

    def load_rules(self):
        """Load rules from JSON file."""
        if os.path.exists(self.rules_file):
            try:
                with open(self.rules_file, 'r') as f:
                    data = json.load(f)
                    self.rules = []
                    for r in data:
                        self.rules.append(FirewallRule(
                            rule_id=r['rule_id'],
                            action=Action(r['action']),
                            protocol=Protocol(r['protocol']),
                            source_ip=r.get('source_ip', 'any'),
                            dest_ip=r.get('dest_ip', 'any'),
                            source_port=r.get('source_port'),
                            dest_port=r.get('dest_port'),
                            description=r.get('description', ''),
                            enabled=r.get('enabled', True),
                            created_at=r.get('created_at', datetime.now().isoformat()),
                        ))
                logger.info(f"Loaded {len(self.rules)} rules")
            except (json.JSONDecodeError, KeyError) as e:
                logger.error(f"Error loading rules: {e}")

    def save_rules(self):
        """Save rules to JSON file."""
        data = []
        for rule in self.rules:
            d = asdict(rule)
            d['action'] = rule.action.value
            d['protocol'] = rule.protocol.value
            data.append(d)
        with open(self.rules_file, 'w') as f:
            json.dump(data, f, indent=2)

    def add_rule(self, action: Action, protocol: Protocol, **kwargs) -> FirewallRule:
        """Add a new rule."""
        rule_id = max([r.rule_id for r in self.rules], default=0) + 1
        rule = FirewallRule(rule_id=rule_id, action=action, protocol=protocol, **kwargs)
        self.rules.append(rule)
        self.save_rules()
        logger.info(f"Rule #{rule_id} added: {action.value} {protocol.value}")
        return rule

    def remove_rule(self, rule_id: int) -> bool:
        """Remove a rule by ID."""
        for i, rule in enumerate(self.rules):
            if rule.rule_id == rule_id:
                del self.rules[i]
                self.save_rules()
                logger.info(f"Rule #{rule_id} removed")
                return True
        logger.warning(f"Rule #{rule_id} not found")
        return False

    def list_rules(self):
        """Display all rules."""
        print(f"\n{'=' * 85}")
        print(f"{'ID':<4} {'Action':<7} {'Proto':<6} {'Source IP':<16} {'Dest IP':<16} {'D-Port':<7} {'Status':<8} Description")
        print(f"{'-' * 85}")
        for rule in self.rules:
            status = "ENABLED" if rule.enabled else "DISABLED"
            port = str(rule.dest_port) if rule.dest_port else "any"
            print(f"{rule.rule_id:<4} {rule.action.value:<7} {rule.protocol.value:<6} "
                  f"{rule.source_ip:<16} {rule.dest_ip:<16} {port:<7} {status:<8} {rule.description}")
        print(f"{'=' * 85}")
        print(f"Total: {len(self.rules)} rules")

    def process_packet(self, packet):
        """Process a captured packet against firewall rules."""
        self.packet_count += 1

        if not packet.haslayer(IP):
            return

        ip_layer = packet[IP]
        src = ip_layer.src
        dst = ip_layer.dst
        proto = "TCP" if packet.haslayer(TCP) else "UDP" if packet.haslayer(UDP) else "ICMP" if packet.haslayer(ICMP) else "OTHER"
        sport = packet[TCP].sport if packet.haslayer(TCP) else packet[UDP].sport if packet.haslayer(UDP) else "-"
        dport = packet[TCP].dport if packet.haslayer(TCP) else packet[UDP].dport if packet.haslayer(UDP) else "-"

        # Check each rule
        action_taken = None
        matched_rule = None

        for rule in self.rules:
            if not rule.enabled:
                continue
            if rule.matches(packet):
                action_taken = rule.action
                matched_rule = rule
                break

        if action_taken is None:
            action_taken = Action.ALLOW  # Default policy: allow

        # Take action
        if action_taken == Action.BLOCK:
            self.blocked_count += 1
            log_msg = f"BLOCKED [{proto}] {src}:{sport} -> {dst}:{dport} | Rule: #{matched_rule.rule_id if matched_rule else 'default'}"
            logger.warning(log_msg)
        elif action_taken == Action.ALLOW:
            self.allowed_count += 1
            if self.packet_count % 100 == 0:  # Log every 100th allowed packet
                logger.info(f"ALLOWED [{proto}] {src}:{sport} -> {dst}:{dport}")
        elif action_taken == Action.LOG:
            logger.info(f"LOGGED [{proto}] {src}:{sport} -> {dst}:{dport}")

        # Store packet
        self.captured_packets.append(packet)

        # Save PCAP periodically
        if len(self.captured_packets) >= 1000:
            self._save_pcap()

    def _save_pcap(self):
        """Save captured packets to PCAP file."""
        if self.captured_packets and SCAPY_AVAILABLE:
            wrpcap(PCAP_LOG, self.captured_packets, append=True)
            self.captured_packets = []

    def start(self, interface=None, packet_count=0):
        """Start the firewall (packet sniffing)."""
        if not SCAPY_AVAILABLE:
            logger.error("scapy is required for packet sniffing")
            return

        self.running = True
        logger.info(f"Firewall started on interface: {interface or 'default'}")
        logger.info(f"Active rules: {sum(1 for r in self.rules if r.enabled)}")
        print(f"\n[+] Firewall ACTIVE - Monitoring traffic... (Ctrl+C to stop)\n")

        # Handle Ctrl+C
        def signal_handler(sig, frame):
            self.stop()
            sys.exit(0)

        signal.signal(signal.SIGINT, signal_handler)

        try:
            sniff(
                iface=interface,
                prn=self.process_packet,
                count=packet_count if packet_count > 0 else 0,
                store=False,
                stop_filter=lambda _: not self.running,
            )
        except PermissionError:
            logger.error("Permission denied. Run with sudo/administrator privileges.")
        except Exception as e:
            logger.error(f"Sniffing error: {e}")

    def stop(self):
        """Stop the firewall."""
        self.running = False
        self._save_pcap()
        logger.info("Firewall stopped")
        self.print_stats()

    def print_stats(self):
        """Print firewall statistics."""
        print(f"\n{'=' * 50}")
        print(f"FIREWALL STATISTICS")
        print(f"{'=' * 50}")
        print(f"Total packets processed: {self.packet_count}")
        print(f"Packets allowed: {self.allowed_count}")
        print(f"Packets blocked: {self.blocked_count}")
        if self.packet_count > 0:
            block_rate = (self.blocked_count / self.packet_count) * 100
            print(f"Block rate: {block_rate:.1f}%")
        print(f"{'=' * 50}")


def interactive_cli():
    """Interactive CLI for the firewall."""
    fw = PersonalFirewall()

    parser = argparse.ArgumentParser(description="Personal Firewall")
    subparsers = parser.add_subparsers(dest="command", help="Commands")

    # Start command
    start_parser = subparsers.add_parser("start", help="Start the firewall")
    start_parser.add_argument("--interface", "-i", help="Network interface")
    start_parser.add_argument("--count", "-c", type=int, default=0, help="Packet count limit")

    # Rule management
    add_parser = subparsers.add_parser("add", help="Add a rule")
    add_parser.add_argument("action", choices=["ALLOW", "BLOCK", "LOG"])
    add_parser.add_argument("protocol", choices=["TCP", "UDP", "ICMP", "ALL"])
    add_parser.add_argument("--source-ip", default="any")
    add_parser.add_argument("--dest-ip", default="any")
    add_parser.add_argument("--dest-port", type=int)
    add_parser.add_argument("--source-port", type=int)
    add_parser.add_argument("--description", default="")

    rm_parser = subparsers.add_parser("remove", help="Remove a rule")
    rm_parser.add_argument("rule_id", type=int)

    subparsers.add_parser("list", help="List all rules")
    subparsers.add_parser("stats", help="Show statistics")

    # Parse known args (for interactive mode)
    args, remaining = parser.parse_known_args()

    if args.command == "start":
        fw.start(interface=args.interface, packet_count=args.count)
    elif args.command == "add":
        fw.add_rule(
            Action(args.action),
            Protocol(args.protocol),
            source_ip=args.source_ip,
            dest_ip=args.dest_ip,
            dest_port=args.dest_port,
            source_port=args.source_port,
            description=args.description,
        )
        print(f"Rule added successfully")
    elif args.command == "remove":
        if fw.remove_rule(args.rule_id):
            print(f"Rule #{args.rule_id} removed")
        else:
            print(f"Rule #{args.rule_id} not found")
    elif args.command == "list":
        fw.list_rules()
    elif args.command == "stats":
        fw.print_stats()
    else:
        parser.print_help()


if __name__ == "__main__":
    interactive_cli()
