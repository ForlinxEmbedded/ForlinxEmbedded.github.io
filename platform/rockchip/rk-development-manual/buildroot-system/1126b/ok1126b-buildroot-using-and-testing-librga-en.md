# OK1126B Buildroot Using and Testing librga

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/12/2026 | V1.0 | Initial release |

## Overview

This article describes how to use librga on the OK1126B Linux Buildroot system, with example code for image scaling, rotation, and format conversion, cross-compilation instructions, and measured on-board performance data.

## 1. Version Query

Query over the board's serial console:

```plain
root@OK1126B-buildroot:~# ls /dev/rga
root@OK1126B-buildroot:~# cat /sys/kernel/debug/rkrga/driver_version
```

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-buildroot-using-and-testing-librga-en/e15_09_img018.png)

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-buildroot-using-and-testing-librga-en/e15_09_img019.png)

## 2. Cross-Compilation

The SDK already includes the required headers and libraries:

```plain
<SDK>/buildroot/output/rockchip_ok1126b-s/host/aarch64-buildroot-linux-gnu/sysroot/
├── usr/include/rga/     # im2d.h, rga.h, etc.
└── usr/lib/             # librga.so
```

Build command:

```bash
SDK=/home/forlinx/1126b/OK1126B-linux-source
OUT=$SDK/buildroot/output/rockchip_ok1126b-s/host
SYS=$OUT/aarch64-buildroot-linux-gnu/sysroot

$OUT/bin/aarch64-buildroot-linux-gnu-g++ -O2 \
    -I$SYS/usr/include/rga -I$SYS/usr/include \
    -o rga_test rga_test.cpp \
    -L$SYS/usr/lib -lrga -ldl
```

Copy the resulting binary to the board and run it directly.

## 3. Scaling, Rotation, and Format Conversion

Three core APIs:

| Function | API |
| --- | --- |
| Scaling | `imresize(src, dst)` |
| Rotation | `imrotate(src, dst, mode)` |
| Format conversion | `imcvtcolor(src, dst, sfmt, dfmt)` |

Source/destination buffers can be passed in two ways: virtual addresses or dma-heap file descriptors.

The following snippets show example usage: write your own `.cpp` file on the host VM, cross-compile it with the command in Section 2, and copy it to the board to run.

### 3.1 Using Virtual Addresses

```cpp
#include "im2d.h"
#include "rga.h"

// RGBA8888 uses 4 bytes per pixel; NV12 uses 1.5 bytes per pixel
uint8_t *src, *dst;
posix_memalign((void **)&src, 4096, 1920*1080*4);
posix_memalign((void **)&dst, 4096,  960*540*4);

// Wrap: virtual address + width + height + format
rga_buffer_t s = wrapbuffer_virtualaddr(src, 1920, 1080, RK_FORMAT_RGBA_8888);
rga_buffer_t d = wrapbuffer_virtualaddr(dst,  960,  540, RK_FORMAT_RGBA_8888);

// Scaling (synchronous mode; returns when complete)
IM_STATUS st = imresize(s, d);
if (st != IM_STATUS_SUCCESS)          // Note: success returns IM_STATUS_SUCCESS
    printf("failed: %s\n", imStrError(st));
```

For 90°/270° rotation, the destination width and height must be swapped relative to the source, otherwise the output will be stretched:

```cpp
rga_buffer_t d2 = wrapbuffer_virtualaddr(dst, 1080, 1920, RK_FORMAT_RGBA_8888);
imrotate(s, d2, IM_HAL_TRANSFORM_ROT_90);   // Clockwise; 180 degrees: IM_HAL_TRANSFORM_ROT_180
```

Format conversion (NV12 to RGB888):

```cpp
rga_buffer_t sn = wrapbuffer_virtualaddr(nv12, 1920, 1080, RK_FORMAT_YCbCr_420_SP);
rga_buffer_t dr = wrapbuffer_virtualaddr(rgb,  1920, 1080, RK_FORMAT_RGB_888);
imcvtcolor(sn, dr, RK_FORMAT_YCbCr_420_SP, RK_FORMAT_RGB_888);
```

Result of NV12 to RGB888 conversion:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-buildroot-using-and-testing-librga-en/e15_09_img020.png)

### 3.2 Using dma-heap File Descriptors

**Step 1: Allocate memory from dma-heap**

