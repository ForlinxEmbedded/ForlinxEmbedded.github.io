# OK3568 5.10.160 Buildroot Configuring Multi-User Permissions for SSH and FTP

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/03/2026 | V1.0 | Initial release |

## 1. Test Users
When logging in to a system, you normally consider two account types: `root` and regular users.

On this system, `root` is the default user and no regular user is created by default.

Under the `root` account, the network ports and services reported by `ss` are as follows:

```text
root@OK3568-buildroot:~# ss -tulnp
Netid   State    Recv-Q    Send-Q                     Local Address:Port       Peer Address:Port   Process
udp     UNCONN   0         0                           172.20.2.151:123             0.0.0.0:*       users:(("ntpd",pid=796,fd=19))
udp     UNCONN   0         0                              127.0.0.1:123             0.0.0.0:*       users:(("ntpd",pid=796,fd=18))
udp     UNCONN   0         0                                0.0.0.0:123             0.0.0.0:*       users:(("ntpd",pid=796,fd=17))
udp     UNCONN   0         0            [fe80::3c1d:38ff:fefa:89d4]:123                   *:*       users:(("ntpd",pid=796,fd=24))
udp     UNCONN   0         0                                  [::1]:123                   *:*       users:(("ntpd",pid=796,fd=20))
udp     UNCONN   0         0                                      *:123                   *:*       users:(("ntpd",pid=796,fd=16))
tcp     LISTEN   0         0                              127.0.0.1:5037            0.0.0.0:*       users:(("adbd",pid=971,fd=5))
tcp     LISTEN   0         0                                0.0.0.0:80              0.0.0.0:*       users:(("lighttpd",pid=803,fd=4))
tcp     LISTEN   0         0                                0.0.0.0:5555            0.0.0.0:*       users:(("adbd",pid=971,fd=12))
tcp     LISTEN   0         0                                0.0.0.0:21              0.0.0.0:*       users:(("vsftpd",pid=999,fd=3))
tcp     LISTEN   0         0                                0.0.0.0:22              0.0.0.0:*       users:(("sshd",pid=809,fd=3))
tcp     LISTEN   0         0                                      *:22                    *:*       users:(("sshd",pid=809,fd=4))
```

The `sshd` and `vsftpd` services are running normally, so SSH and FTP are available. SFTP is provided by the SSH service; when SSH works normally, SFTP is generally available as well.

No regular user exists by default, so add one.

Use `adduser` to create a regular user named `forlinx`:

```text
root@OK3568-buildroot:~# adduser forlinx
adduser: user 'forlinx' in use

### Normally, adduser first prompts for the regular user name and then for the password. After these two steps, the regular user is created.
### In this case, the user already exists, so the tool reports "user 'forlinx' in use".
```

## 2. Remote Service Analysis and Special Restrictions

Different application scenarios require different remote-service permissions. For example:

> A customer requires `root` to be able to log in through SSH, FTP, and SFTP with read/write access to all files and folders. A regular user must be denied SSH login, but allowed to use FTP and SFTP with read/write access limited to `/userdata/Network`.

This requirement is mainly implemented by configuring the services for the regular user. If `root` is allowed to log in, it normally has read/write access to all files and directories, except for certain system files and directories.

The following sections analyze how to implement such restrictions.

> **Note:** To restart the SSH and SFTP services and apply configuration changes immediately, run `sh /etc/init.d/S50sshd restart`. To restart the FTP service, run `sh /etc/init.d/S70vsftpd restart`.

### 2.1 SSH

#### 2.1.1 Allowing both root and regular users to log in
1. Edit `/etc/ssh/sshd_config`.

```text
### Make sure PermitRootLogin yes is set

#LoginGraceTime 2m
PermitRootLogin yes
#StrictModes yes
```

In addition, make sure the file does not contain restrictive `AllowUsers` or `DenyUsers` lines.

Alternatively, use `AllowUsers` to add both users:

```text
#AllowAgentForwarding yes
#AllowTcpForwarding yes
AllowUsers root forlinx
#GatewayPorts no
#X11Forwarding no
```

2. Test login.

![root SSH login test](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-configuring-multi-user-permissions-for-ssh-and-ftp-en/1774424261299_96717fcd_fb27_42fd_85c0_095a56eee408.png)

![Regular-user SSH login test](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-configuring-multi-user-permissions-for-ssh-and-ftp-en/1774424265821_7f903eee_038c_4a36_8605_3f7c3d791275.png)

Both login methods work.

