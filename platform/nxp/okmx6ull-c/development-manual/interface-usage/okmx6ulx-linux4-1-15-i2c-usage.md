# OKMX6ULx Linux 4.1.15 I2C Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 4.1.15 operating system on the Forlinx OKMX6ULL platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2022 | V1.0 | Initial Version |
| 30/11/2022 | V1.1 | Added support and test for PCF8563 |

## Overview

This document describes how to use I2C on the OKMX6ULL-S development board. Users can follow this document to perform the operations.

OKMX6ULL is configured with two I2C interfaces by default: `i2c1` and `i2c2`.

You can check them under `/dev` in the system:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-i2c-usage/1722042072183_74175c8f_ee0d_4890_97c1_433f8da8672c.png)

Here `i2c-0` corresponds to `i2c1` in the device tree, and `i2c-1` corresponds to `i2c2`.

The following uses reading the `seconds` register of the RX8010 RTC chip as an example.

If the RTC chip is a PCF8563, change the I2C address to `0x51` and the register address to `0x02`.

That is, change the following in the example source code:

```text
TD_ST ATUS = i2c_read_data(0x32, 0x10);
```

to:

```text
 TD_STATUS = i2c_read_data(0x51, 0x02);
```

The test source code example is as follows:

```text
#include <stdio.h>
#include <sys/types.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <unistd.h>

#include <linux/i2c.h>
#include <linux/i2c-dev.h>
#include <sys/ioctl.h>

int fd;

int i2c_read_data(__u16 slave_addr, __u8 reg_addr)
{
	__u8 data[7];
	__u8 RX8010_REG_SEC;
	int ret;
	struct i2c_rdwr_ioctl_data i2c_read_rtc;

	struct i2c_msg msg[2] = {
		[0] = {
			.addr = slave_addr,
			.flags = 0,
			.buf = &reg_addr,
			.len = sizeof(reg_addr)
		},
		[1] = {
			.addr = slave_addr,
			.flags = 1,
			.buf = data,
			.len = sizeof(data)
		}
	};

	i2c_read_rtc.msgs = msg;
	i2c_read_rtc.nmsgs = 2;

	ret = ioctl(fd, I2C_RDWR, &i2c_read_rtc);
	if(ret < 0)
	{
		perror("ioctl error is:");
		return ret;
	}
	RX8010_REG_SEC = data[0];
	return RX8010_REG_SEC;
}
int main(int argc, char* argv[])
{
	__u8 TD_STATUS;

	fd = open("/dev/i2c-0", O_RDWR);
	if(fd < 0)
	{
		perror("open error\n");
		return fd;
	}
	while(1)
	{
		TD_STATUS = i2c_read_data(0x32, 0x10);
		printf("TD_STATUS value is %x\n", TD_STATUS);
		sleep(1);
	}
	return 0;
}
```

Compile it in the Linux kernel source tree (for example, `linux-4.1.15`):

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-i2c-usage/1722042072399_013ac44e_38c2_4605_b5b9_a255c7a7b704.png)

Copy the compiled `i2c` executable to the board, grant execute permission, and run it. The value in the `seconds` register of the RX8010 is printed once per second.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-i2c-usage/1722042072623_2e6231dc_3c00_4c89_bd60_5ec4a32274ed.png)
