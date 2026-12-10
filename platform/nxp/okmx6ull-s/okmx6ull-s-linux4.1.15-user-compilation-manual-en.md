# Linux 4.1.15_User's Compilation Manual_V1.0

Document classification: □ Top secret □ Secret □ Internal information ■ Open

## Copyright

The copyright of this manual belongs to Baoding Forlinx Embedded Technology Co., Ltd. Without the written permission of our company, no organizations or individuals have the right to copy, distribute, or reproduce any part of this manual in any form, and violators will be held legally responsible.

Forlinx adheres to copyrights of all graphics and texts used in all publications in original or license-free forms. 

The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives.

## Revision History

| Date       | Manual Version | Revision History |
| ---------- | -------------- | ---------------- |
| 25/08/2021 | V1.0           | Initial release  |

## Overview

This manual describes VMware installation, Ubuntu development environment setup, and software compilation for the OKMX6ULL-S development board.

## Application Scope

This manual applies to OKMX6ULL-S development boards with 512 MB of RAM and 4 GB or 8 GB of eMMC storage, or 256 MB of RAM and 256 MB of NAND flash.

## 1. VMware Workstation Installation

This chapter uses VMware Workstation 15 Pro v15.1.0 to demonstrate virtual machine installation and configuration.

### 1.1 VMware Download and Licensing

Download Workstation Pro from the [VMware website](<https://www.vmware.com/cn.html>) and obtain a product key. The licensing options described in this manual are a purchased license or a trial version.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250649578_09e16fbc_59c1_4d49_a5a8_3172ed25c323.png)

After downloading the installer, double-click it to launch the installation wizard.

### 1.2 VMware Installation

1. Double-click the installer to open the installation wizard.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250649944_b0987105_6acb_4501_9663_cf6d1a540211.png)

2. Click **Next**.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250650194_b10c092b_77fe_4913_bbbd_86486dd3cbee.png)

3. Check **I accept the terms in the license agreement** and click **Next**.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250650471_0a54974c_df2d_4b1b_9c02_a5d106ff6fee.png)

4. Select the desired installation location and click **Next**.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250650743_e5ddca04_05d5_46f6_a19f_6c5b33c640f6.png)

5. Select the checkbox shown below and click **Next**.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250650979_63c982b4_db34_4564_8a06_641828ffa7d9.png)

6. Select the shortcut options and click **Next**.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250651289_595b38db_24dc_4734_abd1_380b1ab91231.png)

7. Click **Install**.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250651590_c560b970_19f8_4ab8_8213_ba1267f98e38.png)

8. Wait for the installation to complete.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250651864_51dcc286_cc19_4621_a781_6556cbcbe41b.png)

9. Click **Finish** to begin using the trial version. For long-term use, obtain a license from the official website and enter the license key.

---

## 2. Preconfigured Ubuntu Development Environment

**Note:**

* **Beginners are advised to use the virtual machine environment already prepared by Forlinx, which has the cross-compiler and Qt environment installed. After reading this chapter, you can skip directly to the compilation chapter.**
* **The account provided for the development environment is: forlinx; the password is: forlinx**

VMware supports importing an existing virtual machine or creating a new one. This chapter describes the import procedure.

Download the Forlinx development environment and compare the MD5 checksum of the downloaded archive with the supplied checksum. If the values differ, download the archive again.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715402951335_d7801284_b8dd_4dd5_a6ab_6ceb3f82eec4.png)

Select all archive files, right-click, and extract them to `MX6UL&MX6ULL-linux4.1.15-VM15.1.0-ubuntu18.04`:

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715402951493_24f7ded4_9905_41e9_8a17_379611892b0e.png)

The extracted files are shown below:

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715402951678_cb314b78_cac5_4dfb_8033_183f4eb4587b.png)

Open the `Ubuntu18.04 64 位.vmx` file in the `MX6UL&MX6ULL-linux4.1.15-VM15.1.0-ubuntu18.04` directory to import the virtual machine.

1. Open VMware Workstation.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715402951929_ed8f1ee9_2b2d_4d35_aae8_4ba6f06d4919.png)

2. Navigate to the extracted `MX6UL&MX6ULL-linux4.1.15-VM15.1.0-ubuntu18.04` directory and double-click the virtual machine configuration file.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715402952141_e31918c3_178d_4f9d_9300_42c956775ebb.png)

3. Click **Start this virtual machine** to boot Ubuntu.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715402952378_b9ac95a7_b068_4ffe_ad9d_73e683e505e8.png)

4. Enter the default username and password (`forlinx` for both), then click **Sign in**.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715402952623_cc74cd33_52f9_4cac_b31b_ea7303d6f1ff.png)

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715402952902_73e3106b_f33e_4dcb_9f86_2428add6a2b3.jpeg)

---

## 3. New Ubuntu Development Environment Setup

 **Note:  The following screenshots repeat the virtual machine import procedure in Chapter 2.**









![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250652290_d87c37ef_9b47_4754_92c0_c9759b632989.png)



![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250652531_8db6f606_12ab_4543_a3a4_fea77a199374.png)



![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250652790_0cbe33e0_3486_41c2_9bca_5c689c1c20a1.png)





![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250652983_73b3da6a_7229_40a3_848b_561358ed4ad3.png)