#### 2.1.2 Allowing only root or only a regular user to log in
The configuration is still made in `/etc/ssh/sshd_config`.

1. Allow only `root` to log in:

```text
PermitRootLogin yes
AllowUsers root
```

The only setting that needs to change is `AllowUsers`. List the users that are allowed to log in. A user who is not listed, such as `forlinx`, is rejected automatically.

Login test:

![Regular user rejected by SSH](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-configuring-multi-user-permissions-for-ssh-and-ftp-en/1774424313185_ecbe306b_2615_4480_b6da_910ed845a9c9.png)

2. Allow only the regular user to log in:

The configuration is similar; change `root` to `forlinx`.

```text
PermitRootLogin yes
AllowUsers forlinx
```

> **Note:** Some documents state that `PermitRootLogin` must be set to `no` when only regular users are allowed. In testing, this option did not affect user login; login was controlled only by `AllowUsers`, provided that `AllowUsers` was present.

Login test:

![root rejected by SSH](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-configuring-multi-user-permissions-for-ssh-and-ftp-en/1774424336593_ece8c5cd_452e_4e53_89dc_7aa0205b58c2.png)

#### 2.1.3 Read/write and read-only permission control
SSH provides a terminal environment, so its read/write permissions depend entirely on the underlying Linux filesystem permissions and cannot be restricted at the SSH service layer. To control file access, use `chmod` and `chown` to modify the file permissions and ownership.

### 2.2 SFTP

#### 2.2.1 Allowing both root and regular users to log in
SFTP depends on the SSH login configuration.

```text
### Set PermitRootLogin yes, do not restrict AllowUsers, or add both users
PermitRootLogin yes
AllowUsers root forlinx
```

Make sure `/etc/ssh/sshd_config` also contains the following line:

```text
# override default of no subsystems
Subsystem       sftp    /usr/libexec/sftp-server
```

Without it, connections fail.

![SFTP connection failure](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-configuring-multi-user-permissions-for-ssh-and-ftp-en/1774424387190_90021825_52ff_41b3_8be0_638e3e57a1a7.png)![SFTP connection failure details](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-configuring-multi-user-permissions-for-ssh-and-ftp-en/1774424391478_a766353a_bedd_4392_b2f8_187f019eb77b.png)

Neither user can connect normally.

#### 2.2.2 Allowing only root or only a regular user to log in
1. Allow only `root` to log in:

As with SSH, set `PermitRootLogin yes` and add `AllowUsers root`.

```text
### Required configuration
PermitRootLogin yes
AllowUsers root
Subsystem sftp  /usr/libexec/sftp-server
```

![root SFTP login test](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-configuring-multi-user-permissions-for-ssh-and-ftp-en/1774424419918_837f65a6_e729_4c2f_94eb_ef39616cb389.png)![root SFTP directory listing](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-configuring-multi-user-permissions-for-ssh-and-ftp-en/1774424422998_d20bc726_f662_4e03_b273_8088a06bafd8.png)

2. Allow only the `forlinx` user to log in:

As with SSH, set `PermitRootLogin yes` and add `AllowUsers forlinx`.

```text
### Required configuration
PermitRootLogin yes
AllowUsers forlinx
Subsystem sftp  /usr/libexec/sftp-server
```

![Regular-user SFTP login test](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-configuring-multi-user-permissions-for-ssh-and-ftp-en/1774424440286_ead4f8e2_049b_477e_b4d5_7277eb7a2d91.png)![Regular-user SFTP directory listing](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-configuring-multi-user-permissions-for-ssh-and-ftp-en/1774424443271_4730bb93_992a_4a00_a311_c7d0905b7027.png)

#### 2.2.3 Read/write and read-only permission control
Read/write permissions work in the same way as for SSH and must be combined with the underlying Linux permissions. The owner of the target directory should be the corresponding user.

To allow read access but deny write access, in addition to the Linux `755` permission, the SFTP server can enforce read-only mode. Add the following lines to the end of `/etc/ssh/sshd_config`:

```text
Match User forlinx
    ForceCommand /usr/libexec/sftp-server -R
```

With the `-R` option, the user can only download files through SFTP and cannot upload or modify them, regardless of the underlying Linux permissions.

![SFTP read-only test](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-configuring-multi-user-permissions-for-ssh-and-ftp-en/1774424464292_611a8016_b89f_4ddd_baeb_1e2e882ef3ff.png)![SFTP upload rejected](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-configuring-multi-user-permissions-for-ssh-and-ftp-en/1774424467011_fb133eb9_05a8_4ffe_80d7_decbcbd42685.png)

