# FlBase22.04_Web User's Manual_V1.0

Document classification: □ Top secret □ Secret □ Internal information ■ Open    

## Copyright

The copyright of this manual belongs to Baoding Forlinx Embedded Technology Co., Ltd. Without the written permission of our company, no organizations or individuals have the right to copy, distribute, or reproduce any part of this manual in any form, and violators will be held legally responsible.

Forlinx adheres to copyrights of all graphics and texts used in all publications in original or license-free forms.  
The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives.

## 1. Web Management Interface Overview

### 1.1 Introduction to Using the Web Interface

The FCU1501 embedded control unit has a built-in Web management function. After logging in with a username and password, you can configure and view the wired network, Wi-Fi, cellular network, etc. in the Web interface. Compared with performing such operations via traditional command lines, using the Web for viewing and management provides more attractive visual effects and a more intuitive operation method.

### 1.2 Starting the Web Service
The web function is invoked in the system by adding the web.service service. Use the following command to view the service content:

```plain
root@FCU1501:~#  systemctl cat web
# /etc/systemd/system/web.service
[Unit]
Description=web-service startup
After=network.target

[Service]
Type=simple
ExecStart=/web/shell/up.sh
ExecStop=/web/shell/stop.sh
RemainAfterExit=yes
TimeoutStopSec=5s
User=root

[Install]
WantedBy=multi-user.target
```

up.sh starts the boa service and runs the start.sh script. Here, boa is the backend web service, and the default port number is 8081. If you need to change this port number, open /web/boa/boa.conf and modify the number in Port 8081.

The following environment variables are configured in `/etc/profile`:

export LD_LIBRARY_PATH=/web/lib

export PATH=/web/shell:$PATH

Do not modify this configuration. The PATH is configured so that the five scripts up.sh, start.sh, stop.sh, restart.sh, and status.sh in /web/shell can be called directly from the command line.

start.sh starts the web service.

stop.sh stops the web service.

restart.sh can restart the web service.

status.sh views the web service status.

## 2. How to Use the Web Interface
### 2.1 User Login
Before logging in, you need to set an accessible IP for the FCU1501 embedded control unit. After ensuring that the IP is accessible (for example, you can ping the IP), open a browser and enter the URL `http://IP:8081` and press Enter to access the web interface.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_0.png)

The login page has prompts for the initial account and initial password in the account and password hint boxes. Enter the username and password according to the prompts, then click the Login button.

Tip: Click "Remember Password" so that the username and password can be filled in automatically at the next login.

### 2.2 Login Status Persistence
When the page no longer requests backend interfaces, the backend maintains a valid login time of 20 minutes for the page.

After logging in, if you stay on a certain page for more than 20 minutes without any operation, the login may expire. Because the Home page and the Application Monitoring page periodically request backend interfaces, staying on these two pages without any operation will not cause the login to expire.

### 2.3 Home Page
By default, you enter the Home page after logging in. You can also click the Home menu on the left to enter the Home page.

The Home page displays the system operating status by area, including system information, resource consumption, wired network, wireless network, and CPU usage monitoring.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_1.png)

CPU usage is monitored in real time and displayed as a line graph.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_2.png)

The CPU usage and memory usage displayed on the Home page periodically request the backend and are updated. To view the latest information for the other data, you can click the refresh icon in the upper-right corner of the corresponding section, as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_3.png)

Click a tab to switch between open pages:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_4.png)

If there are too many tabs and it affects operation, you can click the three-dot button at the far right of the tab bar, then click "Close All Tabs" in the drop-down menu. After closing, you will return to the Home page.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_5.png)

### 2.4 User Permissions
#### 2.4.1 User Management
On the User Management page, you can add, edit, and delete users.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_6.png)

You can edit the username, password, name, and role.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_7.png)

The built-in account is at the bottom. It cannot be deleted, and its role cannot be modified, to prevent mis-operation from leaving no manageable account on the web interface.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_8.png)

**Note: The contents of the role drop-down list come from the Role Permissions management page. If you do not need to classify users in detail,  use the built-in account admin.**

#### 2.4.2 Role Permissions
If you need to classify users by permissions, you can enter the Role Permissions page, add several roles, and configure different page and button operation permissions for each role, as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_9.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_10.png)

The first level and second level correspond to the first-level and second-level menu names on the left, and the third level corresponds to the various operation buttons within the page. Among them, "View" represents the access permission to the page; it must be checked to access that page, otherwise accessing the page will automatically redirect to a no-permission page.

**Note: The super administrator role does not exist in the role list. This privileged user is not subject to permission control and has all operation permissions by default.**

