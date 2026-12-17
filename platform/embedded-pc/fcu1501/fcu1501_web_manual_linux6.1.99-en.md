# Linux6.1.99_Web User's Manual_V1.0

Document classification: □ Top secret □ Secret □ Internal information ■ Open    

## Copyright

The copyright of this manual belongs to Baoding Forlinx Embedded Technology Co., Ltd. Without the written permission of our company, no organizations or individuals have the right to copy, distribute, or reproduce any part of this manual in any form, and violators will be held legally responsible.

Forlinx adheres to copyrights of all graphics and texts used in all publications in original or license-free forms.  
The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives.

## 1. Web Management Interface Overview
### 1.1 Introduction to the Web Interface
The FCU1501 embedded control unit has a built-in Web management function. After logging in with a username and password, you can configure and view the wired network, Wi-Fi, cellular network, and so on through the Web interface. Compared with performing such operations via traditional command lines, using the Web for viewing and management provides more attractive visuals and a more intuitive way of operation.

### 1.2 Starting the Web Service
The Web service is not started by default in the factory system. If you want to use the Web service, you can configure it in the following way:

Configure the following command in an auto-start service (for example, /userdata/autorun.sh):

/web/shell/up.sh

up.sh starts the boa service and runs the start.sh script. Here, boa is the backend Web service, and its default port number is 8081. If you need to change this port number, open /web/boa/boa.conf and modify the number in Port 8081.

The following environment variables are configured in `/etc/profile`:

export LD_LIBRARY_PATH=/web/lib

export PATH=/web/shell:$PATH

Do not modify this configuration. The PATH is configured so that the five scripts up.sh, start.sh, stop.sh, restart.sh, and status.sh in /web/shell can be called directly from commands.

start.sh starts the Web service.

stop.sh stops the Web service.

restart.sh restarts the Web service.

status.sh checks the Web service status.

## 2. How to Use the FCU1501 Web Interface
### 2.1 User Login
Before logging in, you need to set an accessible IP address for the FCU1501 embedded control unit. Once you have confirmed that the IP is accessible (for example, you can ping the IP), open a browser and enter the URL `http://IP:8081` and press Enter to access the web interface.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img01.png)

The account and password prompt boxes on the login page show the initial account and initial password. Enter the username and password as prompted, then click the Login button.

Tip: Click Remember Password to have the username and password filled in automatically the next time you log in.

### 2.2 Login Status Persistence
When the page no longer requests backend APIs, the backend keeps the login valid for the page for 20 minutes.

After logging in, if you stay on a page for more than 20 minutes without performing any operation, the login may expire. Because the Home page and the Application Monitoring page periodically request backend APIs, staying on these two pages without any operation will not cause the login to expire.

### 2.3 Home Page
By default, logging in takes you to the Home page. You can also click the Home menu on the left to enter the Home page.

The Home page displays the system operating status by section, including system information, resource consumption, wired network, wireless network, and CPU usage monitoring.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img02.png)

CPU usage is monitored in real time and displayed as a line graph.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img03.png)

The CPU usage and memory usage shown on the Home page are updated through periodic requests to the backend. To view the latest information for the remaining data, click the refresh icon in the upper-right corner of the corresponding section, as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img04.png)

Click a tab to switch between open pages:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img05.png)

If there are too many tabs and they interfere with operation, click the three-dot button at the far right of the tab bar, and then click "Close All Tabs" in the drop-down menu. After closing them, you will return to the Home page.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img06.png)

### 2.4 User Permissions
#### 2.4.1 User Management
On the User Management page, you can add, edit, and delete users.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img07.png)

You can edit the username, password, name, and role.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img08.png)

The built-in accounts are at the bottom. They cannot be deleted, and their roles cannot be modified, so as to prevent accidental operations from leaving no manageable account on the web interface.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img09.png)

**Note:** **The contents of the role drop-down list come from the Role Permissions page. If you do not need to classify users in detail,  use the built-in account admin**.

#### 2.4.2 Role Permissions
If you need to divide users by permissions, go to the Role Permissions page, add several roles, and configure different page and button operation permissions for each role, as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img10.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img11.png)

The first and second levels correspond to the names of the first-level and second-level menus on the left, and the third level corresponds to the individual operation buttons within a page. Among them, "View" represents the access permission for a page; only when it is checked can the page be accessed, otherwise accessing the page will automatically redirect to a no-permission page.

**Note:** **The super administrator role does not exist in the role list. Users with this permission are not subject to permission control and have all operation permissions by default.**

