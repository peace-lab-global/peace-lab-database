---
doc_type: weread-highlights-reviews
bookId: "22653147"
title: Linux KVM虚拟化架构实战指南
reviewCount: 0
noteCount: 15
author: 何坤源
cover: https://wfqqreader-1252317822.image.myqcloud.com/cover/147/22653147/t6_22653147.jpg
readingStatus: "2"
progress: 20%
readingTime: 0小时17分钟
readingDate: 2021-09-10
isbn: 9787115392817
lastReadDate: 2021-09-15

---
# 元数据
> [!abstract] Linux KVM虚拟化架构实战指南
> - ![ Linux KVM虚拟化架构实战指南|200](https://wfqqreader-1252317822.image.myqcloud.com/cover/147/22653147/t6_22653147.jpg)
> - 书名： Linux KVM虚拟化架构实战指南
> - 作者： 何坤源
> - 简介： 《LinuxKVM虚拟化架构实战指南》以红帽RHEV虚拟化架构为基础，分为11章，介绍如何使用开源KVM系统构建企业虚拟化应用平台。《LinuxKVM虚拟化架构实战指南》以实战为主，理论为辅助。通过搭建真实物理环境，讲解了如何在企业环境中快速部署红帽RHEV虚拟化架构，通过大量实例的介绍，迅速提高读者的动手能力和技术水平。《LinuxKVM虚拟化架构实战指南》语言通俗易懂，可操作性强，适用于LinuxKVM虚拟化架构管理人员，并可作为RHCVA（红帽认证虚拟化管理员）考试的参考资料。
> - 出版时间： 2015-07-01 00:00:00
> - ISBN： 9787115392817
> - 分类： 计算机-计算机综合
> - 出版社： 人民邮电出版社
> - PC地址：https://weread.qq.com/web/reader/034323c07159a8db03419e7

# 高亮划线
## 自序

> 📌 [RHEV虚拟化架构很多的功能还不完善，和成熟的VMware vSphere虚拟化架构比起来还有很多不足之处，但作为企业级虚拟化平台基本的功能还是具备的。](<weread://bestbookmark?bookId=22653147&chapterUid=4&rangeStart=844&rangeEnd=920>)
> ⏱ 2021-09-15 21:39:10 ^22653147-4-844-920

## 第1章 KVM虚拟化概述

> 📌 [Kernel-based Virtual Machine（基于内核的虚拟机）是开源的系统虚拟化模块，从Linux 2.6.20内核之后集成在Linux的各个主要发行版本中。它使用Linux自身的调度器进行管理，所以相对于XEN，其核心源码很少，KVM目前在开源系统中大规模使用](<weread://bestbookmark?bookId=22653147&chapterUid=6&rangeStart=449&rangeEnd=587>)
> ⏱ 2021-09-15 21:51:44 ^22653147-6-449-587

### 1.1 XEN虚拟化介绍

> 📌 [XEN虚拟化技术是英国剑桥大学计算机实验室开发的一个虚拟化开源项目，XEN可以在一套物理硬件上安全地执行多个虚拟机，它和操作平台结合得极为密切，占用的资源最少。编写本书时，稳定版本为XEN 4.0。XEN以高性能、占用资源少著称，赢得了IBM、AMD、HP、Red Hat和Novell等众多世界级软硬件厂商的高度认可和大力支持，已被国内外众多企事业用户用来搭建高性能的虚拟化平台。](<weread://bestbookmark?bookId=22653147&chapterUid=7&rangeStart=440&rangeEnd=660>)
> ⏱ 2021-09-15 22:35:57 ^22653147-7-440-660


> 📌 [XEN虚拟机可以在不停止的情况下，在多个物理主机之间实时迁移。在操作过程中，虚拟机在没有停止工作的情况下，内存被反复地复制到目标机器。虚拟机在最终目的地开始执行之前，会有一次60～300毫秒的非常短暂的暂停，以执行最终的同步化，给人无缝迁移的感觉。](<weread://bestbookmark?bookId=22653147&chapterUid=7&rangeStart=1019&rangeEnd=1143>)
> ⏱ 2021-09-15 22:32:01 ^22653147-7-1019-1143


> 📌 [XEN是一个基于X86架构、发展最快、性能最稳定、占用资源最少的开源虚拟化技术](<weread://bestbookmark?bookId=22653147&chapterUid=7&rangeStart=1312&rangeEnd=1351>)
> ⏱ 2021-09-15 22:32:30 ^22653147-7-1312-1351


> 📌 [XEN构建于开源的虚拟机管理程序之上，结合使用半虚拟化和硬件协助的虚拟化。](<weread://bestbookmark?bookId=22653147&chapterUid=7&rangeStart=2513&rangeEnd=2550>)
> ⏱ 2021-09-15 22:33:50 ^22653147-7-2513-2550


> 📌 [XEN会占用相对较大的空间，且依赖于0号虚拟机中的Linux。](<weread://bestbookmark?bookId=22653147&chapterUid=7&rangeStart=3025&rangeEnd=3056>)
> ⏱ 2021-09-15 22:34:28 ^22653147-7-3025-3056


> 📌 [任何具有高I/O速率的操作或任何会吞噬资源的操作都会使XEN陷入困境，使其他虚拟机缺乏资源。](<weread://bestbookmark?bookId=22653147&chapterUid=7&rangeStart=3152&rangeEnd=3198>)
> ⏱ 2021-09-15 22:34:43 ^22653147-7-3152-3198


> 📌 [XEN缺少802.1Q虚拟局域网（VLAN）中继，出于安全考虑，它没有提供目录服务集成、基于角色的访问控制、安全日志记录和审计或管理操作。](<weread://bestbookmark?bookId=22653147&chapterUid=7&rangeStart=3227&rangeEnd=3296>)
> ⏱ 2021-09-15 22:34:55 ^22653147-7-3227-3296


> 📌 [XEN目前最大的困难在于Linux内核社区的抵制，导致XEN相关的内核改动一直不能顺利进入内核源代码，从而无法及时得到内核最新开发成果的支持。](<weread://bestbookmark?bookId=22653147&chapterUid=7&rangeStart=3325&rangeEnd=3396>)
> ⏱ 2021-09-15 22:35:19 ^22653147-7-3325-3396

### 1.2 KVM虚拟化介绍

> 📌 [Kernel-based Virtual Machine（基于内核的虚拟机）最初是由以色列的一个创业公司Qumranet开发的，作为他们的VDI产品的虚拟机。](<weread://bestbookmark?bookId=22653147&chapterUid=8&rangeStart=441&rangeEnd=520>)
> ⏱ 2021-09-15 22:36:13 ^22653147-8-441-520


> 📌 [为简化开发，KVM的开发人员并没有选择从底层开始新写一个Hypervisor，而是选择了基于Linux kernel，通过加载新的模块使Linux Kernel本身变成一个Hypervisor。](<weread://bestbookmark?bookId=22653147&chapterUid=8&rangeStart=628&rangeEnd=725>)
> ⏱ 2021-09-15 22:36:40 ^22653147-8-628-725


> 📌 [Red Hat Enterprise Linux 6的发布，RedHat公司完全放弃了以开源XEN为虚拟化平台的思路，开始支持KVM作为hypervisor。](<weread://bestbookmark?bookId=22653147&chapterUid=8&rangeStart=2000&rangeEnd=2079>)
> ⏱ 2021-09-15 22:42:00 ^22653147-8-2000-2079


> 📌 [Canonical公司的Ubuntu服务器操作系统是第一个提供全功能的KVM虚拟化栈的主要Linux发行版。](<weread://bestbookmark?bookId=22653147&chapterUid=8&rangeStart=2163&rangeEnd=2217>)
> ⏱ 2021-09-15 22:42:32 ^22653147-8-2163-2217


> 📌 [对于用户来说，可选择的主流虚拟化产品也越加清晰：RedHat KVM、VMware vSphere、Citrix Xen和微软的Hyper-V。](<weread://bestbookmark?bookId=22653147&chapterUid=8&rangeStart=2423&rangeEnd=2495>)
> ⏱ 2021-09-15 22:43:08 ^22653147-8-2423-2495


# 读书笔记

# 本书评论
