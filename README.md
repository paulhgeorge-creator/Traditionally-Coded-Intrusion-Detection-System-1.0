# Intrusion Detection System

A small network intrusion detection system written from scratch in Python for cybersecurity practice. It reads raw packets and flags any whose payload contains a known suspicious pattern, so you can see how signature-based detection works without a framework.

## How it works

1. Opens a raw socket and captures every Ethernet frame.
2. Unpacks the Ethernet header (destination MAC, source MAC, protocol).
3. Searches the payload for each entry in `sus_patterns`.
4. Prints an alert with the matched pattern and the source address.

## How to run

Requires Linux (uses `AF_PACKET`) and root privileges, and only the Python standard library.

```bash
git clone https://github.com/paulhgeorge-creator/Traditionally-Coded-Intrusion-Detection-System-1.0.git
cd Traditionally-Coded-Intrusion-Detection-System-1.0
sudo python3 "First Attempt at Intrusion Detection System.py"
```

Edit `sus_patterns` at the top of the script to change what it looks for. Only run it on networks you own or are authorized to monitor.

## Limitations and next steps

- Plain string matching only; no protocol parsing beyond Ethernet
- No logging to file, and no rate limiting or alert de-duplication
- Planned: parse IP/TCP headers and add rule files
