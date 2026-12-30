# OK536x-C RISC-V Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK536x-C platforms running Linux 5.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## Release Version: V1.0.0

Date: 27/05/2025

## System Architecture

FreeRTOS is loaded by default on the T536 RISC-V core. FreeRTOS is an open-source real-time operating system with the following core features:

- **Preemptive scheduling**: tasks are scheduled by priority; higher-priority tasks can preempt lower-priority ones to ensure real-time responsiveness.

- **Configurability**: functional modules can be selectively kept or removed to optimize resource usage.

- **Small footprint**: compact code size, suitable for resource-constrained embedded devices.

- **Multitasking**: provides task creation, management, and scheduling, supporting concurrent execution of multiple tasks.

- **Rich kernel objects**: includes semaphores, queues, mutexes, etc., for task synchronization and communication.

- **Multiple memory management strategies**: supports heap allocation, static allocation, and other methods to meet different project needs.

## Kernel Initialization

### start_kernel

The function `void start_kernel(void)` is the earliest executing function that can be found. It initializes the RISC-V core and the FreeRTOS system, starts a task `void cpu0_app_entry(void *)`, and finally starts the FreeRTOS scheduler to run FreeRTOS.

```text
void start_kernel(void)
{
    portBASE_TYPE ret;
    #ifdef CONFIG_COMPONENTS_STACK_PROTECTOR
    //void stack_protector_init(void);
    //stack_protector_init();
    #endif

// initialize Dcache, Icache, etc.
extern void hardware_config(void);
hardware_config();

// empty function with no effect
systeminit();

// not executed
#ifdef CONFIG_COMPONENTS_CERTIFICATION_60730
extern int aw_startup_check_entry(void);
#if 0
extern void aw_check_set_test_break_point(unsigned char value);
aw_check_set_test_break_point(1);
#endif
aw_startup_check_entry();
#endif

/* Init heap */
heap_init();

#ifdef CONFIG_COMPONENTS_PM
pm_devops_init();
pm_syscore_init();
#endif

// related to multi-core processing (Open Asymmetric Multi-Processing)
#ifdef CONFIG_AMP_SHARE_IRQ
openamp_share_irq_early_init();
#endif

/* Init hardware devices */
prvSetupHardware();

// register multi_console
// the exact purpose of multi_console is not known yet
#ifdef CONFIG_MULTI_CONSOLE
extern int multiple_console_early_init(void);
multiple_console_early_init();
#endif

// print startup information
/* Setup kernel components */
print_banner();

// set standard input/output
setbuf(stdout, 0);
setbuf(stdin, 0);
setvbuf(stdin, NULL, _IONBF, 0);

#ifdef CONFIG_COMPONENT_CPLUSPLUS
/* It should be called after the stdout is ready, otherwise the std: cout can't work  */
int cplusplus_system_init(void);
cplusplus_system_init();
#endif

#ifdef CONFIG_ARCH_HAVE_ICACHE
hal_icache_init();
printf("init Icache
");
#endif

#ifdef CONFIG_ARCH_HAVE_DCACHE
hal_dcache_init();
printf("init Dcache
");
#endif

#ifdef CONFIG_DRIVERS_HWSPINLOCK
hal_hwspinlock_init();
#endif

#ifdef CONFIG_DRIVERS_WATCHDOG
hal_watchdog_init();
#endif

#ifdef CONFIG_DRIVERS_MSGBOX
hal_msgbox_init();
#endif

start_kernel_flag = 0;

#ifdef CONFIG_COMPONENTS_AMP_HW_WATCHDOG
extern int amp_hw_wdog_init(void);
amp_hw_wdog_init();
#endif

#ifdef CONFIG_COMPONENTS_AMP_TIMESTAMP
extern int amp_timestamp_init(void);
amp_timestamp_init();
#endif

// add the cpu0_app_entry task to the FreeRTOS task pool
extern void cpu0_app_entry(void *);
ret = xTaskCreate(cpu0_app_entry, "init-thread-0", 1024, NULL, 31, NULL);
if (ret != pdPASS)
{
printf("Error creating task, status was %d
", ret);
while (1);
}

// start the FreeRTOS scheduler
vTaskStartScheduler();

}
```

### cpu0_app_entry

`cpu0_app_entry` mainly performs the following tasks:

- Starts the OpenAMP initialization thread `openamp_init_thread`;