### 2.5 Network
#### 2.5.1 Wired Network
The Wired Network page displays information such as the MAC address and IP of the network card. DNS is shared by all network cards (including Wi-Fi and cellular networks); setting the DNS of any network card will affect all network cards (it is saved in the /etc/resolv.conf file).

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img12.png)

Click the Settings button to configure the network:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img13.png)

There is no specified limit on DNS entries; one or two are recommended.

#### 2.5.2 Wireless Network
![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img14.png)

Click the "Show Settings" button to configure the Wi-Fi connection.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img15.png)

**Note:** **Once the Auto Connect button is lit (in color), the backend program will maintain the automatic Wi-Fi connection function. When using Wi-Fi as the device's operating network, it is strongly recommended to enable Auto Connect.**

After setting, click the Connect button to test whether the settings are correct. If Auto Connect is enabled, the backend will make a Wi-Fi connection after about 10 seconds. Therefore, after enabling Auto Connect and saving, you can also see the connection status by clicking the Refresh button about 10 seconds later.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img16.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img17.png)

#### 2.5.3 Cellular Network
Configure the cellular network in the same way as the wireless network.

For a standard IoT SIM card, there is no need to set a username or authentication method; just keep the APN at its default value cmnet and the authentication method at its default value 1. Likewise, setting Auto Connect and saving lets the backend program maintain the cellular network connection.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img18.png)

Status after connection:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img19.png)

### 2.6 System Settings
#### 2.6.1 Application Monitoring
The Application Monitoring page shows whether the applications required by the Web service are running normally, as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img20.png)

The processes involved in the figure above are briefly introduced in the description column. Move the mouse over the description text to see detailed information.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img21.png)

#### 2.6.2 Application Upgrade
On the Application Upgrade page,  upload a zip archive that meets the requirements. The root directory of the archive must contain an update.sh shell script, and the script only needs to perform the operations required for the upgrade. The Application Upgrade function is fairly general-purpose: in addition to allowing users to upgrade the Web management program, it can also upgrade all other applications. Note: It cannot be used for system image updates.

Usage instructions:

Write the following shell script in update.sh:

echo "OK" > /tmp/test_upgrade.txt

Then compress update.sh into a zip file:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img22.png)

On the page, click Select File:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img23.png)

Select update.zip and click the Open button:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img24.png)

Click the Start Upgrade button and you will see an upgrade success message:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img25.png)

Running the cat command in the device's shell terminal will display the file content:

root@:~# cat /tmp/test_upgrade.txt

OK

This indicates that update.sh was executed correctly on the Linux side.

**Note:** **Since the Web management interface has root permissions, the operations performed by update.sh must be kept safe and controllable, and must not damage system files.**

#### 2.6.3 System Time
On the web interface, you can conveniently set the system time, or configure the NTP time synchronization function (the device needs to be able to access an NTP server) so that the device can synchronize time periodically.

To synchronize the time manually, click "Sync Local Time to System", as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img26.png)

If the device can access the Internet, or a standard NTP time server is deployed on the LAN, you can configure the NTP time synchronization function, as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img27.png)

**Note:** **Turn on the Enable Service option; otherwise, this configuration can only be used to manually click Sync Now, and the backend webservice process will not perform time synchronization periodically according to the execution frequency (hours).**

#### 2.6.4 System Settings
System Settings allows you to configure the platform name, device model, company name, and the daily restart time. If you do not need a daily restart, set the daily restart time to -1.

After changing a setting, click the Save button that appears next to the input field.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img28.png)

#### 2.6.5 Watchdog
The watchdog can be set to application feeding or kernel feeding. When application feeding is lit, the appwatching process will feed the watchdog periodically. When appwatching exits abnormally, the system will automatically restart after the timeout period (seconds) is reached.

If you need another application to feed the watchdog, you can disable application feeding here and manage it in the other application.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img29.png)

#### 2.6.6 SSH Terminal
Using the SSH terminal is similar to connecting to Linux with an SSH client. After clicking SSH Terminal, set the login method, username, and password in the pop-up window, or select a key, and then click the Connect button to log in to the Linux shell environment.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img30.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img31.png)

Running `top` produces the same output as in an SSH client:

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img32.png)

#### 2.6.7 Application Logs
Application Logs lets you view all files in the /web/bin/log directory, which by default stores the logs of appwatching, applogging, and Wi-Fi connections.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img33.png)

#### 2.6.8 Operation Logs
Operation Logs record the key operations performed by users through the Web interface. At present, operation logs are recorded only for login, user management, role permissions, and application monitoring.

![Image](https://assets.forlinx.net/docs_assets/images/platform/embedded-pc/fcu1501/fcu1501_web_manual_linux6.1.99-en/img34.png)



