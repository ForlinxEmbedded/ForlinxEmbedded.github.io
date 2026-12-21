# OK3576 6.1.84 Buildroot Bluetooth Driver Error After Installing the Real-Time Patch

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 23/12/2025 | V1.0 | Initial release |

## Overview
After applying the real-time patch to the OK3576 6.1.84 source code, building and flashing only the kernel repeatedly produces the error `Bluetooth: hci0: Frame reassembly failed (-84)`. A full build and flash resolves this issue.

## Symptoms
After applying the real-time patch, building and flashing only the kernel repeatedly produces the error `Bluetooth: hci0: Frame reassembly failed (-84)`, and the Bluetooth test tool reports that no device is found.

![Bluetooth error](https://cdn.nlark.com/yuque/0/2025/png/27963280/1764830594424-bb832a5c-8346-4a69-9a1d-52aac845c2d9.png)

![No device found](https://cdn.nlark.com/yuque/0/2025/png/27963280/1764810094988-11608b53-dada-4244-8b26-601a1c4892a6.png?x-oss-process=image%2Fformat%2Cwebp)

## Diagnosis
Checking the Wi-Fi/Bluetooth driver messages based on the error shows that the error is caused by a kernel version mismatch. The modules currently loaded on the development board support only the "standard" kernel, while the current kernel is the "real-time" version, so the error persists.

![Kernel version mismatch](https://cdn.nlark.com/yuque/0/2025/png/27963280/1764810039462-9d6aff64-b4ef-4ee0-8fdb-037bc0691682.png)

Solution: perform a full build after applying the real-time patch. The full-build script runs a copy command that places the Wi-Fi/Bluetooth drivers for the real-time kernel into the image.

![Full build copying drivers](https://cdn.nlark.com/yuque/0/2025/png/27963280/1764811361171-80132e5b-c33b-4298-8560-4404ad7e3d3b.png?x-oss-process=image%2Fformat%2Cwebp)

![Build result](https://cdn.nlark.com/yuque/0/2025/png/27963280/1766469865918-52d72d4c-ce51-41a2-9b51-28110b1bcaeb.png)

## Correct Output
![Correct Bluetooth output](https://cdn.nlark.com/yuque/0/2025/png/27963280/1766472517690-91740b91-01e7-4757-a4a4-d2255ba8aa20.png)

![Correct Bluetooth output 2](https://cdn.nlark.com/yuque/0/2025/png/27963280/1766471781100-77b2c337-ebea-4a19-aead-b9aefadef94a.png)
