# Port Scanner

## What it does

A small command-line tool that scans a range of TCP ports on a host and lists the open ones. Some ports never reply, so without a timeout the scanner would get stuck waiting. I set a limit of two seconds and handle silent ports separately from closed ones.

## How to use it

You need Python 3, no extra packages.

```bash
python port_check.py <host> --start <first port> --end <last port>
```

Example: scan ports 100 to 150 on your own computer.

```bash
python port_check.py 127.0.0.1 --start 100 --end 150
```

Example output:

```text
137 - no permission
Port 135 is open
```

Each open port is printed on its own line. Ports marked "no permission" were blocked by the operating system. If nothing is open, you will see `No open port was found`.


| Option    | Meaning                | Default  |
| --------- | ---------------------- | -------- |
| `host`    | Hostname or IP address | required |
| `--start` | First port             | 1        |
| `--end`  | Last port              | 100      |

Run `python port_check.py --help` to see all options.

> **Note:** Only scan systems you own or have permission to scan.

## What I learned

- How to build a command-line tool with `argparse`.
- How to use exceptions to tell port states apart: if the connection is refused, the port is reported as "closed". If the server blocks the request or never answers, it is reported as "no reply".
- If the operating system itself blocks the attempt, it is reported as "no permission".