import socket 

try:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(3)
        s.connect(("localhost", 8000))
        print("Port 8000 is open")
except ConnectionRefusedError:
    print("Port 8000 is closed")
except TimeoutError:
    # in case the server blocks quietly or doesn't respond
    print("Port 8000 did not respond")