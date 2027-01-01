# ethctl

Monitor a Linux Ethereum node running Reth and Lighthouse from one terminal.
SSHで接続した端末から、同期の進み具合とホストの負荷をまとめて確認できます。

## Quick start

Python 3.10+ on Linux with systemd, cgroup v2 and a dedicated data mount.
Uses only the Python standard library. Run as a regular user.

```sh
python3 -I ./ethctl status
python3 -I ./ethctl status -w 5
python3 -I ./ethctl status --json
```

After testing, optionally install with
`sudo install -m 755 ./ethctl /usr/local/bin/ethctl`.
Stop watch mode with Ctrl+C. One-shot sampling takes at least one second.
A failed core data source produces a warning and a nonzero one-shot exit code.

## Configuration

| Environment | Default | Meaning |
|---|---|---|
| ETHCTL_DATA | /data | Dedicated filesystem mount point |
| ETHCTL_UUID | unset | Optional expected filesystem UUID. Set for volume identity checks. |
| ETHCTL_NIC | first IPv4 default route, then eth0 | Interface to monitor |

Set these in your shell before starting ethctl. Keep machine-specific values private.
The mount check is always enabled. The public version checks UUID only when configured.

Expected local services are reth.service and lighthouse-bn.service.
Reth metrics use port 9002, Lighthouse metrics 5054 and beacon API 5052 on loopback.
Keep these endpoints private. Use chrony for clock stats. Sensor availability depends on hwmon.
NVMe health requires smartctl and permission for noninteractive sudo on its exact read command.
Missing access leaves SMART unavailable. No validator keys or JWT are needed.

## Reading the display

- Execution ETA covers the current stage only. History is stored in ~/.cache/ethctl/execution.json.
- Swap is measured per service. Read IOPS and r_await are for the mounted block device.
- VALID latency is shown after sync when samples exist. RPC averages include SYNCING replies.
- JSON and terminal output include host and system information. Review before sharing.

## 日本語の補足

専用マウントを前提としています。複数のNICがある場合は ETHCTL_NIC を指定してください。
旧版のUUID照合を維持する場合は、正しいディスクのUUIDを事前に確認し、ETHCTL_UUID に固定してください。
初期同期中の optimistic は実行層による検証待ちです。ETAには後続ステージを含みません。

## Tests

Run `python3 -I test_ethctl.py` from the repository root. Tests use synthetic metrics.