```cpp
#include <fcntl.h>
#include <unistd.h>
#include <sys/ioctl.h>
#include <sys/mman.h>
#include <linux/types.h>

struct dma_heap_allocation_data {
    __u64 len; __u32 fd; __u32 fd_flags; __u64 heap_flags;
};
#define DMA_HEAP_IOC_MAGIC  'H'
#define DMA_HEAP_IOCTL_ALLOC _IOWR(DMA_HEAP_IOC_MAGIC, 0, struct dma_heap_allocation_data)

int dma_alloc(size_t size, void **va_out) {
    size = (size + 4095) & ~4095ul;
    int heap_fd = open("/dev/dma_heap/system-uncached", O_RDWR);
    if (heap_fd < 0) heap_fd = open("/dev/dma_heap/system", O_RDWR);
    if (heap_fd < 0) return -1;
    struct dma_heap_allocation_data ad = {};
    ad.len = size;
    ad.fd_flags = O_RDWR | O_CLOEXEC;    // O_RDWR is required, otherwise mmap fails with Permission denied
    if (ioctl(heap_fd, DMA_HEAP_IOCTL_ALLOC, &ad) < 0) { close(heap_fd); return -1; }
    close(heap_fd);
    if (va_out) {                        // Return user-space address for CPU to fill/read data
        void *m = mmap(NULL, size, PROT_READ | PROT_WRITE, MAP_SHARED, ad.fd, 0);
        if (m == MAP_FAILED) { close(ad.fd); return -1; }
        *va_out = m;
    }
    return ad.fd;
}
```

**Step 2: Import and call**

```cpp
int sfd = dma_alloc(1920*1080*4, NULL);
int dfd = dma_alloc( 960*540*4, NULL);

rga_buffer_handle_t sh = importbuffer_fd(sfd, 1920, 1080, RK_FORMAT_RGBA_8888);
rga_buffer_handle_t dh = importbuffer_fd(dfd,  960,  540, RK_FORMAT_RGBA_8888);
rga_buffer_t s = wrapbuffer_handle(sh, 1920, 1080, RK_FORMAT_RGBA_8888);
rga_buffer_t d = wrapbuffer_handle(dh,  960,  540, RK_FORMAT_RGBA_8888);

imresize(s, d);                          // imrotate/imcvtcolor are used the same way as in 3.1

releasebuffer_handle(sh);                // Release handles when done
releasebuffer_handle(dh);
close(sfd); close(dfd);
```

Note: within a single call, `src` and `dst` must both use handles or both use virtual addresses; mixing them causes an error:

```plain
librga only supports the use of handles only or no handles
```

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-buildroot-using-and-testing-librga-en/e15_09_img021.png)

Result of 90° rotation:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-buildroot-using-and-testing-librga-en/e15_09_img022.png)

## 4. Measured Performance

Average over 200 iterations in synchronous mode on OK1126B:

**Using dma-heap file descriptors:**

| Operation | Average Time | Frame Rate |
| --- | --- | --- |
| Scale RGBA 1920x1080 -> 960x540 | 3.05 ms | 327.8 fps |
| Scale RGBA 960x540 -> 1920x1080 | 3.50 ms | 285.6 fps |
| Scale NV12 1920x1080 -> 960x540 | 3.05 ms | 327.4 fps |
| Scale RGBA 3840x2160 -> 1920x1080 | 11.60 ms | 86.2 fps |
| Rotate 90° RGBA 1920x1080 | 3.80 ms | 263.5 fps |
| Rotate 180° RGBA 1920x1080 | 4.63 ms | 216.2 fps |
| Convert NV12 -> RGB888 1920x1080 | 3.04 ms | 329.2 fps |
| Convert NV12 -> RGBA 1920x1080 | 3.06 ms | 326.4 fps |
| Convert NV12 -> RGB888 3840x2160 | 11.56 ms | 86.5 fps |
| Copy RGBA 1920x1080 | 3.22 ms | 310.9 fps |

**Using virtual addresses:**

| Operation | Average Time | Frame Rate | CPU Time/Frame |
| --- | --- | --- | --- |
| Scale RGBA 1920x1080 -> 960x540 | 9.64 ms | 103.7 fps | 5.20 ms |
| Scale RGBA 3840x2160 -> 1920x1080 | 36.29 ms | 27.6 fps | 18.80 ms |
| Rotate 90° RGBA 1920x1080 | 14.42 ms | 69.4 fps | 7.95 ms |
| Rotate 180° RGBA 1920x1080 | 16.42 ms | 60.9 fps | 8.85 ms |
| Convert NV12 -> RGB888 1920x1080 | 9.51 ms | 105.2 fps | 4.80 ms |
| Copy RGBA 1920x1080 | 13.87 ms | 72.1 fps | 8.00 ms |

Conclusion: the dma-heap method is 3-4x faster than the virtual-address method with near-zero CPU usage, so the dma-heap method is recommended.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-buildroot-using-and-testing-librga-en/e15_09_img023.png)
