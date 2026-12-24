# PATCH Files and How to Use Them

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 07/02/2025 | V1.0 | Initial release |


## Overview

This document describes how to generate, inspect, and apply patch files.

## 1. Generating a Patch

```text
git diff HEAD^ HEAD > patchfile.patch

git format-patch HEAD^
```text
- `git diff`: displays differences between files.
- `HEAD^`: the commit before the current commit.
- `HEAD`: the current commit.
- `>`: redirects the `git diff` output to a file; `patchfile.patch` is the output file name.

![Generating a patch with git diff](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/patch-files-and-how-to-use-them-en/1725432039454_65988e03_8351_476c_8d99_01c3a3d19ae6.jpeg)

## 2. Inspecting a Patch

```text
cat patchfile.patch
```text
![Patch file contents](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/patch-files-and-how-to-use-them-en/1725432060356_73b5a340_3e93_4513_8678_32f380141323.png)

Header fields:

![Patch header fields](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/patch-files-and-how-to-use-them-en/1725432094579_10fe2689_0120_4a06_b400_c0e863ce1cd5.png)

- `---` indicates the original file name.
- `+++` indicates the modified file name.

![Patch hunk header](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/patch-files-and-how-to-use-them-en/1725432917929_c9370318_8d24_48e4_9372_ec8778b029f3.png)

- `-15,9` means: starting from line 15 of the original file, 9 lines differ.
- `+15,9` means: starting from line 15 of the modified file, 9 lines differ.
- `@@ @@` marks the start of a hunk.
- `-` means the line is removed in the modified file.
- `+` means the line is added in the modified file.
- A line with neither `+` nor `-` is unchanged and present in both files.

## 3. Applying a Patch

If the source tree is not managed by Git, change to the directory where the patch should be applied and run:

```text
patch -p1 < patchfile.patch
```text
![Applying a patch with patch -p1](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/patch-files-and-how-to-use-them-en/1725436957617_318551e2_daef_4130_8d1f_874b71541feb.png)

To reverse (unapply) the patch:

```text
patch -p1 -R < ***.patch
```text
If the source tree is managed by Git, run:

```text
git am patchfile.patch
```text
To abort a `git am` operation:

```text
git am --abort
```text