![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250653246_50ee0206_8600_4f6f_8d30_14c5a51739d1.png)



![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250653553_4e443eeb_a8df_47e8_982e_abbb7724c10b.png)



![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250653810_1520eb35_3257_4c89_90f2_5b7244e1a44c.png)

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250654125_77cf7581_2da1_4d9e_9bf2_3f0bd98d79db.png)

**Note: Use the preconfigured virtual machine if you are unfamiliar with environment setup. Skip this chapter if you do not need to create a new environment.**

This chapter covers Ubuntu setup, cross-compiler installation, and Qt Creator installation. Skip the Qt Creator installation if Qt is not required.

### 3.1 Ubuntu System Setup

#### 3.1.1 Ubuntu Virtual Machine Creation

1. Open VMware Workstation and click **Create a New Virtual Machine**.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250654331_159ec813_aa75_47d5_9667_5968740c4dc3.png)

2. Select Custom and click **Next**.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250654582_fb5c5910_498f_44bd_82e0_5733d9f217b3.png)

3. Select the hardware compatibility level for your VMware version. To check the installed version, select **Help → About VMware Workstation**. Click **Next**.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250654941_53e5ddba_0152_4d5a_803b_b53fc71b1ac6.png)

4. Select **Install operating system later** and click **Next**.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250655160_fc056e2c_0edf_42a0_8bc4_3dfdedafb3ce.png)

5. Keep the default and click **Next**.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250655400_fa1c96f0_b54d_4670_a26d_0901977e7232.png)

6. Change the virtual machine name and installation location, and click **Next**.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250655631_15658fc1_9803_461d_ba87_6fc7e9159d71.png)

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250655884_acb053c9_3652_4875_9f19_f7c4bd0dd771.png)

7. Allocate memory according to the host system resources.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250656109_6e63f81d_9497_4184_9780_d5fedd41a3d2.png)

8. Select the network type (NAT by default) and click **Next**. Retain the default settings until the disk capacity configuration step.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250656358_db31cb18_1a69_4083_9cbd_02db0b32014a.png)

9. Retain the default LSI I/O controller:

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250656591_4b8cdae0_c791_410a_a960_c6cd67c32dce.png)

10. Retain the default SCSI disk type.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250656848_6700f71a_c6f5_4ebd_9f7b_2501a052f7bd.png)

11. Here, select **Create a new virtual disk**:

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250657119_02f63bc2_c9e8_4f04_b85e_069bb30ff41d.png)

12. Set the disk capacity to 200 GB, select the virtual disk storage format, and click **Next**.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250657393_834fba94_2792_47ef_8e94_21c60e662a61.png)

13. Retain the default disk filename.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250657782_0418e264_ad77_4ef1_9d23_2cf6c63b5d8a.png)

14. Retain the default settings and click **Finish**.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250657988_98de6671_745e_486a_a923_590d484b5180.png)

The virtual machine is now ready for operating system installation.

The next section describes Ubuntu installation in the virtual machine. Installation on a physical computer follows a similar procedure.

#### 3.1.2 Ubuntu Installation

Download the 64-bit Ubuntu 18.04.5 image (`ubuntu-18.04.5-desktop-amd64.iso`) from the [Ubuntu release website](<http://releases.ubuntu.com/18.04/>).

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250658251_1b713920_6af5_44a0_a69e_2ee2fb72d8d1.png)

1. Right-click the new Ubuntu 64-bit virtual machine and select **Settings**.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250658473_de8c5d2c_1d08_4537_bf45_a2f558581ed1.png)

   The **Virtual Machine Settings** dialog appears:

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250658757_b5a5f240_a3a9_44ee_8fa2_88f76a2be2b8.png)

2. Select **CD/DVD (SATA)**, choose **Use ISO image file**, browse to the downloaded Ubuntu image, and click **OK**.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250659133_f325cb05_e991_4161_a68f_c9939452af4e.png)

3. Verify network connectivity, then start the virtual machine to install Ubuntu.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250659373_c7dca9f7_183a_4630_badb_154d46224d0f.png)

   Wait for the Ubuntu installer to appear:

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250659764_86046509_c7cb_49ff_a754_3c6b1a01a0f9.png)

4. Select the desired language and click **Install Ubuntu**. English is selected by default; Chinese is also available. The language can be changed later. Click **Continue** after making the selection.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250660017_431142e0_de90_4ded_aa84_ea9f0a65b8a0.png)

5. Retain the default options and click **Continue**.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250660257_0d3efb98_0210_4968_9555_f54ed1e0fce4.png)

6. Retain the default settings, click **Install Now**, and click **Continue** in the confirmation dialog.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250660541_26f355d8_0fd3_4259_bcd8_eaa9f675afc2.png)

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250660779_ca2d35b4_a3e4_4450_857f_cf2526aee2fd.png)

7. Select your time zone (Shanghai in this example) and click **Continue**. Set the username and password, then click **Continue** to start installation.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250661064_de71116f_08ef_47a8_82fc_1923d9178e4f.png)

8. If the network connection is slow, click **Skip**. This does not affect installation.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250661357_0dbebcd8_9681_40c6_b540_86f5a971d39d.png)

