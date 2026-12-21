# OK3506 6.1.99 Buildroot Running Qt GUI Applications over VNC

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 04/11/2025 | V1.0 | Initial release |

⚠️ **Note:** The 20250226 release does not support Qt. To use this function, download materials released after 20250226.

## Background

During development, customers need to debug Qt applications with a GUI but may not have a screen available. Qt-VNC allows remote control and debugging from a PC.

## 1. Qt Environment Requirements

Qt 5.8 or later is required; you can download the corresponding source package. OK3506 already includes the qvnc dynamic library, so this step can be skipped.

Check that the `platforms` directory inside the `plugins` folder of the Qt installation contains the VNC dynamic library `libqvnc.so`.

![libqvnc.so in the Qt platforms plugin directory](https://cdn.nlark.com/yuque/0/2025/png/45534390/1762224973129-1de38d10-5ad2-49ef-9251-6e29097b234b.png)

## 2. Test Method

### Client

Install the VNC Viewer client on Windows. Download link: [Download VNC Viewer by RealVNC](https://www.realvnc.com/en/connect/download/viewer/?lai_vid=RXyx2bwW5T1d&lai_sr=10-14&lai_sl=l)

### Server

Two methods are available on the board:

- **Method 1:** Change the startup method through an environment variable: `export QT_QPA_PLATFORM=vnc`
- **Method 2:** Specify the startup method when launching the application: `./fltest_qt_4g -platform vnc:size=800x600,port=12345`

  Here `size` is the resolution and `port` is the service port (5900 by default if omitted).

### Verification

The default OK3506 image places several `fltest_qt_XX` Qt demos in `/usr/bin`. Run `fltest_qt_4g` from that directory with a resolution of 800x600 and port 12345:

![Running the Qt demo with the VNC platform](https://cdn.nlark.com/yuque/0/2025/png/45534390/1762227516685-a4abdb61-c206-4d3f-8f9a-3b2a6e5d1d44.png)

Run the VNC client on the PC and enter `172.20.2.159:12345` (IP:port) to connect:

![Entering the VNC address](https://cdn.nlark.com/yuque/0/2025/png/45534390/1762227564376-89a5d138-a5fb-4ab1-b659-99a2abf66235.png)

![VNC connection established](https://cdn.nlark.com/yuque/0/2025/png/45534390/1762227573619-f9a73291-c956-4c37-b70b-67a418910842.png)

Remote display is achieved:

![Remote Qt application display](https://cdn.nlark.com/yuque/0/2025/png/45534390/1762227601067-49ca5e42-1686-47b9-8c3f-f6e0050ce706.png)

## 3. Attachment

Reference: [https://www.cnblogs.com/yaronzz/p/15723128.html](https://www.cnblogs.com/yaronzz/p/15723128.html)
