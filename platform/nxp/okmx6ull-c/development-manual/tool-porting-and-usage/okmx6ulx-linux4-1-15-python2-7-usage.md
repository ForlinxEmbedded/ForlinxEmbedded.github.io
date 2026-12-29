# OKMX6ULx Linux 4.1.15 Using Python 2.7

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

## Overview

This document describes how to enable Python 2.7 support on the OKMX6ULL-S development board. Users can follow this document to perform the operations.

## 1. Using Python 2

1. Enter the Linux OS and press Enter after typing `python` to start Python.

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718863021608-7446803d-a66c-43cf-9879-9eaf32c529e9.png)

2. Enter the `python` command as shown below:

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718863021784-7f881d8b-dd68-41d0-acdf-252d66975936.png)

Press Ctrl+D to exit Python.

3. Write a simple Python script using the `vi` editor:

vi test.py

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718863022053-2423b7a0-9829-4f37-b69b-d7602e254926.png)

Save and exit `vi`, grant execute permission to `test.py`, and run it from the command line:

root@freescale ~$ python test.py

The output is as follows:

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718863022274-a5de6f7c-cf69-4a62-ad77-8f582a990ad3.png)

## 2. Adding Third-Party Libraries

One advantage of Python is that module components can be downloaded and installed locally. `pip` needs to be installed.

[https://pypi.python.org/pypi/pip](https://pypi.python.org/pypi/pip)

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718863022448-5b0a3a3d-5fce-4c91-8f59-7624a136acf3.png)

Download `pip-18.1.tar.gz`, copy it to the board, and extract it:

```text
$ cd pip-18.1
$ python setup.py install
```

`pip` is now installed.

## 3. Common Issues

The following error is caused by the missing `xmlrpclib` library, which is absent in Python 2.x. Upgrading to Python 3 resolves it.

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718863022734-0fcdd39c-7744-4461-9b2b-647f8e2328cb.png)

[http://effbot.org/downloads/#xmlrpclib](http://effbot.org/downloads/#xmlrpclib)

Download the archive and install it:

```text
$ cd xmlrpclib-1.0.1
$ python setup.py build
$ python setup.py install
```

Third-party libraries can now be installed (make sure the development board has network access):

```text
$ pip install cython -i http://pypi.douban.com/simple --trusted-host pypi.douban.com
```

The following shows the installation of Cython, a C-language extension tool for Python that uses mixed types to compile Python into C modules for performance improvements. A successful installation is shown below.

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718863022915-c84ce1dc-e3ce-4d00-91de-77800810254c.png)
