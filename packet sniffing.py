#!/usr/bin/env python3
from scapy.all import sniff, IP, TCP, UDP, ICMP

def show_packet(pkt):
    if IP in pkt:
        proto = ""
        if TCP in pkt:
            proto = "TCP"
        elif UDP in pkt:
            proto = "UDP"
        elif ICMP in pkt:
            proto = "ICMP"
        else:
            proto = "OTHER"

        print(f"{pkt[IP].src} -> {pkt[IP].dst}  ({proto})")

print("[i] Starting packet capture... Press Ctrl+C to stop.")
sniff(prn=show_packet, store=False)
