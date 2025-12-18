from scapy.all import sniff
from scapy.layers.inet import IP, TCP, UDP, ICMP

def packet_callback(packet):
    # We only want to analyze packets that have an IP layer
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        protocol = packet[IP].proto

        # Determine the protocol name for display
        if packet.haslayer(TCP):
            proto_name = "TCP"
        elif packet.haslayer(UDP):
            proto_name = "UDP"
        elif packet.haslayer(ICMP):
            proto_name = "ICMP"
        else:
            proto_name = "Other"

        # Print Basic Information
        print("+" + "-"*50 + "+")
        print(f"| Source IP:      {src_ip}")
        print(f"| Destination IP: {dst_ip}")
        print(f"| Protocol:       {proto_name}")

        # Extract Payload Data (if available)
        # Raw layer usually contains the data payload (e.g., HTTP data)
        if packet.haslayer('Raw'):
            try:
                payload = packet['Raw'].load
                decoded_payload = payload.decode('utf-8', 'ignore') # Try to decode to string
                print(f"| Payload (Raw):  {decoded_payload[:50]}...") # Show first 50 chars
            except:
                print(f"| Payload:        [Binary Data - Unable to decode]")
        else:
            print(f"| Payload:        None")
        
        print("+" + "-"*50 + "+\n")

def start_sniffing():
    print("Starting Packet Sniffer...")
    print("Only capturing ICMP (Ping) packets now...")
    print("Press Ctrl+C to stop.")
    
    # Added filter="icmp" so it ignores TCP/UDP web traffic
    sniff(prn=packet_callback, store=0, filter="icmp")

if __name__ == "__main__":
    start_sniffing()