- Starts the FreeRTOS command line `vCommandConsoleStart(0x1000, HAL_THREAD_PRIORITY_CLI, NULL)`.

```text
void cpu0_app_entry(void *param)
{
	(void)param;

#ifdef CONFIG_COMPONENTS_PM
pm_init(1, NULL);
#endif

#ifdef CONFIG_COMPONENTS_OPENAMP
void *thread;
thread = hal_thread_create(openamp_init_thread, NULL,
"amp_init", 8 * 1024, HAL_THREAD_PRIORITY_SYS);
if (thread != NULL)
hal_thread_start(thread);
#endif

#ifdef CONFIG_COMPONENT_CLI
vCommandConsoleStart(0x1000, HAL_THREAD_PRIORITY_CLI, NULL);
#endif

#ifdef CONFIG_COMMAND_AUTO_START_MEMTESTER
void *autotest_thread;
autotest_thread = hal_thread_create(auto_memtester_thread, NULL,
"auto_memtester", 8 * 1024, HAL_THREAD_PRIORITY_SYS);

if (autotest_thread != NULL)
hal_thread_start(autotest_thread);
#endif

vTaskDelete(NULL);
}
```

### vCommandConsoleStart

The function `vCommandConsoleStart` initializes the Command Line Interface (CLI) and starts the corresponding task `prvUARTCommandConsoleTask`. The serial port used by the CLI is determined by `CONFIG_CLI_UART_PORT`.

```text
void vCommandConsoleStart( uint16_t usStackSize, portBASE_TYPE uxPriority, void * console)
{
#if !defined(CONFIG_DISABLE_ALL_UART_LOG)
	/* A UART is used for printf() output and CLI input and output.  Note there
	is no mutual exclusion on the UART, but the demo as it stands does not
	require mutual exclusion. */
    TaskHandle_t cli_task = NULL;

prvConfigureUART(console);

vRegisterSampleCLICommands();
portBASE_TYPE ret;
/* Create that task that handles the console itself. */
ret = xTaskCreate(prvUARTCommandConsoleTask,	/* The task that implements the command console. */
"CLI", /* Text name assigned to the task.  This is just to assist debugging.  The kernel does not use this name itself. */
usStackSize, /* The size of the stack allocated to the task. */
NULL, /* The parameter is not used, so NULL is passed. */
uxPriority, /* The priority allocated to the task. */
&cli_task);						/* A handle is not required, so just pass NULL. */
if (ret != pdPASS) {
printf("Error creating console task, status was %d
", (int)ret);
}

#ifdef CONFIG_COMPONENTS_MULTI_CONSOLE
cli_task_set_console(cli_task, console);
#endif
#endif
}
```

## RISC-V Boot Log

This consists of two parts: lines with timestamps are printed by the RISC-V core and FreeRTOS, while lines without timestamps are printed by the CLI.

