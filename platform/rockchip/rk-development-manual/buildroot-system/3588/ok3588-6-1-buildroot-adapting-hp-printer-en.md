# OK3588 6.1 Buildroot Adapting an HP Printer

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/10/2026 | V1.0 | Initial release |

## Overview

Adding support for HP printers to the OK3588 6.1 SDK.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/10/2026 | V1.0 | Initial release |

## Software Libraries and Versions

HPLIP version: 3.23.12

CUPS version: 2.4.1

cups-filters version: 1.28.12

Ghostscript version: 9.55.0

Avahi version: 0.8

## Changes

```shell
diff --git a/buildroot/board/rockchip/rk3588/fs-overlay/etc/cups/cups-files.conf b/buildroot/board/rockchip/rk3588/fs-overlay/etc/cups/cups-files.conf
new file mode 100644
index 0000000..7d14545
--- /dev/null
+++ b/buildroot/board/rockchip/rk3588/fs-overlay/etc/cups/cups-files.conf
@@ -0,0 +1,84 @@
+#
+# File/directory/user/group configuration file for the CUPS scheduler.
+# See "man cups-files.conf" for a complete description of this file.
+#
+
+# List of events that are considered fatal errors for the scheduler...
+#FatalErrors config
+
+# Do we call fsync() after writing configuration or status files?
+#SyncOnClose No
+
+# Default user and group for filters/backends/helper programs; this cannot be
+# any user or group that resolves to ID 0 for security reasons...
+#User lp
+#Group lp
+
+# Administrator user group, used to match @SYSTEM in cupsd.conf policy rules...
+# This cannot contain the Group value for security reasons...
+#SystemGroup lpadmin sys root
+
+
+# User that is substituted for unauthenticated (remote) root accesses...
+#RemoteRoot remroot
+
+# Do we allow file: device URIs other than to /dev/null?
+FileDevice Yes
+
+# Permissions for configuration and log files...
+#ConfigFilePerm 0640
+#LogFilePerm 0644
+
+# Location of the file logging all access to the scheduler; may be the name
+# "syslog". If not an absolute path, the value of ServerRoot is used as the
+# root directory.  Also see the "AccessLogLevel" directive in cupsd.conf.
+AccessLog /var/log/cups/access_log
+
+# Location of cache files used by the scheduler...
+#CacheDir /var/cache/cups
+
+# Location of data files used by the scheduler...
+#DataDir /usr/share/cups
+
+# Location of the static web content served by the scheduler...
+#DocumentRoot /usr/share/cups/doc-root
+
+# Location of the file logging all messages produced by the scheduler and any
+# helper programs; may be the name "syslog". If not an absolute path, the value
+# of ServerRoot is used as the root directory.  Also see the "LogLevel"
+# directive in cupsd.conf.
+ErrorLog /var/log/cups/error_log
+
+# Location of the file logging all pages printed by the scheduler and any
+# helper programs; may be the name "syslog". If not an absolute path, the value
+# of ServerRoot is used as the root directory.  Also see the "PageLogFormat"
+# directive in cupsd.conf.
+PageLog /var/log/cups/page_log
+
+# Location of the file listing all of the local printers...
+#Printcap /etc/printcap
+
+# Format of the Printcap file...
+#PrintcapFormat bsd
+#PrintcapFormat plist
+#PrintcapFormat solaris
+
+# Location of all spool files...
+#RequestRoot /var/spool/cups
+
+# Location of helper programs...
+#ServerBin /usr/lib/cups
+
+# SSL/TLS keychain for the scheduler...
+#ServerKeychain ssl
+
+# Location of other configuration files...
+#ServerRoot /etc/cups
+
+# Location of scheduler state files...
+#StateDir /var/run/cups
+
+# Location of scheduler/helper temporary files. This directory is emptied on
+# scheduler startup and cannot be one of the standard (public) temporary
+# directory locations for security reasons...
+#TempDir /var/spool/cups/tmp
diff --git a/buildroot/board/rockchip/rk3588/fs-overlay/etc/cups/cupsd.conf b/buildroot/board/rockchip/rk3588/fs-overlay/etc/cups/cupsd.conf
new file mode 100644
index 0000000..e27b988
--- /dev/null
+++ b/buildroot/board/rockchip/rk3588/fs-overlay/etc/cups/cupsd.conf
@@ -0,0 +1,206 @@
+#
+# Configuration file for the CUPS scheduler.  See "man cupsd.conf" for a
+# complete description of this file.
+#
+
+# Log general information in error_log - change "warn" to "debug"
+# for troubleshooting...
+LogLevel debug
+PageLogFormat
+
+# Specifies the maximum size of the log files before they are rotated.  The value "0" disables log rotation.
+MaxLogSize 1m
+
+# Default error policy for printers
+ErrorPolicy stop-printer
+
+# Only listen for connections from the local machine.
+Listen localhost:631
+Listen /var/run/cups/cups.sock
+
+# Show shared printers on the local network.
+Browsing Yes
+BrowseLocalProtocols dnssd
+
+# Default authentication type, when authentication is required...
+DefaultAuthType Basic
+
+# Web interface setting...
+WebInterface Yes
+
+# Timeout after cupsd exits if idle (applied only if cupsd runs on-demand - with -l)
+IdleExitTimeout 60
+
+# Restrict access to the server...
+<Location />
+  Order allow,deny
+  Allow all
+</Location>
+
+# Restrict access to the admin pages...
+<Location /admin>
+  Order allow,deny
+  Allow all
+</Location>
+
+# Restrict access to configuration files...
+<Location /admin/conf>
+  AuthType Default
+  Require user @SYSTEM
+  Order allow,deny
+  Allow all
+</Location>
+
+# Restrict access to log files...
+<Location /admin/log>
+  AuthType Default
+  Require user @SYSTEM
+  Order allow,deny
+</Location>
+
+# Set the default printer/job policies...
+<Policy default>
+  # Job/subscription privacy...
+  JobPrivateAccess default
+  JobPrivateValues default
+  SubscriptionPrivateAccess default
+  SubscriptionPrivateValues default
+
+  # Job-related operations must be done by the owner or an administrator...
+  <Limit Create-Job Print-Job Print-URI Validate-Job>
+    Order deny,allow
+  </Limit>
+
+  <Limit Send-Document Send-URI Hold-Job Release-Job Restart-Job Purge-Jobs Set-Job-Attributes Create-Job-Subscription Renew-Subscription Cancel-Subscription Get-Notifications Reprocess-Job Cancel-Current-Job Suspend-Current-Job Resume-Job Cancel-My-Jobs Close-Job CUPS-Move-Job>
+    Require user @OWNER @SYSTEM
+    Order deny,allow
+  </Limit>
+
+  <Limit CUPS-Get-Document>
+    AuthType Default
+    Require user @OWNER @SYSTEM
+    Order deny,allow
+  </Limit>
+
+  # All administration operations require an administrator to authenticate...
+  <Limit CUPS-Add-Modify-Printer CUPS-Delete-Printer CUPS-Add-Modify-Class CUPS-Delete-Class CUPS-Set-Default CUPS-Get-Devices>
+    AuthType Default
+    Require user @SYSTEM
+    Order deny,allow
+  </Limit>
+
+  # All printer operations require a printer operator to authenticate...
+  <Limit Pause-Printer Resume-Printer Enable-Printer Disable-Printer Pause-Printer-After-Current-Job Hold-New-Jobs Release-Held-New-Jobs Deactivate-Printer Activate-Printer Restart-Printer Shutdown-Printer Startup-Printer Promote-Job Schedule-Job-After Cancel-Jobs CUPS-Accept-Jobs CUPS-Reject-Jobs>
+    AuthType Default
+    Require user @SYSTEM
+    Order deny,allow
+  </Limit>
+
+  # Only the owner or an administrator can cancel or authenticate a job...
+  <Limit Cancel-Job>
+    Require user @OWNER @SYSTEM
+    Order deny,allow
+  </Limit>
+
+  <Limit CUPS-Authenticate-Job>
+    AuthType Default
+    Require user @OWNER @SYSTEM
+    Order deny,allow
+  </Limit>
+
+  <Limit All>
+    Order deny,allow
+  </Limit>
+</Policy>
+
+# Set the authenticated printer/job policies...
+<Policy authenticated>
+  # Job/subscription privacy...
+  JobPrivateAccess default
+  JobPrivateValues default
+  SubscriptionPrivateAccess default
+  SubscriptionPrivateValues default
+
+  # Job-related operations must be done by the owner or an administrator...
+  <Limit Create-Job Print-Job Print-URI Validate-Job>
+    AuthType Default
+    Order deny,allow
+  </Limit>
+
+  <Limit Send-Document Send-URI Hold-Job Release-Job Restart-Job Purge-Jobs Set-Job-Attributes Create-Job-Subscription Renew-Subscription Cancel-Subscription Get-Notifications Reprocess-Job Cancel-Current-Job Suspend-Current-Job Resume-Job Cancel-My-Jobs Close-Job CUPS-Move-Job CUPS-Get-Document>
+    AuthType Default
+    Require user @OWNER @SYSTEM
+    Order deny,allow
+  </Limit>
+
+  # All administration operations require an administrator to authenticate...
+  <Limit CUPS-Add-Modify-Printer CUPS-Delete-Printer CUPS-Add-Modify-Class CUPS-Delete-Class CUPS-Set-Default>
+    AuthType Default
+    Require user @SYSTEM
+    Order deny,allow
+  </Limit>
+
+  # All printer operations require a printer operator to authenticate...
+  <Limit Pause-Printer Resume-Printer Enable-Printer Disable-Printer Pause-Printer-After-Current-Job Hold-New-Jobs Release-Held-New-Jobs Deactivate-Printer Activate-Printer Restart-Printer Shutdown-Printer Startup-Printer Promote-Job Schedule-Job-After Cancel-Jobs CUPS-Accept-Jobs CUPS-Reject-Jobs>
+    AuthType Default
+    Require user @SYSTEM
+    Order deny,allow
+  </Limit>
+
+  # Only the owner or an administrator can cancel or authenticate a job...
+  <Limit Cancel-Job CUPS-Authenticate-Job>
+    AuthType Default
+    Require user @OWNER @SYSTEM
+    Order deny,allow
+  </Limit>
+
+  <Limit All>
+    Order deny,allow
+  </Limit>
+</Policy>
+
+# Set the kerberized printer/job policies...
+<Policy kerberos>
+  # Job/subscription privacy...
+  JobPrivateAccess default
+  JobPrivateValues default
+  SubscriptionPrivateAccess default
+  SubscriptionPrivateValues default
+
+  # Job-related operations must be done by the owner or an administrator...
+  <Limit Create-Job Print-Job Print-URI Validate-Job>
+    AuthType Negotiate
+    Order deny,allow
+  </Limit>
+
+  <Limit Send-Document Send-URI Hold-Job Release-Job Restart-Job Purge-Jobs Set-Job-Attributes Create-Job-Subscription Renew-Subscription Cancel-Subscription Get-Notifications Reprocess-Job Cancel-Current-Job Suspend-Current-Job Resume-Job Cancel-My-Jobs Close-Job CUPS-Move-Job CUPS-Get-Document>
+    AuthType Negotiate
+    Require user @OWNER @SYSTEM
+    Order deny,allow
+  </Limit>
+
+  # All administration operations require an administrator to authenticate...
+  <Limit CUPS-Add-Modify-Printer CUPS-Delete-Printer CUPS-Add-Modify-Class CUPS-Delete-Class CUPS-Set-Default>
+    AuthType Default
+    Require user @SYSTEM
+    Order deny,allow
+  </Limit>
+
+  # All printer operations require a printer operator to authenticate...
+  <Limit Pause-Printer Resume-Printer Enable-Printer Disable-Printer Pause-Printer-After-Current-Job Hold-New-Jobs Release-Held-New-Jobs Deactivate-Printer Activate-Printer Restart-Printer Shutdown-Printer Startup-Printer Promote-Job Schedule-Job-After Cancel-Jobs CUPS-Accept-Jobs CUPS-Reject-Jobs>
+    AuthType Default
+    Require user @SYSTEM
+    Order deny,allow
+  </Limit>
+
+  # Only the owner or an administrator can cancel or authenticate a job...
+  <Limit Cancel-Job CUPS-Authenticate-Job>
+    AuthType Negotiate
+    Require user @OWNER @SYSTEM
+    Order deny,allow
+  </Limit>
+
+  <Limit All>
+    Order deny,allow
+  </Limit>
+</Policy>
diff --git a/buildroot/configs/rockchip_ok3588-c_defconfig b/buildroot/configs/rockchip_ok3588-c_defconfig
index 450c58b..e16ebe5 100644
--- a/buildroot/configs/rockchip_ok3588-c_defconfig
+++ b/buildroot/configs/rockchip_ok3588-c_defconfig
@@ -126,3 +126,16 @@ BR2_PACKAGE_PYTHON_NUMPY_ARCH_SUPPORTS=y
 BR2_PACKAGE_PYTHON_NUMPY=y
 BR2_PACKAGE_PYTHON_PIP=y
 BR2_PACKAGE_PYTHON_SETUPTOOLS=y
+
+# --- HP printer support (hplip + cups + cups-filters + ghostscript) ---
+BR2_TOOLCHAIN_BUILDROOT_CXX=y
+BR2_PACKAGE_CUPS=y
+BR2_PACKAGE_CUPS_FILTERS=y
+BR2_PACKAGE_HPLIP=y
+BR2_PACKAGE_GHOSTSCRIPT=y
+BR2_PACKAGE_AVAHI=y
+BR2_PACKAGE_AVAHI_DAEMON=y
+BR2_PACKAGE_DBUS=y
+BR2_PACKAGE_DBUS_PYTHON=y
+BR2_PACKAGE_HOST_PYTHON3=y
+BR2_PACKAGE_HOST_PYTHON3_SSL=y
diff --git a/buildroot/package/cups-filters/cups-filters.hash b/buildroot/package/cups-filters/cups-filters.hash
index 7fb3bad..50f7554 100644
--- a/buildroot/package/cups-filters/cups-filters.hash
+++ b/buildroot/package/cups-filters/cups-filters.hash
@@ -1,3 +1,3 @@
 # Locally computed:
-sha256  01a2acbd6bb78f09638047e4e9ce305d7e5ef4cb9ed6949672b5d901b7321dd4  cups-filters-1.28.17.tar.gz
+sha256  3265017d2369e1130e732090165d6b4e3c0838d7ca9aa60978b087bee12247ff  cups-filters-1.28.12.tar.gz
 sha256  38192ffdaca98b718f78b2d4abc38bb087f0bbcc9a16d212c98b903b985f900f  COPYING
diff --git a/buildroot/package/cups-filters/cups-filters.mk b/buildroot/package/cups-filters/cups-filters.mk
index dcfb2e9..f8ff42f 100644
--- a/buildroot/package/cups-filters/cups-filters.mk
+++ b/buildroot/package/cups-filters/cups-filters.mk
@@ -4,15 +4,12 @@
 #
 ################################################################################
 
-CUPS_FILTERS_VERSION = 1.28.17
-CUPS_FILTERS_SITE = https://github.com/OpenPrinting/cups-filters/releases/download/$(CUPS_FILTERS_VERSION)
+CUPS_FILTERS_VERSION = 1.28.12
+CUPS_FILTERS_SITE = http://openprinting.org/download/cups-filters
 CUPS_FILTERS_LICENSE = GPL-2.0, GPL-2.0+, GPL-3.0, GPL-3.0+, LGPL-2, LGPL-2.1+, MIT, BSD-4-Clause
 CUPS_FILTERS_LICENSE_FILES = COPYING
 CUPS_FILTERS_CPE_ID_VENDOR = linuxfoundation
 
-# 0001-beh-backend-Use-execv-instead-of-system-CVE-2023-24805.patch
-CUPS_FILTERS_IGNORE_CVES += CVE-2023-24805
-
 CUPS_FILTERS_DEPENDENCIES = cups libglib2 lcms2 qpdf fontconfig freetype jpeg
 
 CUPS_FILTERS_CONF_OPTS = \
@@ -76,13 +73,6 @@ else
 CUPS_FILTERS_CONF_OPTS += --disable-poppler
 endif
 
-ifeq ($(BR2_PACKAGE_LIBEXIF),y)
-CUPS_FILTERS_CONF_OPTS += --enable-exif
-CUPS_FILTERS_DEPENDENCIES += libexif
-else
-CUPS_FILTERS_CONF_OPTS += --disable-exif
-endif
-
 define CUPS_FILTERS_INSTALL_INIT_SYSV
 	$(INSTALL) -D -m 0755 package/cups-filters/S82cups-browsed \
 		$(TARGET_DIR)/etc/init.d/S82cups-browsed
diff --git a/buildroot/package/cups/Config.in b/buildroot/package/cups/Config.in
index 51cf10b..e23f069 100644
--- a/buildroot/package/cups/Config.in
+++ b/buildroot/package/cups/Config.in
@@ -9,7 +9,7 @@ config BR2_PACKAGE_CUPS
 	help
 	  The Common Unix Printing System
 
-	  https://openprinting.github.io/cups
+	  http://www.cups.org
 
 comment "cups needs a toolchain w/ C++, threads"
 	depends on !BR2_INSTALL_LIBSTDCPP || !BR2_TOOLCHAIN_HAS_THREADS
diff --git a/buildroot/package/cups/cups.hash b/buildroot/package/cups/cups.hash
index 2d7bbf1..8308b7b 100644
--- a/buildroot/package/cups/cups.hash
+++ b/buildroot/package/cups/cups.hash
@@ -1,4 +1,4 @@
 # Locally calculated:
-sha256  dd54228dd903526428ce7e37961afaed230ad310788141da75cebaa08362cf6c  cups-2.4.7-source.tar.gz
+sha256  c7339f75f8d4f2dec50c673341a45fc06b6885bb6d4366d6bf59a4e6c10ae178  cups-2.4.1-source.tar.gz
 sha256  cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30  LICENSE
-sha256  5320b6e3c252423e4153eb2dd63e57e3b630afb21139f44e43b02d85fe33e279  NOTICE
+sha256  7a7bd639e3a8457ae40b0dcfb74ea3cc6a8132b06c726142e993625d33eb6de5  NOTICE
diff --git a/buildroot/package/cups/cups.mk b/buildroot/package/cups/cups.mk
index a5098b5..298a6ed 100644
--- a/buildroot/package/cups/cups.mk
+++ b/buildroot/package/cups/cups.mk
@@ -4,12 +4,12 @@
 #
 ################################################################################
 
-CUPS_VERSION = 2.4.7
+CUPS_VERSION = 2.4.1
 CUPS_SOURCE = cups-$(CUPS_VERSION)-source.tar.gz
 CUPS_SITE = https://github.com/OpenPrinting/cups/releases/download/v$(CUPS_VERSION)
 CUPS_LICENSE = Apache-2.0 with GPL-2.0/LGPL-2.0 exception
 CUPS_LICENSE_FILES = LICENSE NOTICE
-CUPS_CPE_ID_VENDOR = openprinting
+CUPS_CPE_ID_VENDOR = cups
 CUPS_SELINUX_MODULES = cups
 CUPS_INSTALL_STAGING = YES
 
@@ -27,7 +27,6 @@ CUPS_CONF_OPTS = \
 	--with-cups-user=lp \
 	--with-cups-group=lp \
 	--with-system-groups="lpadmin sys root" \
-	--disable-libpaper \
 	--without-rcdir
 CUPS_CONFIG_SCRIPTS = cups-config
 CUPS_DEPENDENCIES = \
@@ -37,8 +36,10 @@ CUPS_DEPENDENCIES = \
 
 ifeq ($(BR2_PACKAGE_SYSTEMD),y)
 CUPS_CONF_OPTS += --with-systemd=/usr/lib/systemd/system \
-	--with-ondemand=systemd
+	--enable-systemd
 CUPS_DEPENDENCIES += systemd
+else
+CUPS_CONF_OPTS += --disable-systemd
 endif
 
 ifeq ($(BR2_PACKAGE_DBUS),y)
@@ -49,11 +50,8 @@ CUPS_CONF_OPTS += --disable-dbus
 endif
 
 ifeq ($(BR2_PACKAGE_GNUTLS),y)
-CUPS_CONF_OPTS += --with-tls=gnutls
+CUPS_CONF_OPTS += --with-tls=yes
 CUPS_DEPENDENCIES += gnutls
-else ifeq ($(BR2_PACKAGE_OPENSSL),y)
-CUPS_CONF_OPTS += --with-tls=openssl
-CUPS_DEPENDENCIES += openssl
 else
 CUPS_CONF_OPTS += --with-tls=no
 endif
@@ -65,11 +63,18 @@ else
 CUPS_CONF_OPTS += --disable-libusb
 endif
 
-ifeq ($(BR2_PACKAGE_AVAHI_LIBAVAHI_CLIENT),y)
+ifeq ($(BR2_PACKAGE_LIBPAPER),y)
+CUPS_CONF_OPTS += --enable-libpaper
+CUPS_DEPENDENCIES += libpaper
+else
+CUPS_CONF_OPTS += --disable-libpaper
+endif
+
+ifeq ($(BR2_PACKAGE_AVAHI),y)
 CUPS_DEPENDENCIES += avahi
-CUPS_CONF_OPTS += --with-dnssd=avahi
+CUPS_CONF_OPTS += --enable-avahi
 else
-CUPS_CONF_OPTS += --with-dnssd=no
+CUPS_CONF_OPTS += --disable-avahi
 endif
 
 ifeq ($(BR2_PACKAGE_HAS_UDEV),y)
diff --git a/buildroot/package/ghostscript/0001-Bug-704405-Fix-typo-in-non-forked-lcms2-code.patch b/buildroot/package/ghostscript/0001-Bug-704405-Fix-typo-in-non-forked-lcms2-code.patch
new file mode 100644
index 0000000..bb1227f
--- /dev/null
+++ b/buildroot/package/ghostscript/0001-Bug-704405-Fix-typo-in-non-forked-lcms2-code.patch
@@ -0,0 +1,28 @@
+From 830afae5454dea3bff903869d82022306890a96c Mon Sep 17 00:00:00 2001
+From: Robin Watts <Robin.Watts@artifex.com>
+Date: Fri, 1 Oct 2021 12:44:44 +0100
+Subject: [PATCH] Bug 704405: Fix typo in non-forked lcms2 code.
+
+[Retrieved from:
+https://git.ghostscript.com/?p=ghostpdl.git;a=commit;h=830afae5454dea3bff903869d82022306890a96c]
+Signed-off-by: Fabrice Fontaine <fontaine.fabrice@gmail.com>
+---
+ base/gsicc_lcms2.c | 2 +-
+ 1 file changed, 1 insertion(+), 1 deletion(-)
+
+diff --git a/base/gsicc_lcms2.c b/base/gsicc_lcms2.c
+index ccf1d7051..9badb6dee 100644
+--- a/base/gsicc_lcms2.c
++++ b/base/gsicc_lcms2.c
+@@ -462,7 +462,7 @@ int
+ gscms_transform_color(gx_device *dev, gsicc_link_t *icclink, void *inputcolor,
+                              void *outputcolor, int num_bytes)
+ {
+-    return gscms_transformm_color_const(dev, icclink, inputcolor, outputcolor, num_bytes);
++    return gscms_transform_color_const(dev, icclink, inputcolor, outputcolor, num_bytes);
+ }
+ 
+ int
+-- 
+2.25.1
+
diff --git a/buildroot/package/ghostscript/0001-Fix-build-without-BUILD_PDF.patch b/buildroot/package/ghostscript/0001-Fix-build-without-BUILD_PDF.patch
deleted file mode 100644
index af69cd3..0000000
--- a/buildroot/package/ghostscript/0001-Fix-build-without-BUILD_PDF.patch
+++ /dev/null
@@ -1,34 +0,0 @@
-From 088f3cd6e58cff5fa51e072d1829f7691a5f6681 Mon Sep 17 00:00:00 2001
-From: Fabrice Fontaine <fontaine.fabrice@gmail.com>
-Date: Wed, 20 Sep 2023 13:44:28 +0100
-Subject: [PATCH] Fix build without BUILD_PDF
-
-The PDFSetParams PostScript extension operator was missing a stub function definition
-when the PDF interpreter is not built in.
-
- Author:    Fabrice Fontaine <fontaine.fabrice@gmail.com>
-Upstream: https://git.ghostscript.com/?p=ghostpdl.git;a=commit;h=088f3cd6e58cff5fa51e072d1829f7691a5f6681
-Signed-off-by: Fabrice Fontaine <fontaine.fabrice@gmail.com>
----
- psi/zpdfops.c | 5 +++++
- 1 file changed, 5 insertions(+)
-
-diff --git a/psi/zpdfops.c b/psi/zpdfops.c
-index e7e0a42ee..271687a18 100644
---- a/psi/zpdfops.c
-+++ b/psi/zpdfops.c
-@@ -1507,6 +1507,11 @@ static int zPDFdrawannots(i_ctx_t *i_ctx_p)
-     return_error(gs_error_undefined);
- }
- 
-+static int zPDFSetParams(i_ctx_t *i_ctx_p)
-+{
-+    return_error(gs_error_undefined);
-+}
-+
- static int zPDFInit(i_ctx_t *i_ctx_p)
- {
-     return_error(gs_error_undefined);
--- 
-2.34.1
-
diff --git a/buildroot/package/ghostscript/0002-Fix-build-without-BUILD_PDF.patch b/buildroot/package/ghostscript/0002-Fix-build-without-BUILD_PDF.patch
new file mode 100644
index 0000000..af69cd3
--- /dev/null
+++ b/buildroot/package/ghostscript/0002-Fix-build-without-BUILD_PDF.patch
@@ -0,0 +1,34 @@
+From 088f3cd6e58cff5fa51e072d1829f7691a5f6681 Mon Sep 17 00:00:00 2001
+From: Fabrice Fontaine <fontaine.fabrice@gmail.com>
+Date: Wed, 20 Sep 2023 13:44:28 +0100
+Subject: [PATCH] Fix build without BUILD_PDF
+
+The PDFSetParams PostScript extension operator was missing a stub function definition
+when the PDF interpreter is not built in.
+
+ Author:    Fabrice Fontaine <fontaine.fabrice@gmail.com>
+Upstream: https://git.ghostscript.com/?p=ghostpdl.git;a=commit;h=088f3cd6e58cff5fa51e072d1829f7691a5f6681
+Signed-off-by: Fabrice Fontaine <fontaine.fabrice@gmail.com>
+---
+ psi/zpdfops.c | 5 +++++
+ 1 file changed, 5 insertions(+)
+
+diff --git a/psi/zpdfops.c b/psi/zpdfops.c
+index e7e0a42ee..271687a18 100644
+--- a/psi/zpdfops.c
++++ b/psi/zpdfops.c
+@@ -1507,6 +1507,11 @@ static int zPDFdrawannots(i_ctx_t *i_ctx_p)
+     return_error(gs_error_undefined);
+ }
+ 
++static int zPDFSetParams(i_ctx_t *i_ctx_p)
++{
++    return_error(gs_error_undefined);
++}
++
+ static int zPDFInit(i_ctx_t *i_ctx_p)
+ {
+     return_error(gs_error_undefined);
+-- 
+2.34.1
+
diff --git a/buildroot/package/ghostscript/ghostscript.hash b/buildroot/package/ghostscript/ghostscript.hash
index 849f6c6..95305a5 100644
--- a/buildroot/package/ghostscript/ghostscript.hash
+++ b/buildroot/package/ghostscript/ghostscript.hash
@@ -1,5 +1,5 @@
-# From https://github.com/ArtifexSoftware/ghostpdl-downloads/releases/download/gs10021/SHA512SUMS
-sha512  ee0f754c1bd8a18428ad14eaa3ead80ff8b96275af5012e7a8384f1f10490da056eec9ae3cc791a7a13a24e16e54df5bccdd109c7d53a14534bbd7360a300b11  ghostscript-10.02.1.tar.xz
+# From https://github.com/ArtifexSoftware/ghostpdl-downloads/releases/download/gs9550/SHA512SUMS
+sha512  3646b7981dced443559ba97c74c08463139e86a5479661e4dcd217c51e3f8e766da9cf4d7889a98ba3c079a17e9e5b452cc765b633e0720deab2337e77efdd09  ghostscript-9.55.0.tar.gz
 
 # Hash for license file:
 sha256  8ce064f423b7c24a011b6ebf9431b8bf9861a5255e47c84bfb23fc526d030a8b  LICENSE
diff --git a/buildroot/package/ghostscript/ghostscript.mk b/buildroot/package/ghostscript/ghostscript.mk
index da23ebb..02cb35f 100644
--- a/buildroot/package/ghostscript/ghostscript.mk
+++ b/buildroot/package/ghostscript/ghostscript.mk
@@ -4,8 +4,7 @@
 #
 ################################################################################
 
-GHOSTSCRIPT_VERSION = 10.02.1
-GHOSTSCRIPT_SOURCE = ghostscript-$(GHOSTSCRIPT_VERSION).tar.xz
+GHOSTSCRIPT_VERSION = 9.55.0
 GHOSTSCRIPT_SITE = https://github.com/ArtifexSoftware/ghostpdl-downloads/releases/download/gs$(subst .,,$(GHOSTSCRIPT_VERSION))
 GHOSTSCRIPT_LICENSE = AGPL-3.0
 GHOSTSCRIPT_LICENSE_FILES = LICENSE
@@ -44,6 +43,7 @@ GHOSTSCRIPT_CONF_OPTS = \
 	--enable-freetype \
 	--disable-gtk \
 	--without-libpaper \
+	--without-pdf \
 	--with-system-libtiff
 
 ifeq ($(BR2_PACKAGE_JBIG2DEC),y)
@@ -67,15 +67,6 @@ else
 GHOSTSCRIPT_CONF_OPTS += --disable-openjpeg
 endif
 
-ifeq ($(BR2_PACKAGE_OPENJPEG)$(BR2_PACKAGE_JBIG2DEC),yy)
-# Dependencies already handle on per-package basis above,
-# but duplicated here for consistency.
-GHOSTSCRIPT_DEPENDENCIES += openjpeg jbig2dec
-GHOSTSCRIPT_CONF_OPTS += --with-pdf
-else
-GHOSTSCRIPT_CONF_OPTS += --without-pdf
-endif
-
 ifeq ($(BR2_PACKAGE_CUPS),y)
 GHOSTSCRIPT_DEPENDENCIES += cups
 GHOSTSCRIPT_CONF_OPTS += \
diff --git a/buildroot/package/hplip/0006-build-remove-hardcoded-avahi-header-paths.patch b/buildroot/package/hplip/0006-build-remove-hardcoded-avahi-header-paths.patch
new file mode 100644
index 0000000..f53e8c0
--- /dev/null
+++ b/buildroot/package/hplip/0006-build-remove-hardcoded-avahi-header-paths.patch
@@ -0,0 +1,23 @@
+Subject: [PATCH] build: remove hardcoded avahi header paths
+
+The avahi headers are found through the default sysroot include path
+(<avahi-client/client.h> etc. are prefixed with their subdirectory).
+The hardcoded -I/usr/include/avahi-* flags point at the host system
+and make the cross-compiler reject the build with:
+
+  aarch64-buildroot-linux-gnu-gcc: ERROR: unsafe header/library path
+  used in cross-compilation: '-I/usr/include/avahi-client'
+
+Signed-off-by: dukai <dukai@forlinx>
+---
+ Makefile.am | 2 +-
+ 1 file changed, 1 insertion(+), 1 deletion(-)
+
+--- a/Makefile.am
++++ b/Makefile.am
+@@ -90,4 +90,4 @@ libhpdiscovery_la_SOURCES = protocol/discovery/avahiDiscovery.c protocol/discovery/avahiDiscovery.h
+ libhpdiscovery_la_SOURCES = protocol/discovery/avahiDiscovery.c protocol/discovery/avahiDiscovery.h
+-libhpdiscovery_la_CFLAGS  = -DCONFDIR=\"$(hplip_confdir)\" -I/usr/include/avahi-client -I/usr/include/avahi-core -I/usr/include/avahi-common $(DBUS_CFLAGS)
++libhpdiscovery_la_CFLAGS  = -DCONFDIR=\"$(hplip_confdir)\" $(DBUS_CFLAGS)
+ libhpdiscovery_la_LDFLAGS = -version-info 0:1:0 -L$(libdir)
+ libhpdiscovery_la_LIBADD  = -l$(SNMPLIB) -lcrypto -lavahi-client -lavahi-core -lavahi-common $(DBUS_LIBS)
diff --git a/buildroot/package/hplip/0007-build-remove-hardcoded-libdir-from-libhpdiscovery.patch b/buildroot/package/hplip/0007-build-remove-hardcoded-libdir-from-libhpdiscovery.patch
new file mode 100644
index 0000000..a633e86
--- /dev/null
+++ b/buildroot/package/hplip/0007-build-remove-hardcoded-libdir-from-libhpdiscovery.patch
@@ -0,0 +1,19 @@
+Subject: [PATCH] build: remove hardcoded -L libdir from libhpdiscovery
+
+The -L$(libdir) expands to -L/usr/lib when cross-compiling, which the
+cross-compiler rejects as an unsafe library path (and libtool turns it
+into a -rpath /usr/lib as well). The libraries linked into
+libhpdiscovery are all resolved from the sysroot and don't need it.
+
+Signed-off-by: dukai <dukai@forlinx>
+---
+ Makefile.am | 2 +-
+ 1 file changed, 1 insertion(+), 1 deletion(-)
+
+--- a/Makefile.am
++++ b/Makefile.am
+@@ -91,3 +91,3 @@ libhpdiscovery_la_CFLAGS  = -DCONFDIR=\"$(hplip_confdir)\" $(DBUS_CFLAGS)
+ libhpdiscovery_la_CFLAGS  = -DCONFDIR=\"$(hplip_confdir)\" $(DBUS_CFLAGS)
+-libhpdiscovery_la_LDFLAGS = -version-info 0:1:0 -L$(libdir)
++libhpdiscovery_la_LDFLAGS = -version-info 0:1:0
+ libhpdiscovery_la_LIBADD  = -l$(SNMPLIB) -lcrypto -lavahi-client -lavahi-core -lavahi-common $(DBUS_LIBS)
diff --git a/buildroot/package/hplip/0008-createPPD-generate-wildcard-ppd-list.patch b/buildroot/package/hplip/0008-createPPD-generate-wildcard-ppd-list.patch
new file mode 100644
index 0000000..1bd98ef
--- /dev/null
+++ b/buildroot/package/hplip/0008-createPPD-generate-wildcard-ppd-list.patch
@@ -0,0 +1,50 @@
+Subject: [PATCH] createPPD.sh: don't regenerate class_cups_drv.inc
+
+The class-driver branch of createPPD.sh regenerates class_cups_drv.inc
+during configure, overwriting the wildcard form produced by the 0005
+patch with an explicit list. This re-introduces duplicate PPD entries
+(wildcard + explicit list) and, under parallel make, races with the
+Makefile regeneration, causing:
+
+  install: will not overwrite just-created '.../hp-XXX.ppd.gz'
+
+Since 0005 already leaves class_cups_drv.inc in the correct wildcard
+form, simply stop regenerating it here.
+
+Signed-off-by: dukai <dukai@forlinx>
+---
+ createPPD.sh | 11 +++++------
+ 1 file changed, 5 insertions(+), 6 deletions(-)
+
+--- a/createPPD.sh
++++ b/createPPD.sh
+@@ -67,17 +67,17 @@
+ 	#	gzip -c "$i" > "$i.gz"
+ 	#done
+ 
+-	cat > class_cups_drv.inc <<EOF
+-class_cups_ppd_printers = \\
+-EOF
+-	for i in ppd/classppd/hpcups/*.ppd.gz; do
+-		echo "   $i \\" >>class_cups_drv.inc 
+-	done
+-        for i in ppd/classppd/ps/*.ppd.gz; do
+-                echo "   $i \\" >>class_cups_drv.inc
+-        done
+-	sed -i -e "s|$i .$|$i|" class_cups_drv.inc
+-        echo "cups_drv = prnt/drv/hpcups.drv" >> class_cups_drv.inc
++#	cat > class_cups_drv.inc <<EOF
++#class_cups_ppd_printers = \\
++#EOF
++#	for i in ppd/classppd/hpcups/*.ppd.gz; do
++#		echo "   $i \\" >>class_cups_drv.inc 
++#	done
++#        for i in ppd/classppd/ps/*.ppd.gz; do
++#                echo "   $i \\" >>class_cups_drv.inc
++#        done
++#	sed -i -e "s|$i .$|$i|" class_cups_drv.inc
++#        echo "cups_drv = prnt/drv/hpcups.drv" >> class_cups_drv.inc
+         #exit 0
+ else # discrete drivers
+ install -d ppd/hpcups
+
diff --git a/buildroot/package/hplip/0009-build-use-pkg-config-flags-for-hpmudext-libusb.patch b/buildroot/package/hplip/0009-build-use-pkg-config-flags-for-hpmudext-libusb.patch
new file mode 100644
index 0000000..bc68d0f
--- /dev/null
+++ b/buildroot/package/hplip/0009-build-use-pkg-config-flags-for-hpmudext-libusb.patch
@@ -0,0 +1,22 @@
+Subject: [PATCH] build: use pkg-config flags for hpmudext libusb include
+
+The hpmudext Python extension still hardcodes -I/usr/include/libusb-1.0,
+which the cross-compiler rejects as an unsafe header path. Use
+$(LIBUSB_CFLAGS) from pkg-config instead, matching the libhpmud fix.
+
+Signed-off-by: dukai <dukai@forlinx>
+---
+ Makefile.am | 2 +-
+ 1 file changed, 1 insertion(+), 1 deletion(-)
+
+--- a/Makefile.am
++++ b/Makefile.am
+@@ -365,7 +365,7 @@
+ endif
+ 
+ if !LIBUSB01_BUILD
+-hpmudext_la_CFLAGS +=-I/usr/include/libusb-1.0 
++hpmudext_la_CFLAGS += $(LIBUSB_CFLAGS)
+ endif
+ endif #!HPLIP_CLASS_DRIVER
+ # ui (qt3)
diff --git a/buildroot/package/hplip/0010-createPPD-guard-gzip-loop-against-unmatched-glob.patch b/buildroot/package/hplip/0010-createPPD-guard-gzip-loop-against-unmatched-glob.patch
new file mode 100644
index 0000000..07ef998
--- /dev/null
+++ b/buildroot/package/hplip/0010-createPPD-guard-gzip-loop-against-unmatched-glob.patch
@@ -0,0 +1,34 @@
+Subject: [PATCH] createPPD.sh: guard gzip loop against unmatched glob
+
+Modern CUPS ppdc already emits .ppd.gz files, so the .ppd glob does
+not match and $i stays the literal "*.ppd". gzip then creates a
+zero-byte file literally named "*.ppd.gz", which later pollutes the
+cups_drv.inc file list with a duplicate wildcard entry and makes
+"install" fail with "will not overwrite just-created".
+
+Guard each gzip with a file-existence check so the loop is skipped
+when no uncompressed .ppd files are present.
+
+Signed-off-by: dukai <dukai@forlinx>
+---
+ createPPD.sh | 2 ++
+ 1 file changed, 2 insertions(+)
+
+--- a/createPPD.sh
++++ b/createPPD.sh
+@@ -83,6 +83,7 @@
+ install -d ppd/hpcups
+ ppdc -d ppd/hpcups prnt/drv/hpcups.drv
+ for i in ppd/hpcups/*.ppd; do
++      [ -e "$i" ] || continue
+       gzip -c "$i" > "$i.gz"
+ done
+ 
+@@ -90,6 +91,7 @@
+ ppdc -d ppd/hpijs prnt/drv/hpijs.drv
+ echo "gzip ppd files..."
+ for i in ppd/hpijs/*.ppd; do
++      [ -e "$i" ] || continue
+       gzip -c "$i" > "$i.gz"
+ done
+ echo "building foomatic_drv.inc..."
diff --git a/buildroot/package/hplip/hplip.mk b/buildroot/package/hplip/hplip.mk
index fc37dc5..3ba67a4 100644
--- a/buildroot/package/hplip/hplip.mk
+++ b/buildroot/package/hplip/hplip.mk
@@ -24,7 +24,7 @@ HPLIP_CONF_OPTS = \
 	--disable-scan-build \
 	--disable-gui-build \
 	--disable-doc-build \
-	--disable-network-build \
+	--enable-network-build \
 	--enable-hpcups-install \
 	--disable-hpijs-install \
 	--enable-cups-ppd-install \
@@ -33,8 +33,7 @@ HPLIP_CONF_OPTS = \
 	--disable-foomatic-drv-install \
 	--disable-foomatic-rip-hplip-install \
 	--enable-new-hpcups \
-	--enable-lite-build \
-	--enable-class-driver
+	--disable-class-driver
 
 # build system does not support cups-config
 HPLIP_CONF_ENV = LIBS=`$(STAGING_DIR)/usr/bin/cups-config --libs`

```

