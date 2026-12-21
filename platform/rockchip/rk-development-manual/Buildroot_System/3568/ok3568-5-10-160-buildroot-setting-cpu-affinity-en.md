# OK3568 5.10.160 Buildroot Setting CPU Affinity

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/01/2025 | V1.0 | Initial release |

## 1. Overview
CPU affinity means assigning a specific CPU core to execute a specific process.

## 2. Modification Method
CPU affinity is the mechanism that binds a process or thread to specific CPU cores.

Find the PID with `ps`:

![Find the PID](https://cdn.nlark.com/yuque/0/2025/png/45781369/1737166119069-eb6fec67-16e1-4672-a3f1-b591ee2f381d.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_38%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)

Check the affinity of a process:

```text
taskset -p <pid>
```

![Affinity of a process](https://cdn.nlark.com/yuque/0/2025/png/45781369/1737166146348-baee7a1e-8a9c-44c7-8947-04b9a0eba648.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_39%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)

The value `f` is a mask indicating that all four cores can execute the process.

To set the affinity, specify a mask that indicates which cores the process may use. Each binary bit represents one core; a value of `1` means that core can be used. For example, to bind a process to cores 0 and 1:

```text
taskset -c 0,1 <command>
taskset 0x3 <command>
```

![Setting CPU affinity](https://cdn.nlark.com/yuque/0/2025/png/45781369/1737166286129-b93a6684-d0dd-486c-8c1c-762972f0bc73.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_38%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)

## 3. Affinity Masks
An affinity mask is a bitmask that indicates the CPU cores that may be used:

- `0x01`: the process can run only on core 0.
- `0x03`: the process can run on cores 0 and 1.
- `0xFF`: the process can run on all cores.

Each binary bit represents one core, from right to left: core 0, core 1, core 2, and so on.