9. After installation, click **Restart Now** or **Restart Guest**.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250661628_90b80530_29b1_4007_bed1_1cf68dcc8a79.png)

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250661941_2b6d6a33_970e_4bd9_9492_3ec34a514ea3.png)

10. After restarting, log in with the configured username and password.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250662245_fb9f41e7_d24a_4629_97b1_0f255f8549d6.png)

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250662574_58381b3f_1da9_4862_b373_839b54f71db9.png)

11. Configure the virtual machine as shown below, click **OK**, then restart it to verify that Ubuntu boots normally.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250662852_6d162bcc_d18e_4e89_9f11_9954113785db.png)

#### 3.1.3 Basic Ubuntu Configuration

Configure Ubuntu 18.04 after installation.

##### VMware Tools Installation

1. VMware Tools enables clipboard sharing and file drag-and-drop between the Windows host and Ubuntu guest. Select **Virtual Machine → Install VMware Tools**.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250663205_d0bec76a_ce59_4a94_ad32_58561811b733.png)

2. In Ubuntu, open the VMware Tools CD icon on the desktop.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250663453_9fcb0b0a_9062_41cc_9f90_512b7b575dcb.png)

3. Open the VMware Tools icon and locate `VMwareTools-10.3.10-12406962.tar.gz`. The filename may vary by version.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250663681_87b62def_8e2f_46f7_8c24_f524d4abde2e.png)

4. Copy the archive to the home directory (`/home/<username>`).

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250663889_aa23e1aa_e0b9_4dfb_bb3f_b2ae80421729.png)

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250664176_59dd525c_9f71_4287_8c5c_a983cfb28e1f.png)

5. Press **Ctrl+Alt+T** to open a terminal and extract the archive. When prompted by `sudo`, enter the password and press Enter. Password characters are not displayed.

   ```
   forlinx@ubuntu:~$ sudo tar xvf VMwareTools-10.3.10-12406962.tar.gz
   [sudo] password for forlinx:
   ```

6. Run `ls` to verify that the `vmware-tools-distrib` directory was created, then enter it:

   ```
   forlinx@ubuntu:~$ ls
   Desktop   examples.desktop   nfs   snap   tftp   VMwareTools-10.3.10-12406962.tar.gz  vmware-tools-distrib   work
   forlinx@ubuntu:~$ cd vmware-tools-distrib/                         # use the cd command to enter the directory
   forlinx@ubuntu:~/vmware-tools-distrib$ ls                         # list the files in the directory
   bin   caf   doc   etc   FILES   INSTALL   installer   lib   vgauth   vmware-install.pl
   ```

7. Run `sudo ./vmware-install.pl`. Enter the password when prompted, answer `yes` when requested, and press Enter to accept the remaining defaults.

   ```
   forlinx@ubuntu:~/vmware-tools-distrib$ sudo ./vmware-install.pl
   [sudo] password for forlinx:                  # enter the password of the forlinx account; no echo, input is not visible
   ```

   The following example shows an excerpt of the installation output.

   ```
   open-vm-tools packages are available from the OS vendor and VMware recommends
   using open-vm-tools packages. See http://kb.vmware.com/kb/2073803 for more
   information.
   Do you still want to proceed with this installation? [no] yes                # enter yes
   ... ...
   ```

After installation, clipboard sharing and automatic display resizing are available. If the guest does not fill the screen, select **View → Auto Adjust Size → Fit Guest Now** to verify display resizing.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250664407_5c5b939b_3514_4dc3_b76f_81f47e3fc962.png)

##### Basic Settings

Use the Ubuntu settings interface shown below to configure the system.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250664663_ba26b3e7_1cdc_4647_a3c2_8ddf48e8693c.png)

#### 3.1.4 Ubuntu Network Settings

##### NAT Mode

Verify Internet connectivity. In the virtual machine settings, select **Network Adapter → NAT Mode**.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250664850_426b93c2_7c9b_4d7a_91fa_243e1ff3d0fc.png)

In NAT mode, Ubuntu can obtain an IP address dynamically and access the Internet through the host network adapter.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250664663_ba26b3e7_1cdc_4647_a3c2_8ddf48e8693c.png)

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250665078_3191c42c_9083_49cf_ae9f_d366a1b6cd3b.png)

Configure dynamic IP address assignment.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250665381_c01e17ab_0900_4e58_a0c1_dffee6517165.png)

##### Bridged Mode

For the TFTP and SFTP server configurations in this manual, use bridged networking. The host and guest network adapters communicate through a virtual bridge. Configure Ubuntu on the same subnet as the host.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250665664_f28edc2d_29d3_4b2d_8cdf_88279a9a2067.png)

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250665963_a669c00c_d5ba_4131_bf90_ade0a2933857.png)

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250665078_3191c42c_9083_49cf_ae9f_d366a1b6cd3b.png)

Assign a static IP address on the same subnet as the host.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250666255_34bb6031_2baa_4e42_9867_2f2f0ab67b73.png)

**Note: The IP and DNS settings involved in the network settings section should be set according to the user's actual environment; the manual only provides examples.**

#### 3.1.5 USB Device Loading

In the virtual machine settings, select **USB Controller**, set compatibility to USB 3.0, and click **OK**. This enables USB 3.0 device connectivity.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250666517_80d9b767_1b4d_476d_9a8f_dd56fddd00a6.png)