Here, `forlinx` can be replaced with `root`; the same behavior applies.

#### 2.2.4 Restricting a regular user to a specific directory
This example restricts a regular user to `/userdata/Network`, with read/write access limited to that directory.

Add the following configuration to `/etc/ssh/sshd_config`:

```text
Match User forlinx
    ChrootDirectory /userdata   ### After this takes effect, /userdata is the visible root directory for the SFTP session.
    ForceCommand internal-sftp -d /Network ### Use the built-in SFTP service and start in /Network, which has read/write permission.
    AllowTcpForwarding no
    X11Forwarding no
```

Note the following requirements:

The chroot root directory `/userdata` and all of its parent directories must be owned by `root` and must have permissions no broader than `755`. The subdirectory used for uploads, `/Network`, must be assigned to `forlinx` with `chown forlinx:forlinx`. **These conditions are mandatory for directory-restricted SFTP login.**

```text
chown root:root /userdata
chmod 755 /userdata
chown forlinx:forlinx /userdata/Network
chmod 777 /userdata/Network
```

![SFTP chroot test](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-configuring-multi-user-permissions-for-ssh-and-ftp-en/1774424545160_6f343e89_4174_44e0_8fb6_21f043a13f42.png)

This method has one issue: if `/userdata` contains files or folders other than `Network`, the restricted user can still read and write those items.

There are two ways to avoid this.

1. Create a deeper restriction directory.

The current example restricts the user to `/userdata/Network`, but the chroot root is `/userdata`. To hide other entries under `userdata`, add another directory level. Change the restricted directory to `/userdata/sftp/Network` and update `/etc/ssh/sshd_config` accordingly:

```text
Match User forlinx
    ChrootDirectory /userdata/sftp
    ForceCommand internal-sftp -d /Network
    AllowTcpForwarding no
    X11Forwarding no
```

With this change, the parent of `Network` contains nothing except `Network` itself. Set the ownership and permissions of the `sftp` directory:

```text
chown root:root /userdata/sftp
chmod 755 /userdata/sftp
```

Now the user cannot write files in the parent directory of `Network` during an SFTP session; read/write access is limited to `Network`.

![Nested SFTP chroot test](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-configuring-multi-user-permissions-for-ssh-and-ftp-en/1774424575217_5c35d7b7_a231_4ee2_bca2_22dfd4fd11e2.png)![Nested SFTP chroot directory listing](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-configuring-multi-user-permissions-for-ssh-and-ftp-en/1774424578211_780a29eb_9fe9_4c97_b66f_5afd3c698193.png)

2. Tighten permissions on all files and folders except `Network`.

For example, if there is a folder named `other_folder`:

```text
# Assume there is a folder named other_folder
chown root:root /userdata/other_folder
chmod 755 /userdata/other_folder
```

Permission `755` (`drwxr-xr-x`) means that only the owner, `root`, has write (`w`) permission. `forlinx`, as "Others", has only `r-x` (read and execute) permission.

You can also use stricter permissions:

```text
chown root:root /userdata/other_folder
chmod 700 /userdata/other_folder
```

With this configuration, any operation on files other than those under `Network` returns `Permission denied`.

Of the two methods, the first is simpler and more straightforward, and is recommended.

> **Note:** After directory-restricted SFTP login is configured, the restricted user cannot log in through SSH because of `ForceCommand internal-sftp -d /Network`. This is expected behavior for this SFTP/SSH configuration, not an error.

### 2.3 FTP
This system uses the Buildroot filesystem and does not have `/etc/ftpusers`. On Ubuntu or Debian systems that do have this file, make sure it does not contain `root` or `forlinx`. The file is an FTP blacklist. Also make sure that `local_enable=YES` is enabled in `/etc/vsftpd.conf`.

The Buildroot system has no blacklist file, so only `/etc/vsftpd.conf` is used.

Enable `local_enable=YES` in this file to allow both `root` and regular users to log in through FTP.

```text
# Uncomment this to allow local users to log in.
local_enable=YES
```

#### 2.3.1 Allowing only root or only a regular user to log in
When `/etc/ftpusers` exists, any user listed in it is denied FTP login.

When that file does not exist, enable the whitelist configuration in `/etc/vsftpd.conf`. Unlike the blacklist, only users listed in the whitelist file can log in through FTP.

Add the following configuration to `/etc/vsftpd.conf`:

```text
userlist_enable=YES
userlist_deny=NO
userlist_file=/etc/vsftpd.user_list
```