```text
▒[5.800]
[5.800] *******************************************
[5.802] ** Welcome to T536_E907 FreeRTOS V1.6.0    **
[5.803] ** Copyright (C) 2019-2021 AllwinnerTech **
[5.805] **                                       **
[5.809] **      starting riscv FreeRTOS          **
[5.814] *******************************************
[5.819]
[5.819]Date: Feb 13 2025, Time: 17: 50: 53
[5.823]init Icache
[5.825]init Dcache
[5.826]AMP timestamp device 0 probe success, count_freq: 24000000Hz
[5.832]amp_hw_wdog_feed_thread enter, feed_interval: 100ms, feed_interval_tick: 100
[5.840]AMP hardware watchdog's new timeout: 2s
[5.844]Begin to feed AMP hardware watchdog!
[5.848]pm_client_init end!!!

FreeRTOS command server.
Type Help to view a list of registered commands.

>[5.858][RV] [AMP_INFO][openamp_platform_init: 168]rproc0 init
[5.864][RV] [AMP_INFO][rproc_common_mmap: 128]remoteproc mmap pa: 0x60050db0, da: 0xffffffff, size = 0xc8
[5.874][RV] [AMP_INFO][rproc_common_mmap: 199]map pa(0x60050db0) to va(0x60050db0)
[5.882][RV] [AMP_INFO][rproc_common_mmap: 128]remoteproc mmap pa: 0x42400000, da: 0x42400000, size = 0x40000
[5.892][RV] [AMP_INFO][rproc_common_mmap: 199]map pa(0x42400000) to va(0x42400000)
[5.900][RV] [AMP_INFO][rproc_common_mmap: 128]remoteproc mmap pa: 0xffffffff, da: 0x42440000, size = 0x1406
[5.911][RV] [AMP_INFO][rproc_common_mmap: 199]map pa(0x42440000) to va(0x42440000)
[5.919][RV] [AMP_INFO][rproc_common_mmap: 128]remoteproc mmap pa: 0xffffffff, da: 0x42442000, size = 0x1406
[5.929][RV] [AMP_INFO][rproc_common_mmap: 199]map pa(0x42442000) to va(0x42442000)
[5.937][RV] [AMP_INFO][openamp_sunxi_create_rpmsg_vdev: 365]Wait connected to remote master
[5.946][RV] [AMP_INFO][openamp_sunxi_create_rpmsg_vdev: 371]Connecte to remote master Successed
[5.955][RV] [AMP_INFO][openamp_platform_init: 219]rproc0 init done
[5.961][RV] [AMP_INFO][openamp_platform_init: 168]rproc0 init
[5.968][RV] [AMP_INFO][openamp_platform_init: 178]rproc0 already init.
[5.975][RV] [AMP_INFO][openamp_ept_open: 388]Waiting for ept('sunxi,rpmsg_ctrl') ready
uart>[5.984][RV] [AMP_INFO][openamp_ept_open: 393]ept('sunxi,rpmsg_ctrl') ready! src: 0x400, dst: 0x400
[5.993]rpmsg ctrldev: Start Running...
[5.997][RPBUF_INFO][rpbuf_init_service: 154]Waiting for rpbuf ept('rpbuf-service') ready.
[6.005][RV] [AMP_INFO][openamp_platform_init: 168]rproc0 init
[6.011][RV] [AMP_INFO][openamp_platform_init: 178]rproc0 already init.
[6.018][RV] [AMP_INFO][openamp_ept_open: 388]Waiting for ept('sunxi,rpmsg_heartbeat') ready
[6.047][RPBUF_INFO][rpbuf_init_service: 160]rpbuf ept('rpbuf-service') ready! src: 0x401, dst: 0x401

cpu0>

cpu0>
```

## Starting Your Own Application

To run your own application directly after the RISC-V core starts without invoking it through the CLI, add it in `start_kernel` or `cpu0_app_entry`. The following uses starting a GPIO control application as an example to show how to write a simple GPIO application and add it to the FreeRTOS task pool.

### GPIO Application

Write a simple test function in the GPIO application. Note that the return value and parameters must match the example; otherwise FreeRTOS cannot create the task correctly.

```text
void hjl_test_gpio_output(void *param)
{
    gpio_pin_t pin;
    gpio_data_t data;

hal_gpio_pinmux_set_function(239, GPIO_MUXSEL_OUT);
hal_gpio_set_pull(239, GPIO_PULL_UP);
hal_gpio_set_direction(239, GPIO_DIRECTION_OUTPUT);
hal_gpio_set_data(239, 0);

while (1) {
hal_gpio_set_data(239, 0);
hal_sleep(2);
hal_gpio_set_data(239, 1);
hal_sleep(2);
}
}
```

### Adding to the Task Pool

Here we add it directly at the end of `start_kernel`. Since our test application does not involve multi-core communication or AMP, this works. However, if multi-core communication, AMP, or RPMSG is involved, add it at the end of `cpu0_app_entry` instead.

```text
void start_kernel(void)
{

......

extern void cpu0_app_entry(void *);
ret = xTaskCreate(cpu0_app_entry, "init-thread-0", 1024, NULL, 31, NULL);
if (ret != pdPASS)
{
printf("Error creating task, status was %d
", ret);
while (1);
}

// added custom test application
extern void hjl_test_gpio_output(void *);
ret = xTaskCreate(hjl_test_gpio_output, "gpio_app", 1024, NULL, 31, NULL);
if (ret != pdPASS)
{
printf("Error creating task hjl_test_gpio_output, status was %d
", ret);
while (1);
}

vTaskStartScheduler();

}
```

### Testing

After modifying, perform a full build and flash to the system, then start the RISC-V core as described in the manual. The LEDC starts blinking, indicating the application launched successfully.