Start the virtual machine and insert a USB flash drive. Right-click the USB device icon in the lower-right corner and select **Connect**. A new mount directory indicates that the drive is connected.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250666787_851404e7_f650_4495_b07a_095751a6b002.png)

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250667108_447fa612_457d_4c9e_8a39_5311d768f6ca.png)

#### 3.1.6 Required Library Installation

Verify Internet connectivity, then install the required build dependencies:

```
forlinx@ubuntu:~$ sudo apt-get update                        # update download source information
forlinx@ubuntu:~$ sudo apt-get install build-essential            # provides the list of software packages required for compilation
forlinx@ubuntu:~$ sudo apt-get install libncurses*               # used to generate text-based user interfaces
forlinx@ubuntu:~$ sudo apt-get install lzop                     # compression/decompression tool based on the Lzo library
forlinx@ubuntu:~$ sudo apt-get install net-tools                 # network configuration tool
```

### 3.2 Cross-Compilation Environment Setup

Cross-compilation setup consists of SDK installation (including the toolchain) and environment variable configuration.

#### 3.2.1 SDK Installation

SDK installer: `Materials/Tools/fsl-imx-x11-glibc-x86_64-meta-toolchain-qt5-cortexa7hf-neon-toolchain-4.1.15-2.0.0.sh`

Copy the installer to a directory such as `/home/forlinx/` and run it from that directory:

```
forlinx@ubuntu:~$ ./fsl-imx-x11-glibc-x86_64-meta-toolchain-qt5-cortexa7hf-neon-toolchain-4.1.15-2.0.0.sh
```

The installer prompts for the target directory (default: `/opt/fsl-imx-x11/4.1.15-2.0.0`).

Press Enter twice to accept the defaults and install the toolchain. Internet access is required during installation. Install the toolchain only once; reopening a terminal or restarting Ubuntu does not require reinstallation.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250667465_9a08b990_d439_42d1_b6bb_76b29c36f9fd.png)

Check the terminal output to confirm successful installation.

#### 3.2.2 Environment Variable Configuration

####  **Note:**

- **After setting the environment variables, as long as you do not change the terminal, you do not need to set them again for the next compilation.**

- **If you open a new terminal or switch accounts, you need to set the environment variables again before compiling.**

The environment setup script defines the target architecture, toolchain, and library paths. Run the following command (include a space after the dot):

```
. /opt/fsl-imx-x11/4.1.15-2.0.0/environment-setup-cortexa7hf-neon-poky-linux-gnueabi
```

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250667972_75b7fef9_99e8_4cdb_af89_98a4c0eedb83.png)

Run `arm-poky-linux-gnueabi-gcc -v` to verify the configuration:

The expected compiler version is GCC 5.3.0:

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250668228_c0622f95_da90_4c5a_9a2e_7353c34b4ede.png)

### 3.3 Qt Creator Installation

Qt Creator is a cross-platform Qt integrated development environment (IDE), including an advanced C++ code editor, project and build management tools, and is suitable for Qt application framework design and application development. The Qt Creator 3.2.1 installation package used here is: [qt-creator-opensource-linux-x86_64-3.2.1.run](<https://download.qt.io/archive/qtcreator/3.2/3.2.1/qt-creator-opensource-linux-x86_64-3.2.1.run>). Copy the installation package to /home/forlinx/work/. Download site: [https://download.qt.io/archive/qtcreator/3.2/3.2.1/](<https://download.qt.io/archive/qtcreator/3.2/3.2.1/>)

#### 3.3.1 Qt Configuration File Modification

After installing the SDK, edit `qmake.conf`.

Open the configuration file at the following path:
/opt/fsl-imx-x11/4.1.15-2.0.0/sysroots/cortexa7hf-neon-poky-linux-gnueabi/usr/lib/qt5/mkspecs/linux-oe-g++/qmake.conf

Delete the line `include(../oe-device-extra.pri)` from qmake.conf.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250668500_de06301e_20c1_4f2b_87d0_ef4c7057420b.png)

Save the file and exit.

#### 3.3.2 Qt Creator Installation

Run the following commands in `/home/forlinx/work/` to install Qt Creator:

```
forlinx@ubuntu:~/work$ chmod u+x qt-creator-opensource-linux-x86_64-3.2.1.run
forlinx@ubuntu:~/work$ ./qt-creator-opensource-linux-x86_64-3.2.1.run
```

Follow the prompts in the graphical installer:

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250668799_4745684c_4a5b_4fe5_8a67_4e441be2ad1e.png)

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250669000_4fdc8c16_426d_4916_8daa_6b47e8b08e3d.png)

Select the desired installation directory.

Launch Qt Creator in the background using its actual installation path:

```
forlinx@ubuntu:~$ /home/forlinx/qtcreator-3.2.1/bin/ qtcreator.sh &
```

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250669257_effe94fc_cd4d_4880_be67_2ee80b2dfc9a.png)

The Qt Creator interface confirms successful installation.

#### 3.3.3 Environment Configuration

**Note:**

- **Be sure to configure the environment variables first (refer to Section 3.2.2) before opening Qt Creator with a command.**

- **Open Qt Creator according to your actual installation path.**

Configure the Qt Creator build environment before compiling applications.