## Test Method

Scan for and add a printer — USB:

```shell
root@OK3588-C-buildroot:~# hp-probe -b usb
warning: hp-probe should not be run as root/superuser.

HP Linux Imaging and Printing System (ver. 3.19.12)
Printer Discovery Utility ver. 4.1

Copyright (c) 2001-18 HP Development Company, LP
This software comes with ABSOLUTELY NO WARRANTY.
This is free software, and you are welcome to distribute it
under certain conditions. See COPYING file for more details.


--------------------
| DEVICE DISCOVERY |
--------------------

  Device URI                                                Model
  --------------------------------------------------------  ------------------------------
  hp:/usb/HP_ColorLaserJet_MFP_M282-M285?serial=VNBKN772V1  HP ColorLaserJet MFP M282-M285

Found 1 printer(s) on the 'usb' bus.


Done.
root@OK3588-C-buildroot:~#
root@OK3588-C-buildroot:~# hp-setup -i -a -x -t print -d 'hp:/usb/HP_ColorLaserJet_MFP_M282-M285?serial=VNBKN772V1'

HP Linux Imaging and Printing System (ver. 3.19.12)
Printer/Fax Setup Utility ver. 9.0

Copyright (c) 2001-18 HP Development Company, LP
This software comes with ABSOLUTELY NO WARRANTY.
This is free software, and you are welcome to distribute it
under certain conditions. See COPYING file for more details.


Setting up device: hp:/usb/HP_ColorLaserJet_MFP_M282-M285?serial=VNBKN772V1



---------------------
| PRINT QUEUE SETUP |
---------------------

Using queue name: HP_ColorLaserJet_MFP_M282-M285_2
Locating PPD file... Please wait.

Found PPD file: lsb/usr/HP/hp-color_laserjet_m282-m285-ps.ppd.gz
Description:

Adding print queue to CUPS:
Device URI: hp:/usb/HP_ColorLaserJet_MFP_M282-M285?serial=VNBKN772V1
Queue name: HP_ColorLaserJet_MFP_M282-M285_2
PPD file: lsb/usr/HP/hp-color_laserjet_m282-m285-ps.ppd.gz
Location:
Information: HP ColorLaserJet MFP M282-M285 Device (Automatically setup by HPLIP)


---------------------
| PRINTER TEST PAGE |
---------------------


Done.
```

