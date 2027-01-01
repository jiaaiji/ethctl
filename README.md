# ethctl

Monitor a Linux Ethereum node running Reth and Lighthouse from a single terminal over SSH. Track sync progress, payload latency, and host resource usage, or export a snapshot as JSON.

## Quick start

Run ethctl as a regular user on Linux with Python 3.10 or later, systemd, cgroup v2, and a dedicated mount for node data. No third-party Python packages are required.

```sh
# Show one snapshot
python3 -I ./ethctl status

# Refresh every five seconds until you press Ctrl+C
python3 -I ./ethctl status -w 5

# Export one snapshot as JSON
python3 -I ./ethctl status --json
```

The first sample takes at least one second. In single-run mode, ethctl prints a warning and exits with a nonzero status if a core data source fails.

To install ethctl system-wide after testing, run:

```sh
sudo install -m 755 ./ethctl /usr/local/bin/ethctl
```

## Configuration

Set these environment variables in your shell before running ethctl. Keep machine-specific values private.

| Variable | Default | Purpose |
| --- | --- | --- |
| `ETHCTL_DATA` | `/data` | Mount point for the node data filesystem |
| `ETHCTL_UUID` | Unset | Expected filesystem UUID for an optional identity check |
| `ETHCTL_NIC` | Interface on the first IPv4 default route, falling back to `eth0` | Network interface to monitor |

ethctl always checks that the data path is a mount point. To retain the UUID check used in earlier versions, verify the intended filesystem's UUID and set `ETHCTL_UUID` to that fixed value. On hosts with multiple network interfaces, set `ETHCTL_NIC` explicitly.

### Local services

ethctl expects the systemd units `reth.service` and `lighthouse-bn.service`. It connects to the following endpoints on the loopback interface. Keep them private.

| Endpoint | Port |
| --- | ---: |
| Reth metrics | 9002 |
| Lighthouse metrics | 5054 |
| Lighthouse Beacon API | 5052 |

Clock statistics require chrony. Temperature and fan readings depend on the sensors exposed by Linux hwmon. NVMe health reporting requires smartctl and permission to run the exact SMART read command through noninteractive sudo. Without that permission, ethctl reports SMART as unavailable. No validator keys or JWT are required.

## Reading the display

- **Execution ETA** estimates when the current execution stage will finish. It excludes later sync stages. ethctl saves progress samples in `~/.cache/ethctl/execution.json`.
- **OPTIMISTIC** means Lighthouse is waiting for the execution layer to verify the chain head. This can occur during initial sync.
- **VALID latency** appears after sync once Reth reports samples. The process-wide RPC average includes replies sent during sync.
- **Swap** is shown for the host and for each monitored systemd service.
- **Read IOPS** and **r_await** show reads per second and average read latency in microseconds for the mounted block device.

Review terminal and JSON output before sharing it. Both include host and system information.

## License

[MIT](LICENSE)