##### 3.3.3.1 Cross-Compiler Configuration

1. In Qt Creator, click Tools -> Options -> Build & Run -> Compilers, then click Add -> GCC.

2. Enter GCC for Name.

3. For Compiler Path, click Browse and select the cross-compiler path: /opt/fsl-imx-x11/4.1.15-2.0.0/sysroots/x86_64-pokysdk-linux/usr/bin/arm-poky-linux-gnueabi/arm-poky-linux-gnueabi-g++, as shown below:

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250669633_7c25ced5_fa39_403c_872d_376d266ecfeb.png)

4. Click **Apply**, then **OK**.

##### 3.3.3.2 Qt Version Configuration

1. In Qt Creator, click Tools -> Options -> Build & Run -> Qt Versions.

2. Then click Add. In the dialog that pops up, select the file /opt/fsl-imx-x11/4.1.15-2.1.0/sysroots/x86_64-pokysdk-linux/usr/bin/qt5/qmake.

3. Click Open to add.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250669864_2b317f77_74e9_48a3_8a99_06225c1e0054.png)

4. You will return to the Qt Version configuration box. Enter Qt 5.6.2 for Version name.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250670159_e0bfb7ea_0f68_4e1b_a2a9_008d88b33448.png)

5. Click **Apply**, then **OK**.

##### 3.3.3.3 Kit Configuration

A kit defines the compiler and Qt version used to build a project. Create a kit using the previously configured cross-compiler and Qt version.

1. In Qt Creator, click Tools -> Options -> Build & Run -> Kits, then click Add. The configuration section appears.

2. Enter qt5.6.2 for Name.

3. Select GCC for Compiler.

4. Select Qt 5.6.2 for Qt version.

5. Enter linux-oe-g++ for Qt mkspec.

   ![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250670548_dbe110d4_6173_4451_8c86_37bf2daf83db.png)

6. Click **Apply**, then **OK**.

#### 3.3.4 Installation Troubleshooting

**Note: The following are some issues encountered when installing Qt Creator 3.2.1 and their solutions. Different Ubuntu and Qt Creator versions will have different issues. The following is only one situation encountered during installation and is for reference only. When installing, please solve problems according to your own actual situation.**

##### Help Library Loading Error

If Qt Creator reports `qtcreator-3.2.1/lib/qtcreator/plugins/libHelp.so: Cannot load library /home/forlinx/qt`, the Help feature is unavailable. Update the package sources and install the required packages.

**Solution:**

1. Add a mirror source to /etc/apt/sources.list. Use `sudo vi /etc/apt/sources.list` to open the file and add at the end: `deb http://archive.ubuntu.com/ubuntu/ trusty main universe restricted multiverse`;

2. Notify Ubuntu to enable the new update source: `sudo apt-get update`

3. Install the relevant packages:

   ```
   sudo apt-get install libgstreamer0.10-dev
   sudo apt-get install libgstreamer-plugins-base0.10-dev
   ```

##### Project Write-Permission Error

A write-permission error may occur when opening a project as a regular user.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250670824_a2e865d3_2ec7_4693_9062_1f2060b19d57.png)

**Solution:**

1. Check whether the original Qt file has execute permission under the current account.

2. Add write permission to the user group: `sudo chmod -R o+w audio/`

## 4. Software Compilation

This chapter requires an installed SDK and cross-compilation toolchain. Use the preconfigured Forlinx environment or complete the setup in the preceding chapters.

This chapter covers kernel builds, root filesystem preparation, and application compilation.

### 4.1 Build Preparation

#### 4.1.1 Development Environment Specifications

- Development environment OS: Ubuntu 18.04 64-bit

- Cross toolchain: arm-poky-linux-gnueabi-gcc 5.3.0

- Development board Bootloader version: u-boot-2016.03

- Development board kernel version: Linux-4.1.15

- Development board Qt version: qt5.6.2

#### 4.1.2 Source Code Transfer

- Kernel source: User Materials\\Linux\\Source Code\\kernel\\linux-4.1.15.tar.bz2

- Filesystem: User Materials\\Linux\\Image\\ rootfs-console.tar.bz2 and rootfs-qt.tar.bz2

- Command-line test programs: User Materials\\Linux\\Test Programs\\cmd

- Qt test programs: User Materials\\Linux\\Test Programs\\qt5.6

VMware Tools enables shared folders between the Windows host and Ubuntu guest. The following procedure uses a shared folder to transfer source files.

Select **Virtual Machine → Settings**.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250671057_8862cd7e_512e_4bd3_83b9_0e8d131f11a8.png)

Click **Options**, enable **Shared Folders**, set the shared directory on the Windows host, and click **OK**.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250671449_7c3cd503_50cd_4462_aaea_da10d90f8e8e.png)

Place the required files in the Windows shared folder: `linux-4.1.15.tar.bz2`, `rootfs-console.tar.bz2` (the example filesystem), `wdttest.c`, and the Qt test application `audio`.

The shared folder is mounted at /mnt/hgfs/share in Ubuntu. List the files in the mount directory:

```
forlinx@ubuntu:~$ ls /mnt/hgfs/share/
audio  linux-4.1.15.tar.bz2  rootfs-console.tar.bz2  wdttest.c
```

Copy the source code from the shared folder to /home/forlinx/work in Ubuntu:

```
forlinx@ubuntu:~$ sudo cp -r /mnt/hgfs/share/audio /home/forlinx/work/
[sudo] password for forlinx:
forlinx@ubuntu:~$ sudo cp /mnt/hgfs/share/linux-4.1.15.tar.bz2 /home/forlinx/work/
forlinx@ubuntu:~$ sudo cp /mnt/hgfs/share/rootfs-console.tar.bz2 /home/forlinx/work/
forlinx@ubuntu:~$ sudo cp /mnt/hgfs/share/wdttest.c /home/forlinx/work/
forlinx@ubuntu:~$ cd /home/forlinx/work/
forlinx@ubuntu:~/work$ ls
audio  linux-4.1.15.tar.bz2  rootfs-console.tar.bz2  wdttest.c                # files copied successfully
forlinx@ubuntu:~/work$
```

#### 4.1.3 Environment Variable Configuration

**Note: After switching accounts, you need to set the environment variables again.**

Set the environment variables before compiling. The source recommends using the root account for kernel builds to avoid permission issues. All subsequent build examples assume the environment is configured:

```
. /opt/fsl-imx-x11/4.1.15-2.0.0/environment-setup-cortexa7hf-neon-poky-linux-gnueabi
```

### 4.2 Kernel Compilation

 **Note:**

- **After extracting the kernel source for the first time, you must first perform a full compilation of the source**

- **After a full compilation, you can perform individual compilation as needed**

Switch to the root account, extract the kernel archive in `/home/forlinx/work`, and enter the source directory:

```
forlinx@ubuntu:~/work$ sudo su                               # switch to the root user
[sudo] password for forlinx:                            # enter the forlinx account password as prompted; no echo
root@ubuntu:/home/forlinx/work# tar xvf linux-4.1.15.tar.bz2       # extract the kernel source
… … extraction information omitted here
root@ubuntu:/home/forlinx/work# cd linux-4.1.15                 # enter the kernel source directory
```

After switching accounts, set the environment variables again:

```
. /opt/fsl-imx-x11/4.1.15-2.0.0/environment-setup-cortexa7hf-neon-poky-linux-gnueabi
```

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250671922_668d9863_18ab_4b76_a054_6d8c97af6262.png)

#### 4.2.1 Full Linux 4.1.15 Kernel Build

The kernel source includes a build script for a full build:

```
root@ubuntu:/home/forlinx/work# cd linux-4.1.15
```

Run the following command from the kernel source directory:

```
root@ubuntu:/home/forlinx/work/linux-4.1.15# ./imx6ull_build.sh
```

The following figure shows the final portion of the build output:

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250672203_919aa0aa_731b_4620_88b9_3aaecdfbc495.png)

A successful build generates `.ko` modules, `zImage` in `linux-4.1.15/arch/arm/boot/`, and `.dtb` files in `linux-4.1.15/arch/arm/boot/dts/` (see Section 4.2.3).

The following table describes selected build commands:

| File | Description |
|---|---|
| make imx6ull_defconfig | 1. This command loads the configuration file into .config (when using menuconfig for graphical configuration, it reads from .config). <br />2. linux-4.1.15/arch/arm/configs/imx6ull_defconfig is the kernel configuration file; when using the source for the first time, this step is required for kernel configuration. <br />3. To configure with menuconfig, perform this step first; after saving and exiting the graphical configuration interface, <br />the latest configuration is updated to .config, and you can copy the configuration in .config to imx6ull_defconfig as a new configuration file. |
| make zImage | Compiles zImage. After successful compilation, the zImage file is generated under linux-4.1.15/arch/arm/boot/. |
| make dtbs | Compiles the device tree. The corresponding dtb files are generated under linux-4.1.15/arch/arm/boot/dts. |
| make modules | Compiles modules. |
| make distclean | Clears the latest .config; after this operation, the kernel must be configured again. |

#### 4.2.2 zImage Build

With the environment variables configured, run the following commands from the kernel source directory:

```
root@ubuntu:/home/forlinx/work/linux-4.1.15# make imx6ull_defconfig
root@ubuntu:/home/forlinx/work/linux-4.1.15# make zImage
```

The generated `zImage` is located in `linux-4.1.15/arch/arm/boot/`.

#### 4.2.3 Device Tree Build

```
root@ubuntu:/home/forlinx/work/linux-4.1.15# make dtbs
```

The device tree source and generated `.dtb` files are located in `linux-4.1.15/arch/arm/boot/dts/`:

| Device Tree File | Generated File | Description |
|---|---|---|
| okmx6ull-s-emmc.dts | okmx6ull-s-emmc.dtb | For eMMC SoM |
| okmx6ull-s-nand.dts | okmx6ull-s-nand.dtb | For 256 MB NAND SoM |

#### 4.2.4 Kernel Module Build

```
root@ubuntu:/home/forlinx/work/linux-4.1.15# make modules
```

The build generates `.ko` files in the corresponding driver directories.

Run `make modules_install INSTALL_MOD_PATH=/home/forlinx/work/` to install the modules in `/home/forlinx/work/`. Package the installed modules as `modules.tar.bz2` and replace the corresponding archive in the flashing tool.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250672534_5fc2a1d6_cee6_48e2_9e34_6ca5506ba727.png)![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250672771_0e9b7628_8734_49d9_921b_9c2802ed64b2.png)

