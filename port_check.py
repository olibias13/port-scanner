import socket 
import argparse


def check_port(host, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(2)
            s.connect((host, port))
            return "found"
    except ConnectionRefusedError:
        return "closed"
    except TimeoutError:
        # in case the server blocks quietly or doesn't respond
        return "no reply"
    except PermissionError:
        # in case permission gets denied
        return "no permission"


def scan_port(host, start, end):
    found = []
    for port in range(start, end + 1):
        status = check_port(host, port)
        if status == "found":
            found.append(port)
        if status == "no permission":
            print(f"{port} - no permission")
    return found

parser = argparse.ArgumentParser(description="Scanning Host in Port Range")
parser.add_argument("host", help="Type Hostname or IP address")
parser.add_argument("--start", type=int, default=1, help="Give Start Port")
parser.add_argument("--end", type=int, default=100, help="Give Endport")
args= parser.parse_args()

open_ports = scan_port(args.host, args.start, args.end)

for ports in open_ports:
    print(f"Port {ports} is open")

if not open_ports:
    print("No open port was found")
    