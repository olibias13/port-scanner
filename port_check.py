import socket 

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


def scan_port(host, start, end):
    found = []
    for port in range(start, end + 1):
        status = check_port(host, port)
        if status == "found":
            found.append(port)
    return found

print(scan_port("localhost", 7995, 8005))
    