### 2.5 Network

#### 2.5.1 Wired Network
The Wired Network page displays information such as the MAC address and IP of the network card. DNS is shared by all network cards (including Wi-Fi and mobile network). Setting the DNS of any network card will affect all network cards (saved in the /etc/resolv.conf file).

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_11.png)

Click the Settings button to configure the network:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_12.png)

There is no specified limit on DNS entries; one or two are recommended.

#### 2.5.2 Wireless Network
Click the "Display Settings" button to configure the Wi-Fi connection.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_13.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_14.png)

**Note: After the Auto Connect button is lit up (in color), the backend program will maintain the automatic Wi-Fi connection. When using Wi-Fi as the device's operating network, it is strongly recommended to enable the Auto Connect.**

After setting, click the Connect button to test whether the settings are correct. If the Auto Connect is set, the backend will perform the Wi-Fi connection after about 10 seconds. Therefore, after setting the Auto Connect and saving, click the Refresh button after about 10 seconds to see the connection status.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_15.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_16.png)

#### 2.5.3 Mobile Network
Configure the mobile network in the same way as the wireless network.

For ordinary IoT cards, there is no need to set a username and authentication method. Keep the APN at its default value cmnet and the authentication method at its default value 1. Similarly, setting auto-connect and saving will allow the backend program to maintain the mobile network connection.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_17.png)

Status after connection:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_18.png)

### 2.6 System Settings

#### 2.6.1 Application Monitoring
The Application Monitoring page shows whether the applications required by the web service are running normally, as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_19.png)

The several processes involved in the figure above have a brief introduction in the description column. Move the mouse over the description text to see detailed information.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_20.png)

#### 2.6.2 Application Upgrade
On the Application Upgrade page,  upload a zip archive that meets the requirements. The root directory of the archive must contain an update.sh shell script, and the script can perform the operations required for the upgrade. The application upgrade function is fairly general; in addition to allowing users to upgrade the Web management program, it can also upgrade all other applications. Note: It cannot be used for system image updates.

Usage instructions:

Write the following shell script in update.sh:

echo "OK" > /tmp/test_upgrade.txt

Then compress update.sh into a zip file:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_21.png)

On the page, click Select File:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_22.png)

Select update.zip and click the Open button:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_23.png)

Click the Start Upgrade button and you will see an upgrade success message:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_24.png)

Executing the cat command in the device's shell terminal will show the file content:

root@ok3506-buildroot:~# cat /tmp/test_upgrade.txt

OK

This confirms that `update.sh` ran successfully on the device.

**Note: Since the Web management interface has root privileges, the operations performed by update.sh must be safe and controllable, and must not damage system files.**

#### 2.6.3 System Time
On the web interface, you can conveniently set the system time, or configure the NTP time synchronization function (the device needs to be able to access the NTP server) so that the device can synchronize time periodically.

To synchronize the time manually, click "Sync Local Time to System". As shown in the figure below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_25.png)

If the device can access the Internet, or a standard NTP time server is deployed on the LAN, you can configure the NTP time synchronization function, as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_26.png)

**Note: Turn on the "Enable Service" option; otherwise, this configuration can only be used for manual "Sync Now" clicks, and the backend webservice process will not perform periodic time synchronization according to the execution frequency (hours).**

#### 2.6.4 System Settings
System Settings allows you to configure the platform name, device model, company name, and the daily restart time. If you do not need a daily restart, set the daily restart time to -1.

After changing a setting, click the Save button that appears next to the input field.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_27.png)

#### 2.6.5 Watchdog
The watchdog can be set to application feeding or kernel feeding. When application feeding is lit up, the appwatching process will feed the watchdog periodically. When appwatching exits abnormally, the system will automatically restart after reaching the timeout period (seconds).

If you need another application to feed the watchdog, you can disable application feeding here and manage it in the other application.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_28.png)

#### 2.6.6 SSH Terminal
Using the SSH terminal is similar to connecting to Linux with an SSH client. After clicking SSH Terminal, set the login method, username, password, or select a key in the pop-up window, then click the Connect button to log in to the Linux shell environment.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_29.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_30.png)

Running `top` produces the same output as in an SSH client:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_31.png)

#### 2.6.7 Application Logs
Application Logs allows you to view all files in the /web/bin/log directory. By default, this directory stores the logs of appwatching, applogging, and Wi-Fi connections.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_32.png)

#### 2.6.8 Operation Logs
Operation logs record the key operations performed by users through the web interface. Currently, operation logs are recorded only for login, user management, role permissions, and application monitoring.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_flbase22.04-en/1796103626125_33.png)