Ethernet:

```shell
root@OK3588-C-buildroot:~# hp-probe -b net
warning: hp-probe should not be run as root/superuser.

HP Linux Imaging and Printing System (ver. 3.19.12)
Printer Discovery Utility ver. 4.1

Copyright (c) 2001-18 HP Development Company, LP
This software comes with ABSOLUTELY NO WARRANTY.
This is free software, and you are welcome to distribute it
under certain conditions. See COPYING file for more details.


--------------------
| DEVICE DISCOVERY |
--------------------

Probing network for printers. Please wait, this will take approx. 10 seconds...

  Device URI                                             Model                           Name
  -----------------------------------------------------  ------------------------------  ---------
  hp:/net/HP_ColorLaserJet_MFP_M282-M285?ip=10.10.12.29  HP_ColorLaserJet_MFP_M282-M285  NPI01868B

Found 1 printer(s) on the 'net' bus.


Done.
root@OK3588-C-buildroot:~#
root@OK3588-C-buildroot:~# hp-setup -i -a -x -t print -d 'hp:/net/HP_ColorLaserJet_MFP_M282-M285?ip=10.10.12.29'

HP Linux Imaging and Printing System (ver. 3.19.12)
Printer/Fax Setup Utility ver. 9.0

Copyright (c) 2001-18 HP Development Company, LP
This software comes with ABSOLUTELY NO WARRANTY.
This is free software, and you are welcome to distribute it
under certain conditions. See COPYING file for more details.


Setting up device: hp:/net/HP_ColorLaserJet_MFP_M282-M285?ip=10.10.12.29



---------------------
| PRINT QUEUE SETUP |
---------------------

Using queue name: HP_ColorLaserJet_MFP_M282-M285_3
Locating PPD file... Please wait.

Found PPD file: lsb/usr/HP/hp-color_laserjet_m282-m285-ps.ppd.gz
Description:

Adding print queue to CUPS:
Device URI: hp:/net/HP_ColorLaserJet_MFP_M282-M285?ip=10.10.12.29
Queue name: HP_ColorLaserJet_MFP_M282-M285_3
PPD file: lsb/usr/HP/hp-color_laserjet_m282-m285-ps.ppd.gz
Location:
Information: HP ColorLaserJet MFP M282-M285 Device (Automatically setup by HPLIP)


---------------------
| PRINTER TEST PAGE |
---------------------


Done.
```

Set the default printer:

```shell
root@OK3588-C-buildroot:~# lpoptions -d HP_ColorLaserJet_MFP_M282-M285
```

Query the default printer:

```shell
root@OK3588-C-buildroot:~# lpstat -d

system default destination: HP_ColorLaserJet_MFP_M282-M285
```

Print:

```shell
root@OK3588-C-buildroot:~# lp test.pdf
```
