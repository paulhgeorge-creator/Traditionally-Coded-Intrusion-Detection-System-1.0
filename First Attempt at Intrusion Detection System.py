# -*- coding: utf-8 -*-
"""
Created on Mon Jun  8 20:49:14 2026

@author: paulh
"""

import socket
import struct

sus_patterns = ['danger.com', 'unauthroized_access']

def sniff_packet():
    sock = socket.socket(socket.AF_PACKET, socket.SOCK_RAW, socket.ntohs(0x0003))

    while True:
        raw_data, addr = sock.recvfrom(65535)
        eth_header = raw_data[:14]
        dest_mac, src_mac, eth_proto = struct.unpack('!6s6sH', eth_header)

        payload = raw_data[14:]

        for pattern in sus_patterns:
            if pattern.encode() in payload:
                print(f'Suspicious Activity Detected: {pattern} from {addr}')

if __name__ == '__main__':
    print('Starting packet sniffer, intrusion detection')
    sniff_packet()