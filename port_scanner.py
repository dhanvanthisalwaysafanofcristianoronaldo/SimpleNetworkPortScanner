import socket

def scan_ports(host, start_port, end_port, timeout=0.5):
    open_ports = []
    for port in range(start_port, end_port + 1):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)  # Set timeout to avoid long delays
        try:
            result = s.connect_ex((host, port))
            if result == 0:
                try:
                    service = socket.getservbyport(port, 'tcp')
                except:
                    service = "Unknown service"
                print(f"Port {port} is OPEN ({service})")
                open_ports.append((port, service))
        except Exception as e:
            pass  # Ignore errors (closed ports will time out)
        finally:
            s.close()
    if not open_ports:
        print("No open ports found in the specified range.")
    return open_ports

def main():
    print("=== Simple Network Port Scanner ===")
    print("!! IMPORTANT: Only scan networks and devices you are AUTHORIZED to test. Unauthorized scanning is illegal and unethical. !!")
    target = input("Enter the target IP address or hostname: ")
    start_port = int(input("Enter the start port (e.g., 1): "))
    end_port = int(input("Enter the end port (e.g., 1024): "))

    print(f"\nScanning {target} from port {start_port} to {end_port}...\n")
    scan_ports(target, start_port, end_port)

if __name__ == "__main__":
    main()
