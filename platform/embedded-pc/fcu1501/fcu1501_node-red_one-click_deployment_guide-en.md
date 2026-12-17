

# Node-RED One-Click Deployment

Document classification: □ Top secret □ Secret □ Internal information ■ Open                                                                                                              

## Copyright 

The copyright of this manual belongs to Baoding Forlinx Embedded Technology Co., Ltd. Without the written permission of our company, no organizations or individuals have the right to copy, distribute, or reproduce any part of this manual in any form, and violators will be held legally responsible.   
Forlinx adheres to copyrights of all graphics and texts used in all publications in original or license-free forms. 

The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives.

## Node-RED Overview

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_node-red_one-click_deployment_guide-en/1787716477632_87b8fb3b_f76f_4192_a31a_556198d6964c.png)

Node-RED is an open-source, browser-based flow programming tool built on Node.js. It allows users to create applications by dragging nodes and connecting them in a visual editor. Data is passed between nodes in `msg` objects. Node-RED is widely used for IoT data acquisition, protocol integration, and automation and combines low-code development with JavaScript extensibility.

Official website: <https://nodered.org/>

Forlinx provides an offline, one-click deployment package to meet customer Node-RED requirements.

## 1. Copy the Deployment Package

Copy the package for the FCU1501 system to `/userdata` and reserve at least 500 MB of free space.

| System | Package |
|---|---|
| Buildroot Linux 6.1 | `node_red_buildroot.tar.gz` |
| Forlinx Base 22.04 | `node_red_forlinxbase.tar.gz` |

The packages are provided as attachments.

## 2. Deploy Node-RED

The following example uses Forlinx Base 22.04. Log in as `root`, then run:

```bash
tar vxf node_red_forlinxbase.tar.gz
cd /userdata/nodered_offline_pkg
chmod +x install.sh uninstall.sh
./install.sh
```

Use the package name corresponding to the installed system.

## 3. Verify Deployment

After a successful deployment, the debug console displays a confirmation message:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_node-red_one-click_deployment_guide-en/1787716477706_a6f199fe_7038_4f75_a9fc_1c626f8ee4af.png)

Deployment takes approximately one minute. The Node-RED service is also added to startup.

## 4. Access Node-RED

Connect the computer to the FCU1501 Ethernet interface. Ensure that the computer and board are on the same subnet.

Open the following URL in a browser on the computer:

```text
http://<FCU1501_IP_Address>:1880
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_node-red_one-click_deployment_guide-en/1787716477779_0863101f_8204_420a_812b_048f6d43bd88.png)

## Attachments

- [node_red_buildroot.tar.gz](https://forlinx-book.yuque.com/attachments/yuque/0/2026/gz/45205328/1788317625108-4fa4f234-1e5c-48a2-b137-49cf3e3177bd.gz)
- [node_red_forlinxbase.tar.gz](https://forlinx-book.yuque.com/attachments/yuque/0/2026/gz/45205328/1788317624049-f6e18921-5016-4d85-aad3-0bf45d295a0e.gz)