Create `/etc/vsftpd.user_list`. To allow only `forlinx` to log in and deny `root`, add `forlinx` to the file:

```text
echo "forlinx" > /etc/vsftpd.user_list
```

![Regular-user FTP login test](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-configuring-multi-user-permissions-for-ssh-and-ftp-en/1774424638313_d0d6ae74_bd34_41f3_b726_841c529a9f1c.png)![root FTP login denied](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-configuring-multi-user-permissions-for-ssh-and-ftp-en/1774424640888_09c7a2a5_fc41_4acd_baec_e12d5e25eb2a.png)

To restrict `forlinx` and allow only `root`, change the contents of `/etc/vsftpd.user_list` to `root`.

If both users are added, both can log in.

> **Note:** If FTP login fails with error `500 OOPS` after the configuration above, the configuration file may contain spaces or Windows line-ending characters. Run `cat -v -E /etc/vsftpd.conf` and check whether a line ends with `\M`, a Windows character that prevents the directive from being recognized. Also check for a trailing `$` marker followed by spaces; directives cannot contain trailing spaces.

The fix is to delete the affected directive and retype it, or append it again with `echo`.

#### 2.3.2 Read/write and read-only permission control
The FTP configuration file `/etc/vsftpd.conf` contains the `write_enable` option. When it is set to `YES`, files can be written. When it is set to `NO`, files can only be read and downloaded.

```text
# Uncomment this to enable any form of FTP write command.
write_enable=NO
```

![FTP read-only test](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-configuring-multi-user-permissions-for-ssh-and-ftp-en/1774424679205_8a4764de_bd44_42ae_a214_2356f99618f3.png)![FTP write denied](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-configuring-multi-user-permissions-for-ssh-and-ftp-en/1774424681870_963adb7a_0135_45c5_9ca8_31224518c02b.png)

#### 2.3.3 Restricting a regular user to a specific directory
To restrict FTP users to a specific directory, use the `chroot` parameters.

The following configuration is required in `/etc/vsftpd.conf`:

```text
local_enable=YES
write_enable=YES
chroot_local_user=YES
local_root=/userdata/sftp/Network
```

![FTP chroot test](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-configuring-multi-user-permissions-for-ssh-and-ftp-en/1774424694734_b1a6fb95_0ef9_443f_b09e_3cd2f5207c8c.png)

After chroot is enabled, an FTP user sees only the restricted root directory. The `/` shown here is actually `/userdata/sftp/Network` on the system.

If both `root` and regular users were previously allowed to use FTP, `root` is also restricted after chroot is enabled.

To keep `root` unrestricted, add the following configuration:

```text
# You may specify an explicit list of local users to chroot() to their home
# directory. If chroot_local_user is YES, then this list becomes a list of
# users to NOT chroot().
# (Warning! chroot'ing can be very dangerous. If using chroot, make sure that
# the user does not have write access to the top level directory within the
# chroot)
chroot_local_user=YES
chroot_list_enable=YES
# (default follows)
chroot_list_file=/etc/vsftpd.chroot_list
```

Add `root` to `/etc/vsftpd.chroot_list` so that it can browse all directories and files on the system.

```text
# 1. Create a separate configuration file
mkdir -p /etc/vsftpd.chroot_list
# 2. Add root
echo "root" > /etc/vsftpd.chroot_list
```

Note that the global `local_root=/userdata/sftp/Network` setting configured earlier in `/etc/vsftpd.conf` would also put `root` directly into that restricted directory. To give `root` and `forlinx` separate initial directories, make `local_root` apply only to `forlinx`.

Edit `/etc/vsftpd.conf`:

```text
#local_root=/userdata/sftp/Network    ### Comment out the original global setting
user_config_dir=/etc/vsftpd_user_conf ### Enable per-user configuration files
```

After saving the file:

```text
# 1. Create the per-user configuration directory
mkdir -p /etc/vsftpd_user_conf
# 2. Create the dedicated configuration file for forlinx
echo "local_root=/userdata/sftp/Network" > /etc/vsftpd_user_conf/forlinx
```

Restart FTP:

```text
sh /etc/init.d/S70vsftpd restart
```

Log in with each user to test.

`forlinx`:

![forlinx FTP login result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-configuring-multi-user-permissions-for-ssh-and-ftp-en/1774424723730_10f21ac5_5cc4_46e9_99f1_c8ea43e931af.png)

`root`:

![root FTP login result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-configuring-multi-user-permissions-for-ssh-and-ftp-en/1774424731058_b52608a4_54ee_4251_864f_161a3864d80a.png)

The test succeeded.