### 4.3 Root Filesystem Preparation

**Note:**

- **Forlinx provides two filesystems: the Qt version (rootfs-qt.tar.bz2) and the console version (rootfs-console.tar.bz2).**

- **Different SoMs use different filesystems; the usage is described in the Software User Manual.**

Use the following procedure to add applications or modify the filesystem.

The example uses `rootfs-console.tar.bz2`.

1. Create a target filesystem folder, for example /home/forlinx/work/rootfs, and enter that directory:

   ```
   forlinx@ubuntu:~/work$ sudo mkdir rootfs
   [sudo] password for forlinx:
   forlinx@ubuntu:~/work$ cd rootfs/
   forlinx@ubuntu:~/work/rootfs$
   ```

2. Copy the filesystem from /home/forlinx/work to the newly created rootfs directory and extract it:

   ```
   forlinx@ubuntu:~/work/rootfs$ sudo cp ../rootfs-console.tar.bz2 ./
   forlinx@ubuntu:~/work/rootfs$ ls
   rootfs-console.tar.bz2                              # copied successfully
   forlinx@ubuntu:~/work/rootfs$ sudo tar xvf rootfs-console.tar.bz2    # extract the file system
   ```

3. Delete the original filesystem archive with the rm command:

   ```
   forlinx@ubuntu:~/work/rootfs$ ls
   bin  dev  etc  forlinx  home  lib  media  mnt  proc  rootfs-console.tar.bz2  run  sbin  sys  tmp  usr  var
   forlinx@ubuntu:~/work/rootfs$ sudo rm rootfs-console.tar.bz2
   forlinx@ubuntu:~/work/rootfs$ ls
   bin  dev  etc  forlinx  home  lib  media  mnt  proc  run  sbin  sys  tmp  usr  var
   forlinx@ubuntu:~/work/rootfs$
   ```

4. After modifying the filesystem as needed, compress it again with the tar command. If operating with a normal account, use the fakeroot command to simulate root privileges to avoid changing file permissions.

   ```
   forlinx@ubuntu:~/work/rootfs$ sudo fakeroot tar cvjf rootfs-console.tar.bz2 *      # there is a space before *
   forlinx@ubuntu:~/work/rootfs$ ls
   bin  dev  etc  forlinx  home  lib  media  mnt  proc  rootfs-console.tar.bz2  run  sbin  sys  tmp  usr  var
   ```

Verify that `rootfs-console.tar.bz2` has been generated. This archive can be flashed to the development board.

### 4.4 Application Compilation and Execution

#### 4.4.1 Command-Line Application Compilation and Execution

**Note: The following operations assume the cross-compiler has been installed and the environment variables have been set.**

This example uses the watchdog test program copied to `/home/forlinx/work` (see Section 4.1.2).

1. Use the cd command to enter the /home/forlinx/work directory:

   ```
   forlinx@ubuntu:~$ cd /home/forlinx/work/
   ```

2. Cross-compile using `$CC`, which is defined by the environment setup script `environment-setup-cortexa7hf-neon-poky-linux-gnueabi`.

   ```
   forlinx@ubuntu:~/work$ $CC wdttest.c -o wdttest
   ```

   Run `file` to inspect the executable:

   ```
   forlinx@ubuntu:~/work$ file wdttest
   ```

   The result is:

   ```
   wdttest: ELF 32-bit LSB executable, ARM, EABI5 version 1 (SYSV), dynamically linked, interpreter    /lib/ld-linux-armhf.so.3, for GNU/Linux 2.6.32, BuildID[sha1]=400fbba6005ea8e7344df7080ab10d9ef54e3a45, not stripped
   ```

   The output confirms that the executable targets 32-bit Arm.

3. Copy the compiled wdttest to the board via a USB flash drive, for example to /home/root, and run the test.

   The default login path for the user is /home/root.

   Copy the compiled wdttest program from the USB mount path to the current path:

   ```
   root@fl-imx6ull:~# cp /run/media/sda1/wdttest  ./
   ```

   Give the program execute permission and run it:

   ```
   root@fl-imx6ull:~# chmod 766 wdttest                            # set execute permission on the program
   root@fl-imx6ull:~#./wdttest /dev/watchdog settimeout 60 &           # run the program
   ```

4. Refer to the "Watchdog Test" chapter of the Software User Manual for testing.

#### 4.4.2 Qt Application Compilation and Execution

##### 4.4.2.1 Qt Application Compilation

**Note: The following operations assume the cross-compiler has been installed and the environment variables have been set.**

###### Command-Line Build with qmake

```
forlinx@ubuntu:~/work$ sudo chmod -R 766 audio/                  # add permissions to the audio application
forlinx@ubuntu:~/work$ qmake
forlinx@ubuntu:~/work$ make
```

###### Qt Creator Build with qmake

Add permissions to the audio application:

```
forlinx@ubuntu:~/work$ sudo chmod -R 777 audio/
```

Open Qt Creator from the command line (use your actual path):

```
forlinx@ubuntu:~/work$ /home/forlinx/qtcreator-3.2.1/bin/qtcreator.sh &
```

