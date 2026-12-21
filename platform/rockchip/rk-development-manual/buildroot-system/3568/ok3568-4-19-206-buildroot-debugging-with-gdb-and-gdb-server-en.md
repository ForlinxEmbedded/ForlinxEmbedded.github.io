# OK3568 4.19.206 Buildroot Debugging with GDB and GDB Server

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Debugging with GDB and GDB Server

GDB Path in Ubuntu Virtual Machine:

forlinx@ubuntu:~/ok3568/OK3568-linux-source/prebuilts/gcc/linux-x86/aarch64/gcc-linaro-6.3.1-2017.05-x86_64_aarch64-linux-gnu/bin$

Set Up Environment Variables:

(Modify the path according to your actual environment)

After configuring the environment variables, you can directly invoke the cross-compilation toolchain from the command line.

```text
export 	PATH=$PATH:/home/forlinx/ok3568/OK3568-linux-source/prebuilts/gcc/linux-x86/aarch64/gcc-linaro-6.3.1-2017.05-x86_64_aarch64-linux-gnu/bin
```

1\. Set the board IP and port number;

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Debugging_with_GDB_and_GDB_Server/1719647266927_284d29e6_1d83_4014_8c57_35a1202b8c98.png)

2\. Set the IP address of the virtual machine to ensure that the development board IP can be pinged.

Use the network cable to connect the development board and the computer, and set the development board, the computer and the virtual machine in the same network segment;

3\. Compile the application in the development environment;

```text
aarch64-linux-gnu-gcc -g gpiotest.c -o gpiotest
```

4\. Copy to the development board;

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Debugging_with_GDB_and_GDB_Server/1719647267133_2a7a7827_19c5_4c4a_92a9_5e3188f26a03.png)

Copy the gpiotest executable file to the development board and execute the following command:

```text
gdbserver 172.16.0.169:2345 gpiotest
```

Where 172.16.0.169 is the IP address of the board and the port number is 2345.

5\. Debug.

Change to the gpiotest executable directory:

Execute the following command:

```text
arch64-linux-gnu-gdb ./gpiotest
target remote 172.16.0.169:2345
```

At this point, you can debug according to your needs. Here are some common commands.

(1) l (list): List): List all source code

(2) b (breakpoint): Set a breakpoint

(3) c (continue): Continue execution until the next breakpoint

(4) s: Single step execution

(5) n: Single step execution, but step will enter the function, but next will not

(6) p a: Print the value of the variable a

(7) Q: Exit. Enter this command to exit gdbserver on the development board.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Debugging_with_GDB_and_GDB_Server/1719647267357_1f3f469f_0d05_4f19_8b2c_b491ac4ff249.png)
