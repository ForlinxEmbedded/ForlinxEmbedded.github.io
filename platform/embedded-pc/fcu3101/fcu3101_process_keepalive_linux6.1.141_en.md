

# Linux 6.1.141_Process Keepalive 

Document classification: □ Top secret □ Secret □ Internal information ■ Open

## Copyright

The copyright of this manual belongs to Baoding Forlinx Embedded Technology Co., Ltd. Without the written permission of our company, no organizations or individuals have the right to copy, distribute, or reproduce any part of this manual in any form, and violators will be held legally responsible.

Forlinx adheres to copyrights of all graphics and texts used in all publications in original or license-free forms. 

The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives.

## 1. Adding Process Keepalive

The FCU3101 uses systemd as its initialization and service management framework. A systemd unit with `Restart=always` keeps critical application processes alive.

As PID 1, systemd directly manages the service lifecycle. When an application exits unexpectedly, systemd detects the failure immediately and restarts the process, providing fast response, high stability, and strong reliability.

**Procedure**

For example, to keep `/userdata/forlinx-test.sh` running continuously, create a unit file:

```bash
vi /etc/systemd/system/test.service
```

Add the following content:

```ini
[Unit]
Description=Run test.sh continuously
After=network.target
[Service]
Type=simple
ExecStart=/userdata/forlinx-test.sh
Restart=always
RestartSec=5s
User=root
WorkingDirectory=/userdata/
[Install]
WantedBy=multi-user.target
```

Field descriptions:

| Field | Purpose |
| --- | --- |
| `Description` | Free-form description of the service |
| `After=network.target` | Start the script after networking is up |
| `Type=simple` | Default type; the process started by `ExecStart` is the main process |
| `ExecStart=` | Path to the script to run |
| `Restart=always` | Restart automatically after exit (similar to `respawn` in inittab) |
| `RestartSec=5s` | Wait 5 seconds before restarting |
| `User=root` | Run as the root user |
| `WorkingDirectory` | Working directory for the service |
| `WantedBy=multi-user.target` | Start by default with the multi-user target |

Starting the service and enabling it at boot:

```bash
# Reload the systemd configuration
systemctl daemon-reload

# Start the service
systemctl start test.service

# Check the service status
systemctl status test.service

# Enable the service at boot
systemctl enable test.service
```