In Qt Creator, select **File → Open File or Project**, then select `/root/Desktop/audio/audio.pro`:

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250673002_8eeec956_132a_41de_aec2_0b5cff1fc59f.png)

Click **Open**.

When prompted to retain the original environment settings, select **No**:

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250673233_ed43db64_a4a9_4e78_bec6_c2308c29d1da.png)

The **Configure Project** window appears:

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250673458_69366dba_7469_4347_9e43_c3a42e0948b4.png)

Click **Configure Project**.

The project interface appears:

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250673874_d5986df1_9aea_419e_8008_40f1fc32882f.png)

Select **Build → Clean All** to remove intermediate files. Delete any remaining intermediate files manually if necessary.

Select **Projects** and clear **Shadow build**.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250674193_571b8658_c11d_4c0d_9457_514fa56ec10f.png)

Select **Build → Build All**.

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250674471_ad5b002c_4aae_4f3b_ab93_129705c793b0.png)

When the build completes, the generated `audio` executable is located in `/files/audio/`:

![Image](https://www.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-s/okmx6ull-s-linux4.1.15-user-compilation-manual-en/1715250674850_ad98b9c0_9dbe_4a14_884c_d8be713f5196.png)

##### 4.4.2.2 Qt Application Execution

###### Existing Desktop Application Replacement

1. Flash and boot the Qt system on the development board.

2. Copy the generated `audio` executable to an SD card and insert the card into the development board.

3. Replace the original audio application using the following commands, grant execute permission, synchronize pending writes, and reboot the board.

   Use the cd command to enter the default path of Qt programs in the development board desktop system:

   ```
   root@fl-imx6ull:~# cd /usr/bin/
   ```

   Use the mv command to rename and back up the original audio file:

   ```
   root@fl-imx6ull:/usr/bin/# mv fltest_qt_audio fltest_qt_audiobak
   ```

   Copy the audio program from the SD card to the current directory:

   ```
   root@fl-imx6ull:/usr/bin# cp /run/media/mmcblk1p1/audio ./fltest_qt_audio
   ```

   Give execute permission, save, and reboot the development board:

   ```
   root@fl-imx6ull:/usr/bin# chmod a+x fltest_qt_audio                     # give execute permission to all groups
   root@fl-imx6ull:/usr/bin# sync                                         # sync files
   root@fl-imx6ull:/usr/bin# reboot                                      # reboot the development board
   ```

4. After reboot, open the audio test application in the Qt interface and start playback. Successful playback confirms that the newly built application works.

###### Standalone Qt Application Test

1. Copy the generated audio executable to an SD card, insert the SD card into the development board, and copy the program to the /home path.

2. Set execute permission on the program.

3. You need to run `export DISPLAY=:0.0` to load the Qt environment variable before testing the Qt program.

Copy the audio file from the SD card mount path to the development board's /home path:

```
root@fl-imx6ull:~#cp /run/media/mmcblk1p1/audio /home
```

Use the cd command to enter the /home directory and give audio execute permission:

```
root@fl-imx6ull:/home# chmod a+x audio
```

Set the Qt environment variable:

```
root@fl-imx6ull:/home# export DISPLAY=:0.0
```

Run the audio application:

```
root@fl-imx6ull:/home# ./audio
```

##### 4.4.2.3 Qt Desktop Programs (eMMC Version Only)

###### Application Autostart Configuration

After the Qt system boots, the desktop program starts by default. If you need to auto-start a user program, modify /etc/matchbox/session in the filesystem.

Add your own application after `matchbox-desktop &`, for example the ping test program: `fltest_qt_ping &`

The ping test program will start automatically at boot.

If you comment out the following:

```
# matchbox-desktop &
# matchbox-panel --titlebar --start-applets $START_APPLETS --end-applets $END_APPLETS &
```

the desktop will not run and the title bar will not be displayed.

If you modify the match-panel options, the title bar content changes. For example, removing clock from "END_APPLETS=clock,battery,$KEYBOARD_APPLET,systray,startup-notify,notify" will hide the time. For example:

```
START_APPLETS=showdesktop,windowselector
END_APPLETS=battery,$KEYBOARD_APPLET,systray,startup-notify,notify
matchbox-panel --titlebar --start-applets $START_APPLETS --end-applets $END_APPLETS &
```

###### Desktop Application Registration

###### Desktop Folder Configuration

1. Folder settings are stored in /usr/share/matchbox/vfolders, for example Forlinx.directory:

```
[Desktop Entry]
Name=Forlinx
Name[de]=Einstellungen
Comment=Forlinx test app
Comment[de]=Forlinx test app
Icon=mbfolder.png
Type=Directory
Match=Forlinx
```

The important attribute is Match, which determines what type of app is displayed in that folder.

2. The display order of folders is in /usr/share/matchbox/vfolders/Root.order:

```
Forlinx
Applications
Utilities
Games
Settings
All
```

###### Application Configuration

Icon directory: /usr/share/pixmaps

Application settings: /usr/share/applications

Each application corresponds to a .desktop file. Taking Ping as an example:

```
[Desktop Entry]
Name=Qt5 Ping
Exec=/usr/bin/fltest_qt_ping
Icon=ping-icon
Type=Application
Categories=Forlinx;
```

The `.desktop` file specifies the icon, executable path, and desktop folder.




