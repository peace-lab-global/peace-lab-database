---
doc_type: weread-highlights-reviews
bookId: "24229708"
title: KVM实战：原理、进阶与性能调优
reviewCount: 0
noteCount: 155
author: 任永杰 程舟
cover: https://wfqqreader-1252317822.image.myqcloud.com/cover/708/24229708/t6_24229708.jpg
readingStatus: "2"
progress: 20%
readingTime: 5小时26分钟
readingDate: 1970-01-01
isbn: 9787111619819
lastReadDate: 2021-10-01

---
# 元数据
> [!abstract] KVM实战：原理、进阶与性能调优
> - ![ KVM实战：原理、进阶与性能调优|200](https://wfqqreader-1252317822.image.myqcloud.com/cover/708/24229708/t6_24229708.jpg)
> - 书名： KVM实战：原理、进阶与性能调优
> - 作者： 任永杰 程舟
> - 简介： 这是一部兼具实战性、系统性又不乏深度的KVM虚拟化技术指南，既能让新人快速掌握KVM的基础知识，又能满足有经验的读者进阶学习的需求。本书两位作者来自于阿里云和Intel，在云计算和KVM方面有深入的研究，他们将自己的经验倾囊相授，带你全面了解KVM的各种技术细节。本书在逻辑上分为三大部分：第一部分 基础篇（第1~5章）以云计算、虚拟化的概念开篇，首先，详细介绍了KVM的原理和基础架构，以及KVM生产环境的构建；然后，详细讲解了libvirt、virsh、virt-manager等KVM主流管理工具，以及包括CPU、内存、存储、网络、图形界面等在内的各种核心基础功能。这部分内容将帮助读者打下扎实的KVM虚拟化技术基础。第二部分 进阶篇（第6~9章）从设备管理、内存管理、动态迁移、嵌套虚拟化、安全、CPU指令性能优化等几个特定的相对高阶的知识点详细展开。相信通过这部分内容的系统学习，读者可以对半虚拟化驱动、设备直接分配、设备热插拔、大页内存、NUMA、嵌套虚拟化、安全特性、CPU新指令集等一系列热门及高阶的名词和技术都会有比较深入的理解，并能培养起可以真正动手实践的能力。第三部分 性能测试与调优篇（第10章）从CPU、内存、网络、磁盘等各个方面来介绍性能评估工具与测试参考结果，同时介绍了CPU新指令（如AVX2等）、THP、KSM、NUMA等对性能的影响。读者可以根据本篇介绍的方法来对云服务器做性能评估，也可以对自己搭建的虚拟化环境做性能调优。
> - 出版时间： 2019-02-01 00:00:00
> - ISBN： 9787111619819
> - 分类： 计算机-计算机综合
> - 出版社： 机械工业出版社
> - PC地址：https://weread.qq.com/web/reader/c4332b907171b74cc437986

# 高亮划线
## 前言

> 📌 [专门针对KVM的qemu-kvm代码树已经废弃（被合并到了主流QEMU中）](<weread://bestbookmark?bookId=24229708&chapterUid=3&rangeStart=1119&rangeEnd=1156>)
> ⏱ 2021-09-15 22:50:32 ^24229708-3-1119-1156

#### 1.1 云计算概述

> 📌 [以CPU为例，图1-1和图1-2摘选了从2000年到2017年上市的Intel桌面CPU的参数（主频、核数、LLC[插图]、制造工艺），从中可以大概看到CPU处理能力的飞速提升。它的另一面也就意味着，个人单独拥有一台计算机，从资源利用效率角度来看，被大大闲置了的。](<weread://bestbookmark?bookId=24229708&chapterUid=6&rangeStart=1062&rangeEnd=1354>)
> ⏱ 2021-09-15 22:59:37 ^24229708-6-1062-1354


> 📌 [正式的云计算的产品始发于2006年，那年8月，亚马逊（Amazon）发布了“弹性计算云”（Elastic Compute Cloud）。](<weread://bestbookmark?bookId=24229708&chapterUid=6&rangeStart=1941&rangeEnd=2009>)
> ⏱ 2021-09-15 23:00:32 ^24229708-6-1941-2009


> 📌 [2008年10月，微软宣布了名为Azure的云计算产品，并在2010年2月正式发布Windows Azure[插图]](<weread://bestbookmark?bookId=24229708&chapterUid=6&rangeStart=2009&rangeEnd=2063>)
> ⏱ 2021-09-15 23:00:43 ^24229708-6-2009-2169


> 📌 [Google也从2008年开始进入云计算时代，那年4月，其发布了Google App Engine Beta，](<weread://bestbookmark?bookId=24229708&chapterUid=6&rangeStart=2170&rangeEnd=2225>)
> ⏱ 2021-09-15 23:00:47 ^24229708-6-2170-2225


> 📌 [2010年7月，NASA和Rackspace共同发布了著名的开源项目Openstack。](<weread://bestbookmark?bookId=24229708&chapterUid=6&rangeStart=2303&rangeEnd=2347>)
> ⏱ 2021-09-15 23:00:24 ^24229708-6-2303-2347


> 📌 [云计算是推动IT转向以业务为中心模式的一次重大变革。它着眼于运营效率、竞争力和快速响应等实际成果。](<weread://bestbookmark?bookId=24229708&chapterUid=6&rangeStart=3458&rangeEnd=3507>)
> ⏱ 2021-09-15 23:05:59 ^24229708-6-3458-3507


> 📌 [这种全新的模式将以前的信息孤岛转化为灵活高效的资源池和具备自我管理能力的虚拟基础架构，从而以更低的成本和以服务的形式提供给用户](<weread://bestbookmark?bookId=24229708&chapterUid=6&rangeStart=3547&rangeEnd=3610>)
> ⏱ 2021-09-15 23:06:17 ^24229708-6-3547-3610

#### 1.2 虚拟化技术

> 📌 [维基百科关于虚拟化的定义是：“In computing，virtualization refers to the act of creating a virtual(rather than actual)version of something，including virtual computer hardware platforms，storage devices，and computer network resources。”](<weread://bestbookmark?bookId=24229708&chapterUid=7&rangeStart=472&rangeEnd=689>)
> ⏱ 2021-09-15 23:07:02 ^24229708-7-472-689


> 📌 [最纯粹的软件虚拟化实现当属QEMU](<weread://bestbookmark?bookId=24229708&chapterUid=7&rangeStart=1939&rangeEnd=1956>)
> ⏱ 2021-09-17 12:27:09 ^24229708-7-1939-1956


> 📌 [让客户机意识到自己是运行在虚拟化环境里，并做相应修改以配合VMM，这就是半虚拟化（Para-Virtualization）](<weread://bestbookmark?bookId=24229708&chapterUid=7&rangeStart=3732&rangeEnd=3793>)
> ⏱ 2021-09-17 16:54:04 ^24229708-7-3732-3793


> 📌 [本质上，准虚拟化弱化了对虚拟机特殊指令的被动截获要求，将其转化成客户机操作系统的主动通知。但是，准虚拟化需要修改客户机操作系统的源代码来实现主动通知。](<weread://bestbookmark?bookId=24229708&chapterUid=7&rangeStart=3869&rangeEnd=3944>)
> ⏱ 2021-09-17 16:54:42 ^24229708-7-3869-3944


> 📌 [典型的半虚拟化技术就是virtio，使用virtio需要在宿主机/VMM和客户机里都相应地装上驱动。](<weread://bestbookmark?bookId=24229708&chapterUid=7&rangeStart=3945&rangeEnd=3995>)
> ⏱ 2021-09-17 16:54:51 ^24229708-7-3945-3995


> 📌 [与半虚拟化相反的，全虚拟化（Full Virtualization）坚持第一个理想化目标：客户机的操作系统完全不需要改动。](<weread://bestbookmark?bookId=24229708&chapterUid=7&rangeStart=4086&rangeEnd=4147>)
> ⏱ 2021-09-17 20:19:49 ^24229708-7-4086-4147


> 📌 [全虚拟化需要模拟出完整的、和物理平台一模一样的平台给客户机，这在达到了第一个目标的同时也增加了虚拟化层（VMM）的复杂度。](<weread://bestbookmark?bookId=24229708&chapterUid=7&rangeStart=4198&rangeEnd=4259>)
> ⏱ 2021-09-17 20:18:34 ^24229708-7-4198-4259


> 📌 [以virtio为代表的半虚拟化技术也一直在演进发展，性能上只是略逊于全虚拟化，加之其较少的平台依赖性，依然受到广泛的欢迎。](<weread://bestbookmark?bookId=24229708&chapterUid=7&rangeStart=4598&rangeEnd=4659>)
> ⏱ 2021-09-17 20:19:33 ^24229708-7-4598-4659


> 📌 [从软件框架的角度上，根据虚拟化层是直接位于硬件之上还是在一个宿主操作系统之上，将虚拟化划分为Typel和Type2](<weread://bestbookmark?bookId=24229708&chapterUid=7&rangeStart=4760&rangeEnd=4817>)
> ⏱ 2021-09-17 20:20:26 ^24229708-7-4760-4817


> 📌 [Type1（类型1）Hypervisor也叫native或bare-metal Hypervisor。这类虚拟化层直接运行在硬件之上，没有所谓的宿主机操作系统。它们直接控制硬件资源以及客户机。典型地如Xen（见1.4.1节）和VMware ESX。](<weread://bestbookmark?bookId=24229708&chapterUid=7&rangeStart=4855&rangeEnd=4979>)
> ⏱ 2021-09-17 20:20:49 ^24229708-7-4855-4979


> 📌 [Type2（类型2）Hypervisor运行在一个宿主机操作系统之上，如VMware Workstation；或系统里，如KVM。这类Hypervisor通常就是宿主机操作系统的一个应用程序，像其他应用程序一样受宿主机操作系统的管理。比如VMware Workstation就是运行在Windows或者Linux操作系统上的一个程序而已[插图]。客户机是在宿主机操作系统上的一个抽象，通常抽象为进程。](<weread://bestbookmark?bookId=24229708&chapterUid=7&rangeStart=5008&rangeEnd=5433>)
> ⏱ 2021-09-17 20:21:09 ^24229708-7-5008-5433

#### 1.3 KVM简介

> 📌 [KVM全称是Kernel-based Virtual Machine](<weread://bestbookmark?bookId=24229708&chapterUid=8&rangeStart=472&rangeEnd=506>)
> ⏱ 2021-09-17 20:40:22 ^24229708-8-472-506


> 📌 [即基于内核的虚拟机，是采用硬件虚拟化技术的全虚拟化解决方案](<weread://bestbookmark?bookId=24229708&chapterUid=8&rangeStart=507&rangeEnd=536>)
> ⏱ 2021-09-17 20:40:28 ^24229708-8-507-536


> 📌 [没有选择从底层开始新写一个Hypervisor，而是选择了基于Linux kernel，通过加载模块使Linux kernel本身变成一个Hypervisor](<weread://bestbookmark?bookId=24229708&chapterUid=8&rangeStart=1091&rangeEnd=1170>)
> ⏱ 2021-09-17 20:46:32 ^24229708-8-1091-1170


> 📌 [RHEL7开始，正式不支持Xen。](<weread://bestbookmark?bookId=24229708&chapterUid=8&rangeStart=1739&rangeEnd=1756>)
> ⏱ 2021-09-17 20:48:47 ^24229708-8-1739-1756


> 📌 [KVM从诞生开始就定位于基于硬件虚拟化支持的全虚拟化实现。它以内核模块的形式加载之后，就将Linux内核变成了一个Hypervisor，但硬件管理等还是通过Linux kernel来完成的，所以它是一个典型的Type 2 Hypervisor](<weread://bestbookmark?bookId=24229708&chapterUid=8&rangeStart=1851&rangeEnd=1972>)
> ⏱ 2021-09-17 20:49:24 ^24229708-8-1851-1972


> 📌 [一个KVM客户机对应于一个Linux进程，每个vCPU则是这个进程下的一个线程，还有单独的处理IO的线程，也在一个线程组内](<weread://bestbookmark?bookId=24229708&chapterUid=8&rangeStart=2382&rangeEnd=2443>)
> ⏱ 2021-09-17 21:12:17 ^24229708-8-2382-2443


> 📌 [客户机所看到的硬件设备是QEMU模拟出来的](<weread://bestbookmark?bookId=24229708&chapterUid=8&rangeStart=2546&rangeEnd=2567>)
> ⏱ 2021-09-17 21:12:59 ^24229708-8-2546-2567


> 📌 [当客户机对模拟设备进行操作时，由QEMU截获并转换为对实际的物理设备（可能设置都不实际物理地存在）的驱动操作来完成。](<weread://bestbookmark?bookId=24229708&chapterUid=8&rangeStart=2589&rangeEnd=2647>)
> ⏱ 2021-09-17 21:19:32 ^24229708-8-2589-2647


> 📌 [KVM依赖Linux内核进行内存管理。上面提到，一个KVM客户机就是一个普通的Linux进程，所以，客户机的“物理内存”就是宿主机内核管理的普通进程的虚拟内存](<weread://bestbookmark?bookId=24229708&chapterUid=8&rangeStart=2782&rangeEnd=2861>)
> ⏱ 2021-09-17 21:20:12 ^24229708-8-2782-2861


> 📌 [进而，Linux内存管理的机制，如大页、KSM（Kernel Same Page Merge，内核的同页合并）、NUMA（Non-Uniform Memory Arch，非一致性内存架构）[插图]、通过mmap的进程间共享内存，统统可以应用到客户机内存管理上。](<weread://bestbookmark?bookId=24229708&chapterUid=8&rangeStart=2862&rangeEnd=3061>)
> ⏱ 2021-09-17 21:20:39 ^24229708-8-2862-3061


> 📌 [这种靠软件的GVA→GPA→HVA→HPA的转换被硬件逻辑取代了，大大提高了执行效率。](<weread://bestbookmark?bookId=24229708&chapterUid=8&rangeStart=3669&rangeEnd=3712>)
> ⏱ 2021-09-17 21:24:56 ^24229708-8-3669-3712


> 📌 [这就是Intel的EPT或者AMD的NPT技术，两家的方法类似，都是通过一组可以被硬件识别的数据结构，不用KVM建立并维护额外的影子页表，由硬件自动算出GPA→HPA。现在的KVM默认都打开了EPT/NPT功能。](<weread://bestbookmark?bookId=24229708&chapterUid=8&rangeStart=3712&rangeEnd=3818>)
> ⏱ 2021-09-17 21:25:51 ^24229708-8-3712-3818


> 📌 [KVM的原生磁盘格式为QCOW2，它支持快照，允许多级快照、压缩和加密。](<weread://bestbookmark?bookId=24229708&chapterUid=8&rangeStart=4331&rangeEnd=4367>)
> ⏱ 2021-09-18 09:17:59 ^24229708-8-4331-4367


> 📌 [除了实时迁移，KVM支持将客户机的当前状态（快照，snapshot）保存到磁盘，以允许存储并在以后恢复它。](<weread://bestbookmark?bookId=24229708&chapterUid=8&rangeStart=4585&rangeEnd=4638>)
> ⏱ 2021-09-18 09:19:16 ^24229708-8-4585-4638


> 📌 [KVM使用的半虚拟化的驱动程序是IBM和Redhat联合Linux社区开发的VirtIO标准](<weread://bestbookmark?bookId=24229708&chapterUid=8&rangeStart=4838&rangeEnd=4884>)
> ⏱ 2021-09-18 09:20:52 ^24229708-8-4838-4884


> 📌 [KVM也支持Intel的VT-d技术，通过将宿主机的PCI总线上的设备透传（pass-through）给客户机，让客户机可以直接使用原生的驱动程序高效地使用这些设备](<weread://bestbookmark?bookId=24229708&chapterUid=8&rangeStart=4993&rangeEnd=5075>)
> ⏱ 2021-09-18 09:21:21 ^24229708-8-4993-5075


> 📌 [KVM在CPU、内存、网络、磁盘等虚拟化性能上表现出色，大多都在原生系统的95%以上](<weread://bestbookmark?bookId=24229708&chapterUid=8&rangeStart=5216&rangeEnd=5258>)
> ⏱ 2021-09-18 09:22:23 ^24229708-8-5216-5258


> 📌 [KVM已经主宰了公有云部署的Hypervisor市场；而在私有云部署方面，尤其大公司内部私有云部署，还是VMware的地盘，目前受到HyperV的竞争。](<weread://bestbookmark?bookId=24229708&chapterUid=8&rangeStart=5989&rangeEnd=6065>)
> ⏱ 2021-09-18 09:24:05 ^24229708-8-5989-6065


> 📌 [性能上，作为同样开源的Hypervisor，KVM和Xen都很优秀，都能达到原生系统95%以上的效率（CPU、内存、网络、磁盘等benchmark衡量），KVM甚至还略微好过Xen一点点[插图]。与微软的Hyper-V相比，KVM似乎略逊于最新的Windows 2016上的HyperV，而好于Windows 2012 R2上的HyperV[插图]，但这是微软的一家之言](<weread://bestbookmark?bookId=24229708&chapterUid=8&rangeStart=6474&rangeEnd=6947>)
> ⏱ 2021-09-18 09:46:26 ^24229708-8-6474-6947


> 📌 [NFV（Network Functions Virtualization，网络功能的虚拟化）](<weread://bestbookmark?bookId=24229708&chapterUid=8&rangeStart=7787&rangeEnd=7833>)
> ⏱ 2021-09-18 09:59:33 ^24229708-8-7787-7833

#### 1.4 其他的虚拟化解决方案简介

> 📌 [2007年10月，思杰公司出资5亿美元收购了XenSource，变成了Xen项目的东家。2013年，Xen成为Linux基金会赞助的合作项目。](<weread://bestbookmark?bookId=24229708&chapterUid=9&rangeStart=802&rangeEnd=873>)
> ⏱ 2021-09-19 07:42:07 ^24229708-9-802-873


> 📌 [Xen在架构上是一个典型的Type 1 Hypervisor，与KVM形成鲜明对比，如图1-8所示。严格来说，它没有宿主机的概念，而是由Xen Hypervisor（VMM）完全管控硬件，但用户却看不见、摸不着它，只能通过特殊的0号虚拟机（Dom0），通过其中xl工具栈（tool stack）与Xen Hypervisor交互来管理其他普通虚拟机（DomU）。0号虚拟机是一个运行修改过的半虚拟化的内核的Linux虚拟机。从架构上，Xen的虚拟化方案既利用了Linux内核的IO部分（Dom0的内核），将Linux内核的CPU、内存管理等核心部分排除在外由自己接手（Xen Hypervisor），所以，一开始就受到了Linux内核开发人员的抵制，致使Linux内核作为Dom0对Xen的支持部分一直不能合入Linux内核社区。](<weread://bestbookmark?bookId=24229708&chapterUid=9&rangeStart=902&rangeEnd=1267>)
> ⏱ 2021-09-19 07:46:45 ^24229708-9-902-1267


> 📌 [一直到2010年，在采用基于内核的PVOPs方式大量重写了Xen代码以后，才勉强合入Linux内核社区。2011年，从Linux内核2.6.37版本开始，正式支持Xen Dom0。](<weread://bestbookmark?bookId=24229708&chapterUid=9&rangeStart=1267&rangeEnd=1357>)
> ⏱ 2021-09-19 07:44:39 ^24229708-9-1267-1357


> 📌 [2004年被EMC收购。2016年，EMC又被Dell收购，所以现在VMware是Dell旗下的子公司。](<weread://bestbookmark?bookId=24229708&chapterUid=9&rangeStart=1634&rangeEnd=1686>)
> ⏱ 2021-09-19 07:45:18 ^24229708-9-1634-1686


> 📌 [VMware ESXi是服务器级的虚拟化软件。与Workstation不同，它直接运行在硬件平台上，是Type1 Hypervisor。在架构上与Xen有些相像，是现在VMware的拳头产品，大多数大公司的私有云都是用它搭建的。除了vMotion（即Live Migration功能）、HA（High Availability，指软硬件运行的不间断地冗余备份）等业界常见功能外，ESXi还支持Cisco Nexus 1000v[插图]，作为分布式虚拟交换机运行在ESXi集群中。](<weread://bestbookmark?bookId=24229708&chapterUid=9&rangeStart=2664&rangeEnd=3066>)
> ⏱ 2021-09-19 07:50:08 ^24229708-9-2664-3066


> 📌 [HyperV在架构上与Xen类似，也是Type 1 Hypervisor。它有Partition的概念，有一个Parent Partition，类似于Xen Dom0，有管理硬件资源的权限；HyperV的Child Partion就类似于普通的客户机DomU。](<weread://bestbookmark?bookId=24229708&chapterUid=9&rangeStart=3319&rangeEnd=3449>)
> ⏱ 2021-09-19 07:51:22 ^24229708-9-3319-3449


> 📌 [图1-9中，HyperV Hypervisor运行在Ring-1，也就是Intel VMX技术的root mode（特权模式），而parent partition和child partition的内核都运行在non-root mode的Ring 0和Ring 3，也就是非特权模式的内核态和用户态。这样的架构安全性是比较好的。性能上如1.3.3节提到的那样，据微软自己说是略好于KVM的。](<weread://bestbookmark?bookId=24229708&chapterUid=9&rangeStart=3729&rangeEnd=3923>)
> ⏱ 2021-09-19 07:58:01 ^24229708-9-3729-3923


> 📌 [它不是硬件平台级的虚拟化技术，而是软件运行环境的虚拟化，是一种操作系统级的虚拟化技术，与前面提到的不是一个层次的。](<weread://bestbookmark?bookId=24229708&chapterUid=9&rangeStart=4443&rangeEnd=4500>)
> ⏱ 2021-09-19 08:05:32 ^24229708-9-4443-4500

### 第2章 KVM原理简介

> 📌 [真正让硬件虚拟化技术“走入寻常百姓家”的是2005年年末Intel发布的VT-x硬件虚拟化技术，以及AMD于2006年发布的AMD-V](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=581&rangeEnd=648>)
> ⏱ 2021-09-19 09:18:48 ^24229708-11-581-648


> 📌 [Intel在处理器级别提供了对虚拟化技术的支持，被称为VMX（virtual-machine extensions）。有两种VMX操作模式：VMX根操作（root operation）与VMX非根操作（non-root operation）。](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=1009&rangeEnd=1130>)
> ⏱ 2021-09-19 09:20:15 ^24229708-11-1009-1130


> 📌 [作为虚拟机监控器中的KVM就是运行在根操作模式下，而虚拟机客户机的整个软件栈（包括操作系统和应用程序）则运行在非根操作模式下。进入VMX非根操作模式被称为“VM Entry”；从非根操作模式退出，被称为“VM Exit”。](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=1130&rangeEnd=1241>)
> ⏱ 2021-09-19 10:00:13 ^24229708-11-1130-1241


> 📌 [VMX的根操作模式与非VMX模式下最初的处理器执行模式基本一样，只是它现在支持了新的VMX相关的指令集以及一些对相关控制寄存器的操作。VMX的非根操作模式是一个相对受限的执行环境，为了适应虚拟化而专门做了一定的修改；在客户机中执行的一些特殊的敏感指令或者一些异常会触发“VM Exit”退到虚拟机监控器中，从而运行在VMX根模式。正是这样的限制，让虚拟机监控器保持了对处理器资源的控制。](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=1270&rangeEnd=1463>)
> ⏱ 2021-09-19 10:06:10 ^24229708-11-1270-1463


> 📌 [软件通过执行VMXON指令进入VMX操作模式下；在VMX模式下通过VMLAUNCH和VMRESUME指令进入客户机执行模式，即VMX非根模式；当在非根模式下触发VM Exit时，处理器执行控制权再次回到宿主机的虚拟机监控器上；最后虚拟机监控可以执行VMXOFF指令退出VMX执行模式。](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=1799&rangeEnd=1941>)
> ⏱ 2021-09-19 10:16:35 ^24229708-11-1799-1941


> 📌 [逻辑处理器在根模式和非根模式之间的切换通过一个叫作VMCS（virtual-machine control data structure）的数据结构来控制；而VMCS的访问是通过VMCS指针来操作的。VMCS指针是一个指向VMCS结构的64位的地址，使用VMPTRST和VMPTRLD指令对VMCS指针进行读写，使用MREAD、VMWRITE和VMCLEAR等指令对VMCS实现配置。](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=1970&rangeEnd=2162>)
> ⏱ 2021-09-19 10:18:14 ^24229708-11-1970-2162


> 📌 [对于一个逻辑处理器，它可以维护多个VMCS数据结构，但是在任何时刻只有一个VMCS在当前真正生效。多个VMCS之间也是可以相互切换的，VMPTRLD指令就让某个VMCS在当前生效，而其他VMCS就自然成为不是当前生效的。一个虚拟机监控器会为一个虚拟客户机上的每一个逻辑处理器维护一个VMCS数据结构。](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=2191&rangeEnd=2341>)
> ⏱ 2021-09-19 10:18:22 ^24229708-11-2191-2341


> 📌 [根据Intel的官方文档，我们这里列举部分在非根模式下会导致“VM Exit”的敏感指令和一些异常供读者朋友参考，这对于理解KVM的执行机制是必要的，因为KVM也必须按照CPU的硬件规范来实现虚拟化软件逻辑。](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=2370&rangeEnd=2474>)
> ⏱ 2021-09-19 10:17:59 ^24229708-11-2370-2474


> 📌 [由于发生一次VM Exit的代价是比较高的（可能会消耗成百上千个CPU执行周期，而平时很多指令是几个CPU执行周期就能完成），所以对于VM Exit的分析是虚拟化中性能分析和调优的一个关键点。](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=3232&rangeEnd=3328>)
> ⏱ 2021-09-19 10:20:14 ^24229708-11-3232-3328


> 📌 [内存虚拟化的目的是给虚拟客户机操作系统提供一个从0地址开始的连续物理内存空间，同时在多个客户机之间实现隔离和调度。在虚拟化环境中，内存地址的访问会主要涉及以下4个基础概念，](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=3420&rangeEnd=3506>)
> ⏱ 2021-09-19 10:20:40 ^24229708-11-3420-3506


> 📌 [1）客户机虚拟地址，GVA（Guest Virtual Address）
   2）客户机物理地址，GPA（Guest Physical Address）
   3）宿主机虚拟地址，HVA（Host Virtual Address）
   4）宿主机物理地址，HPA（Host Physical Address）](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=3793&rangeEnd=4024>)
> ⏱ 2021-09-19 10:21:35 ^24229708-11-3793-4024


> 📌 [内存虚拟化就是要将客户机虚拟地址（GVA）转化为最终能够访问的宿主机上的物理地址（HPA）。](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=4053&rangeEnd=4099>)
> ⏱ 2021-09-19 10:21:49 ^24229708-11-4053-4099


> 📌 [对于客户机操作系统而言，它不感知内存虚拟化的存在，在程序访问客户机中虚拟地址时，通过CR3寄存器可以将其转化为物理地址，但是在虚拟化环境中这个物理地址只是客户机的物理地址，还不是真实内存硬件上的物理地址。所以，虚拟机监控器就需要维护从客户机虚拟地址到宿主机物理地址之间的一个映射关系，在没有硬件提供的内存虚拟化之前，这个维护映射关系的页表叫作影子页表（Shadow Page Table）。内存的访问和更新通常是非常频繁的，要维护影子页表中对应关系会非常复杂，开销也较大。同时需要为每一个客户机都维护一份影子页表，当客户机数量较多时，其影子页表占用的内存较大也会是一个问题。](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=4099&rangeEnd=4386>)
> ⏱ 2021-09-19 10:22:45 ^24229708-11-4099-4386


> 📌 [首先，通过客户机CR3寄存器将客户机虚拟地址转化为客户机物理地址，然后通过查询EPT来实现客户机物理地址到宿主机物理地址的转化。EPT的控制权在虚拟机监控器中，只有当CPU工作在非根模式时才参与内存地址的转换。使用EPT后，客户机在读写CR3和执行INVLPG指令时不会导致VM Exit，而且客户页表结构自身导致的页故障也不会导致VM Exit。所以通过引入硬件上EPT的支持，简化了内存虚拟化的实现复杂度，同时也提高了内存地址转换的效率。](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=4521&rangeEnd=4742>)
> ⏱ 2021-09-19 10:50:03 ^24229708-11-4521-4742


> 📌 [除了EPT，Intel在内存虚拟化效率方面还引入了VPID（Virtual-processor identifier）特性，在硬件级对TLB资源管理进行了优化。](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=5010&rangeEnd=5090>)
> ⏱ 2021-09-19 11:09:01 ^24229708-11-5010-5090


> 📌 [VPID的值在3种情况下为0，第1种是在非虚拟化环境中执行时，第2种是在根模式下执行时，第3种情况是在非根模式下执行但“enable VPID”控制位被置0时。](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=5349&rangeEnd=5429>)
> ⏱ 2021-09-19 11:09:47 ^24229708-11-5349-5429


> 📌 [设备模拟](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=5836&rangeEnd=5840>)
> ⏱ 2021-09-19 11:13:43 ^24229708-11-5836-5840


> 📌 [前后端驱动接口](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=5981&rangeEnd=5988>)
> ⏱ 2021-09-19 11:13:57 ^24229708-11-5981-5988


> 📌 [virtio协议就是在客户机中暴露为virtio-net、virtio-blk等网络和磁盘设备，在QEMU中实现相应的virtio后端驱动。](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=6028&rangeEnd=6098>)
> ⏱ 2021-09-19 11:20:22 ^24229708-11-6028-6098


> 📌 [设备直接分配](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=6129&rangeEnd=6135>)
> ⏱ 2021-09-19 11:14:10 ^24229708-11-6129-6135


> 📌 [设备共享分配](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=6238&rangeEnd=6244>)
> ⏱ 2021-09-19 11:23:25 ^24229708-11-6238-6244


> 📌 [其实是设备直接分配方式的一个扩展。在这种模式下，一个（具有特定特性的）物理设备可以支持多个虚拟机功能接口，可以将虚拟功能接口独立地分配给不同的客户机使用。如SR-IOV就是这种方式的一个标准协议。](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=6245&rangeEnd=6343>)
> ⏱ 2021-09-19 11:27:28 ^24229708-11-6245-6343


> 📌 [设备直接分配在Intel平台上就是VT-d（Virtualization Technology For Directed I/O）特性，一般在系统BIOS中可以看到相关的参数设置。](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=6713&rangeEnd=6803>)
> ⏱ 2021-09-19 12:03:35 ^24229708-11-6713-6803


> 📌 [尽管VT-d特性支持的设备直接分配方式性能可以接近物理设备在非虚拟化环境中的性能极限，但是它有一个缺点：单个设备只能分配给一个客户机，而在虚拟化环境下一个宿主机上往往运行着多个客户机，很难保证每个客户机都能得到一个直接分配的设备](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=7348&rangeEnd=7462>)
> ⏱ 2021-09-19 12:36:06 ^24229708-11-7348-7462


> 📌 [为了克服这个缺点，设备共享分配硬件技术就应运而生，其中SR-IOV（Single Root I/O Virtualization and Sharing）就是这样的一个标准。实现了SR-IOV规范的设备，有一个功能完整的PCI-e设备成为物理功能（Physical Function，PF）。在使能了SR-IOV之后，PF就会派生出若干个虚拟功能（Virtual Function，VF）。VF看起来依然是一个PCI-e设备，它拥有最小化的资源配置，有用独立的资源，可以作为独立的设备直接分配给客户机使用](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=7463&rangeEnd=7715>)
> ⏱ 2021-09-19 12:37:36 ^24229708-11-7463-7715


> 📌 [SR-IOV这种特性可以看作VT-d的一个特殊例子，所以SR-IOV除了设备本身要支持该特性，同时也需要硬件平台打开VT-d特性支持。](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=7798&rangeEnd=7865>)
> ⏱ 2021-09-19 12:38:54 ^24229708-11-7798-7865


> 📌 [VT-x技术：是指Intel处理器中进行的一些虚拟化技术支持](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=8450&rangeEnd=8480>)
> ⏱ 2021-09-19 12:39:50 ^24229708-11-8450-8480


> 📌 [VT-d技术：是指Intel的芯片组的虚拟化技术支持，通过Intel IOMMU可以实现对设备直接分配的支持。](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=8579&rangeEnd=8634>)
> ⏱ 2021-09-19 12:39:55 ^24229708-11-8579-8634


> 📌 [VT-c技术：是指Intel的I/O设备相关的虚拟化技术支持，主要包含两个技术：一个是借助虚拟机设备队列（VMDq）最大限度提高I/O吞吐率，VMDq由Intel网卡中的专用硬件来完成；另一个是借助虚拟机直接互连（VMDc）大幅提升虚拟化性能，VMDc主要就是基于SR-IOV标准将单个Intel网卡产生多个VF设备，用来直接分配给客户机。](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=8665&rangeEnd=8835>)
> ⏱ 2021-09-19 12:40:12 ^24229708-11-8665-8835


> 📌 [Intel硬件虚拟化技术发展线路图](<weread://bestbookmark?bookId=24229708&chapterUid=11&rangeStart=9297&rangeEnd=9314>)
> ⏱ 2021-09-19 13:06:39 ^24229708-11-9297-9314

#### 2.2 KVM架构概述

> 📌 [KVM内核模块](<weread://bestbookmark?bookId=24229708&chapterUid=12&rangeStart=665&rangeEnd=672>)
> ⏱ 2021-09-19 12:58:05 ^24229708-12-665-672


> 📌 [它属于标准Linux内核的一部分，是一个专门提供虚拟化功能的模块，主要负责CPU和内存的虚拟化，包括：客户机的创建、虚拟内存的分配、CPU执行模式的切换、vCPU寄存器的访问、vCPU的执行。](<weread://bestbookmark?bookId=24229708&chapterUid=12&rangeStart=673&rangeEnd=769>)
> ⏱ 2021-09-19 12:59:15 ^24229708-12-673-769


> 📌 [QEMU用户态工具](<weread://bestbookmark?bookId=24229708&chapterUid=12&rangeStart=800&rangeEnd=809>)
> ⏱ 2021-09-19 12:58:59 ^24229708-12-800-809


> 📌 [它是一个普通的Linux进程，为客户机提供设备模拟的功能，包括模拟BIOS、PCI/PCIE总线、磁盘、网卡、显卡、声卡、键盘、鼠标等。同时它通过ioctl系统调用与内核态的KVM模块进行交互。](<weread://bestbookmark?bookId=24229708&chapterUid=12&rangeStart=810&rangeEnd=907>)
> ⏱ 2021-09-19 13:00:05 ^24229708-12-810-907


> 📌 [在KVM虚拟化架构下，每个客户机就是一个QEMU进程，在一个宿主机上有多少个虚拟机就会有多少个QEMU进程；客户机中的每一个虚拟CPU对应QEMU进程中的一个执行线程；一个宿主机中只有一个KVM内核模块，所有客户机都与这个内核模块进行交互。](<weread://bestbookmark?bookId=24229708&chapterUid=12&rangeStart=1031&rangeEnd=1151>)
> ⏱ 2021-09-19 13:18:42 ^24229708-12-1031-1151

#### 2.3 KVM内核模块

> 📌 [KVM内核模块是标准Linux内核的一部分，由于KVM的存在让Linux本身就变成了一个Hypervisor，可以原生地支持虚拟化功能。](<weread://bestbookmark?bookId=24229708&chapterUid=13&rangeStart=410&rangeEnd=478>)
> ⏱ 2021-10-01 22:50:31 ^24229708-13-410-478


> 📌 [KVM模块是KVM虚拟化的核心模块，它在内核中由两部分组成：一个是处理器架构无关的部分，用lsmod命令中可以看到，叫作kvm模块；另一个是处理器架构相关的部分，在Intel平台上就是kvm_intel这个内核模块](<weread://bestbookmark?bookId=24229708&chapterUid=13&rangeStart=588&rangeEnd=695>)
> ⏱ 2021-10-01 22:50:38 ^24229708-13-588-695


> 📌 [KVM的主要功能是初始化CPU硬件，打开虚拟化模式，然后将虚拟客户机运行在虚拟机模式下，并对虚拟客户机的运行提供一定的支持。](<weread://bestbookmark?bookId=24229708&chapterUid=13&rangeStart=696&rangeEnd=758>)
> ⏱ 2021-10-01 22:50:37 ^24229708-13-696-758


> 📌 [VM的主要功能是初始化CPU硬件，打开虚拟化模式，然后将虚拟客户机运行在虚拟机模式下，并对虚拟客户机的运行提供一定的支持。](<weread://bestbookmark?bookId=24229708&chapterUid=13&rangeStart=697&rangeEnd=758>)
> ⏱ 2021-09-19 14:30:18 ^24229708-13-697-758


> 📌 [KVM仅支持硬件辅助的虚拟化，所以打开并初始化系统硬件以支持虚拟机的运行，是KVM模块的职责所在](<weread://bestbookmark?bookId=24229708&chapterUid=13&rangeStart=787&rangeEnd=835>)
> ⏱ 2021-10-01 22:50:35 ^24229708-13-787-835


> 📌 [/dev/kvm这个设备可以被当作一个标准的字符设备，KVM模块与用户空间QEMU的通信接口主要是一系列针对这个特殊设备文件的loctl调用](<weread://bestbookmark?bookId=24229708&chapterUid=13&rangeStart=1097&rangeEnd=1167>)
> ⏱ 2021-10-01 22:50:36 ^24229708-13-1097-1167


> 📌 [每个虚拟客户机针对/dev/kvm文件的最重要的loctl调用就是“创建虚拟机”](<weread://bestbookmark?bookId=24229708&chapterUid=13&rangeStart=1171&rangeEnd=1211>)
> ⏱ 2021-09-19 13:35:15 ^24229708-13-1171-1211


> 📌 [针对虚拟处理器的最重要的loctl调用就是“执行虚拟处理器”。](<weread://bestbookmark?bookId=24229708&chapterUid=13&rangeStart=1485&rangeEnd=1516>)
> ⏱ 2021-09-19 13:34:56 ^24229708-13-1485-1516


> 📌 [除了处理器的虚拟化，内存虚拟化也是由KVM模块实现的，包括前面提到的使用硬件提供的EPT特性，通过两级转换实现客户机虚拟地址到宿主机物理地址之间的转换。](<weread://bestbookmark?bookId=24229708&chapterUid=13&rangeStart=1690&rangeEnd=1766>)
> ⏱ 2021-09-19 13:34:57 ^24229708-13-1690-1766


> 📌 [一般来说，只有对性能要求比较高的虚拟设备才会由KVM内核模块来直接负责，比如虚拟中断控制器和虚拟时钟，这样可以大量减少处理器模式切换的开销。而大部分的输入输出设备交给下一节将要介绍的用户态程序QEMU来负责。](<weread://bestbookmark?bookId=24229708&chapterUid=13&rangeStart=1875&rangeEnd=1979>)
> ⏱ 2021-09-19 14:29:31 ^24229708-13-1875-1979


> 📌 [大部分的输入输出设备交给下一节将要介绍的用户态程序QEMU来负责](<weread://bestbookmark?bookId=24229708&chapterUid=13&rangeStart=1946&rangeEnd=1978>)
> ⏱ 2021-10-01 22:50:38 ^24229708-13-1946-1978

#### 2.4 QEMU用户态设备模拟

> 📌 [QEMU原本就是一个著名的开源虚拟机软件项目，而不是KVM虚拟化软件的一部分。与KVM不同，QEMU最初实现的虚拟机是一个纯软件的实现，通过二进制翻译来实现虚拟化客户机中的CPU指令模拟，所以性能比较低](<weread://bestbookmark?bookId=24229708&chapterUid=14&rangeStart=414&rangeEnd=515>)
> ⏱ 2021-09-19 14:34:50 ^24229708-14-414-515


> 📌 [甚至可以支持客户机与宿主机并不是同一个架构（比如在x86平台上运行ARM客户机）](<weread://bestbookmark?bookId=24229708&chapterUid=14&rangeStart=608&rangeEnd=648>)
> ⏱ 2021-10-01 22:50:39 ^24229708-14-608-648


> 📌 [除了二进制翻译的方式，QEMU也能与基于硬件虚拟化的Xen、KVM结合，为它们提供客户机的设备模拟](<weread://bestbookmark?bookId=24229708&chapterUid=14&rangeStart=765&rangeEnd=814>)
> ⏱ 2021-09-19 14:35:02 ^24229708-14-765-814


> 📌 [我们通常提及KVM虚拟化时就会说“QEMU/KVM”这样的软件栈。](<weread://bestbookmark?bookId=24229708&chapterUid=14&rangeStart=863&rangeEnd=896>)
> ⏱ 2021-09-19 14:34:36 ^24229708-14-863-896


> 📌 [一个虚拟客户机在宿主机中就体现为一个QEMU进程，而客户机的每一个虚拟CPU就是一个QEMU线程。虚拟机运行期间，QEMU会通过KVM模块提供的系统调用进入内核，由KVM模块负责将虚拟机置于处理器的特殊模式下运行。遇到虚拟机进行I/O操作时，KVM模块会从上次的系统调用出口处返回QEMU，由QEMU来负责解析和模拟这些设备。](<weread://bestbookmark?bookId=24229708&chapterUid=14&rangeStart=1028&rangeEnd=1191>)
> ⏱ 2021-09-19 14:39:24 ^24229708-14-1028-1191


> 📌 [从QEMU角度来看，也可以说QEMU使用了KVM模块的虚拟化功能，为自己的虚拟机提供硬件虚拟化的加速，从而极大地提高了虚拟机的性能。除此之外，虚拟机的配置和创建，虚拟机运行依赖的虚拟设备，虚拟机运行时的用户操作环境和交互，以及一些针对虚拟机的特殊技术（如：动态迁移），都是由QEMU自己实现的。](<weread://bestbookmark?bookId=24229708&chapterUid=14&rangeStart=1220&rangeEnd=1367>)
> ⏱ 2021-09-19 14:40:42 ^24229708-14-1220-1367


> 📌 [QEMU除了提供完全模拟的设备（如：e1000网卡、IDE磁盘等）以外，还支持virtio协议的设备模拟](<weread://bestbookmark?bookId=24229708&chapterUid=14&rangeStart=1396&rangeEnd=1448>)
> ⏱ 2021-10-01 22:50:37 ^24229708-14-1396-1448


> 📌 [QEMU除了提供完全模拟的设备（如：e1000网卡、IDE磁盘等）以外，还支持virtio协议的设备模拟。virtio是一个沟通客户机前端设备与宿主机上设备后端模拟的比较高性能的协议，在前端客户机中需要安装相应的virtio-blk、virtio-scsi、virtio-net等驱动，而QEMU就实现了virtio的虚拟化后端。QEMU还提供了叫作virtio-blk-data-plane的一种高性能的块设备I/O方式，](<weread://bestbookmark?bookId=24229708&chapterUid=14&rangeStart=1396&rangeEnd=1608>)
> ⏱ 2021-09-19 14:41:29 ^24229708-14-1396-1608


> 📌 [data-plane线程不需要与原QEMU执行线程同步和竞争锁，而且它使用ioeventfd/irqfd机制，同时利用宿主机Linux上的AIO（异步I/O）来处理客户机的I/O请求，使得块设备I/O效率进一步提高。](<weread://bestbookmark?bookId=24229708&chapterUid=14&rangeStart=1687&rangeEnd=1795>)
> ⏱ 2021-09-19 14:41:55 ^24229708-14-1687-1795


> 📌 [QEMU既是一个功能完整的虚拟机监控器，也在QEMU/KVM的软件栈中承担设备模拟的工作。](<weread://bestbookmark?bookId=24229708&chapterUid=14&rangeStart=1827&rangeEnd=1872>)
> ⏱ 2021-09-19 14:42:52 ^24229708-14-1827-1872

#### 2.5 与QEMU/KVM结合的组件

> 📌 [vhost-net是Linux内核中的一个模块，它用于替代QEMU中的virtio-net用户态的virtio网络的后端实现。使用vhost-net时，还支持网卡的多队列，整体来说会让网络性能得到较大提高。](<weread://bestbookmark?bookId=24229708&chapterUid=15&rangeStart=684&rangeEnd=787>)
> ⏱ 2021-09-19 14:43:45 ^24229708-15-684-787


> 📌 [Open vSwitch是一个高质量的、多层虚拟交换机，使用开源Apache2.0许可协议，主要用可移植性强的C语言编写的。它的目的是让大规模网络自动化可以通过编程扩展，同时仍然支持标准的管理接口和协议（例如NetFlow、sFlow、SPAN、RSPAN、CLI、LACP、802.1ag）。同时也提供了对OpenFlow协议的支持，用户可以使用任何支持OpenFlow协议的控制器对OVS进行远程管理控制。Open vSwitch被设计为支持跨越多个物理服务器的分布式环境，类似于VMware的vNetwork分布式vswitch或Cisco Nexus 1000 V。Open vSwitch支持多种虚拟化技术，包括Xen/XenServer、KVM和VirtualBox。在KVM虚拟化中，要实现软件定义网络（SDN），那么Open vSwitch是一个非常好的开源选择。](<weread://bestbookmark?bookId=24229708&chapterUid=15&rangeStart=911&rangeEnd=1301>)
> ⏱ 2021-09-19 14:44:15 ^24229708-15-911-1301


> 📌 [DPDK全称是Data Plane Development Kit，最初是由Intel公司维护的数据平面开发工具集，为Intel x86处理器架构下用户空间高效的数据包处理提供库函数和驱动的支持，现在也是一个完全独立的开源项目，它还支持POWER和ARM处理器架构。不同于Linux系统以通用性设计为目的，它专注于网络应用中数据包的高性能处理。具体体现在DPDK应用程序是运行在用户空间上，利用自身提供的数据平面库来收发数据包，绕过了Linux内核协议栈对数据包处理过程。其优点是：性能高、用户态开发、出故障后易恢复。在KVM架构中，为了达到非常高的网络处理能力（特别是小包处理能力），可以选择DPDK与QEMU中的vhost-user结合起来使用。](<weread://bestbookmark?bookId=24229708&chapterUid=15&rangeStart=1392&rangeEnd=1717>)
> ⏱ 2021-09-19 14:46:57 ^24229708-15-1392-1717


> 📌 [SPDK全称是Storage Performance Development Kit，它可为编写高性能、可扩展的、用户模式的存储程序提供一系列工具及开发库。它与DPDK非常类似，其主要特点是：将驱动放到用户态从而实现零拷贝、用轮询模式替代传统的中断模式、在所有的I/O链路上实现无锁设计，这些设计会使其性能比较高。在KVM中需要非常高的存储I/O性能时，可以将QEMU与SPDK结合使用。](<weread://bestbookmark?bookId=24229708&chapterUid=15&rangeStart=1808&rangeEnd=2002>)
> ⏱ 2021-09-19 14:47:55 ^24229708-15-1808-2002


> 📌 [Ceph是Linux上一个著名的分布式存储系统，能够在维护POSIX兼容性的同时加入复制和容错功能。Ceph由储存管理器（Object storage cluster对象存储集群，即OSD守护进程）、集群监视器（Ceph Monitor）和元数据服务器（Metadata server cluster，MDS）构成](<weread://bestbookmark?bookId=24229708&chapterUid=15&rangeStart=2093&rangeEnd=2250>)
> ⏱ 2021-09-19 14:48:20 ^24229708-15-2093-2250


> 📌 [Ceph支持3种调用接口：对象存储，块存储，文件系统挂载](<weread://bestbookmark?bookId=24229708&chapterUid=15&rangeStart=2318&rangeEnd=2346>)
> ⏱ 2021-09-19 15:13:47 ^24229708-15-2318-2346


> 📌 [libguestfs是用于访问和修改虚拟机的磁盘镜像的一组工具集合。libguestfs提供了访问和编辑客户机中的文件、脚本化修改客户机中的信息、监控磁盘使用和空闲的统计信息、P2V、V2V、创建客户机、克隆客户机、备份磁盘内容、格式化磁盘、调整磁盘大小等非常丰富的功能](<weread://bestbookmark?bookId=24229708&chapterUid=15&rangeStart=2527&rangeEnd=2662>)
> ⏱ 2021-09-19 15:14:23 ^24229708-15-2527-2662


> 📌 [libguestfs不需要启动KVM客户机就可以对磁盘镜像进行管理，功能强大且非常灵活，是管理KVM磁盘镜像的首选工具。](<weread://bestbookmark?bookId=24229708&chapterUid=15&rangeStart=2709&rangeEnd=2769>)
> ⏱ 2021-09-19 15:14:43 ^24229708-15-2709-2769

#### 2.6 KVM上层管理工具

> 📌 [libvirt是使用最广泛的对KVM虚拟化进行管理的工具和应用程序接口，已经是事实上的虚拟化接口标准](<weread://bestbookmark?bookId=24229708&chapterUid=16&rangeStart=773&rangeEnd=823>)
> ⏱ 2021-09-19 15:23:17 ^24229708-16-773-823


> 📌 [virsh是一个常用的管理KVM虚拟化的命令行工具，对于系统管理员在单个宿主机上进行运维操作，virsh命令行可能是最佳选择。virsh是用C语言编写的一个使用libvirt API的虚拟化管理工具，其源代码也是在libvirt这个开源项目中的。](<weread://bestbookmark?bookId=24229708&chapterUid=16&rangeStart=1018&rangeEnd=1141>)
> ⏱ 2021-09-19 15:28:39 ^24229708-16-1018-1141


> 📌 [virt-manager是专门针对虚拟机的图形化管理软件，底层与虚拟化交互的部分仍然是调用libvirt API来操作的。virt-manager除了提供虚拟机生命周期（包括：创建、启动、停止、打快照、动态迁移等）管理的基本功能，还提供性能和资源使用率的监控，同时内置了VNC和SPICE客户端，方便图形化连接到虚拟客户机中。virt-manager在RHEL、CentOS、Fedora等操作系统上是非常流行的虚拟化管理软件，在管理的机器数量规模较小时，virt-manager是很好的选择。因其图形化操作的易用性，成为新手入门学习虚拟化操作的首选管理软件。](<weread://bestbookmark?bookId=24229708&chapterUid=16&rangeStart=1240&rangeEnd=1520>)
> ⏱ 2021-09-19 15:35:44 ^24229708-16-1240-1520

#### 3.1 硬件系统的配置

> 📌 [首先处理器（CPU）要在硬件上支持VT技术，还要在BIOS中将其功能打开，KVM才能使用到。目前，多数流行的服务器和部分桌面处理器的BIOS都默认将VT打开了。](<weread://bestbookmark?bookId=24229708&chapterUid=19&rangeStart=1328&rangeEnd=1408>)
> ⏱ 2021-09-19 16:31:53 ^24229708-19-1328-1408


> 📌 [在BIOS中，VT的选项通过“Advanced→Processor Configuration”来查看和设置，它的标识通常为“Intel(R)Virtualization Technology”或“Intel VT”等类似的文字说明。](<weread://bestbookmark?bookId=24229708&chapterUid=19&rangeStart=1437&rangeEnd=1554>)
> ⏱ 2021-09-19 16:32:03 ^24229708-19-1437-1554


> 📌 [除了支持必需的处理器虚拟化扩展以外，如果服务器芯片还支持VT-d（Virtualization Technology for Directed I/O），建议在BIOS中将其打开](<weread://bestbookmark?bookId=24229708&chapterUid=19&rangeStart=1583&rangeEnd=1672>)
> ⏱ 2021-09-19 16:32:21 ^24229708-19-1583-1672


> 📌 [在Linux系统中，可以通过检查/proc/cpuinfo文件中的CPU特性标志（flags）来查看CPU目前是否支持硬件虚拟化。在x86和x86-64平台中，Intel系列CPU支持虚拟化的标志为“vmx”，AMD系列CPU的标志为“svm”。所以可以用以下命令行查看“vmx”或者“svm”标志：](<weread://bestbookmark?bookId=24229708&chapterUid=19&rangeStart=2714&rangeEnd=2864>)
> ⏱ 2021-09-19 16:34:36 ^24229708-19-2714-2864

#### 3.3 编译和安装KVM

> 📌 [确认KVM相关的模块加载成功后，检查/dev/kvm这个文件，它是kvm内核模块提供给用户空间的QEMU程序使用的一个控制接口，它提供了客户机（Guest）操作系统运行所需要的模拟和实际的硬件设备环境。](<weread://bestbookmark?bookId=24229708&chapterUid=21&rangeStart=17513&rangeEnd=17614>)
> ⏱ 2021-09-19 16:54:59 ^24229708-21-17513-17614

#### 3.4 编译和安装QEMU

> 📌 [除了在内核空间的KVM模块之外，在用户空间需要QEMU￼来模拟所需要的CPU和设备模型，以及启动客户机进程，这样才有了一个完整的KVM运行环境。](<weread://bestbookmark?bookId=24229708&chapterUid=22&rangeStart=413&rangeEnd=600>)
> ⏱ 2021-09-19 16:56:11 ^24229708-22-413-600


> 📌 [由于QEMU是用户空间的程序，安装之后不用重启系统，直接用qemu-system-x86_64、qemu-img这样的命令行工具就可以了。](<weread://bestbookmark?bookId=24229708&chapterUid=22&rangeStart=8538&rangeEnd=8607>)
> ⏱ 2021-09-19 17:02:54 ^24229708-22-8538-8607

#### 3.5 安装客户机

> 📌 [快速地演示安装一个客户机，采用了本地创建一个镜像文件，然后将镜像文件作为客户机的硬盘，将客户机操作系统（以RHEL 7为例）安装在其中。](<weread://bestbookmark?bookId=24229708&chapterUid=23&rangeStart=498&rangeEnd=566>)
> ⏱ 2021-09-19 17:06:04 ^24229708-23-498-566


> 📌 [上述就是用qemu-img create命令创建了一个空白的guest image，以raw格式，image文件的名字是“rhel7.img”，大小是40G。虽然我们看到它的大小是40G，但是它并不占用任何磁盘空间。](<weread://bestbookmark?bookId=24229708&chapterUid=23&rangeStart=874&rangeEnd=982>)
> ⏱ 2021-09-19 17:06:19 ^24229708-23-874-1005


> 📌 [raw格式以外，qemu-img还支持创建其他格式的image文件，比如qcow2，甚至是其他虚拟机用到的文件格式，比如VMware的vmdk、vdi、vhd等](<weread://bestbookmark?bookId=24229708&chapterUid=23&rangeStart=1668&rangeEnd=1748>)
> ⏱ 2021-09-19 17:07:27 ^24229708-23-1668-1748

#### 3.7 本章小结

> 📌 [硬件和BIOS中虚拟化技术的支持是KVM运行的先决条件，编译KVM和QEMU是掌握KVM必需的、最基础的也是不可或缺的技](<weread://bestbookmark?bookId=24229708&chapterUid=25&rangeStart=438&rangeEnd=498>)
> ⏱ 2021-09-19 17:10:37 ^24229708-25-438-498

#### 4.1 libvirt

> 📌 [提到KVM的管理工具，首先不得不介绍的就是大名鼎鼎的libvirt，因为libvirt是目前使用最为广泛的对KVM虚拟机进行管理的工具和应用程序接口，而且一些常用的虚拟机管理工具（如virsh、virt-install、virt-manager等）和云计算框架平台（如OpenStack、ZStack、OpenNebula、Eucalyptus等）都在底层使用libvirt的应用程序接口。](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=478&rangeEnd=673>)
> ⏱ 2021-09-19 17:12:04 ^24229708-27-478-702


> 📌 [libvirt对QEMU/KVM的支持是非常成熟和稳定的](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=1366&rangeEnd=1394>)
> ⏱ 2021-09-19 17:13:24 ^24229708-27-1366-1394


> 📌 [libvirt还提供了为基于AMQP（高级消息队列协议）的消息系统（如Apache Qpid）提供QMF代理，这可以让云计算管理系统中宿主机与客户机、客户机与客户机之间的消息通信变得更易于实现](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=1595&rangeEnd=1691>)
> ⏱ 2021-09-19 17:14:40 ^24229708-27-1595-1691


> 📌 [libvirt作为中间适配层，可以让底层Hypervisor对上层用户空间的管理工具是完全透明的，因为libvirt屏蔽了底层各种Hypervisor的细节，为上层管理工具提供了一个统一的、较稳定的接口（API）。通过libvirt，一些用户空间管理工具可以管理各种不同的Hypervisor和上面运行的客户机](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=2139&rangeEnd=2294>)
> ⏱ 2021-09-19 17:15:26 ^24229708-27-2139-2294


> 📌 [节点（Node）是一个物理机器，上面可能运行着多个虚拟客户机](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=2651&rangeEnd=2681>)
> ⏱ 2021-09-19 18:59:19 ^24229708-27-2651-2681


> 📌 [Hypervisor和Domain都运行在节点上。](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=2682&rangeEnd=2707>)
> ⏱ 2021-09-19 18:59:33 ^24229708-27-2682-2707


> 📌 [·Hypervisor也称虚拟机监控器（VMM），如KVM](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=2738&rangeEnd=2767>)
> ⏱ 2021-09-19 19:00:27 ^24229708-27-2738-2767


> 📌 [域（Domain）是在Hypervisor上运行的一个客户机操作系统实例](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=2876&rangeEnd=2912>)
> ⏱ 2021-09-19 19:00:33 ^24229708-27-2876-2912


> 📌 [域也被称为实例（instance，如在亚马逊的AWS云计算服务中客户机就被称为实例](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=2913&rangeEnd=2954>)
> ⏱ 2021-09-19 19:00:51 ^24229708-27-2913-2954


> 📌 [客户机操作系统（guest OS）、虚拟机（virtual machine），它们都是指同一个概念。](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=2956&rangeEnd=3006>)
> ⏱ 2021-09-19 19:01:01 ^24229708-27-2956-3006


> 📌 [域的管理。包括对节点上的域的各个生命周期的管理，如启动、停止、暂停、保存、恢复和动态迁移。还包括对多种设备类型的热插拔操作，包括磁盘、网卡、内存和CPU](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=3526&rangeEnd=3609>)
> ⏱ 2021-09-19 19:01:50 ^24229708-27-3526-3609


> 📌 [远程节点的管理。只要物理节点上运行了libvirtd这个守护进程，远程的管理程序就可以连接到该节点进程管理操作，经过认证和授权之后，所有的libvirt功能都可以被访问和使用](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=3693&rangeEnd=3787>)
> ⏱ 2021-09-19 19:02:40 ^24229708-27-3693-3787


> 📌 [存储的管理。任何运行了libvirtd守护进程的主机，都可以通过libvirt来管理不同类型的存储，如创建不同格式的客户机镜像（qcow2、raw、qde、vmdk等）、挂载NFS共享存储系统、查看现有的LVM卷组、创建新的LVM卷组和逻辑卷、对磁盘设备分区、挂载iSCSI共享存储、使用Ceph系统支持的RBD远程存储，等等。当然在libvirt中，对存储的管理也是支持远程的。](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=4089&rangeEnd=4286>)
> ⏱ 2021-09-19 19:03:23 ^24229708-27-4089-4286


> 📌 [网络的管理。任何运行了libvirtd守护进程的主机，都可以通过libvirt来管理物理的和逻辑的网络接口。包括列出现有的网络接口卡，配置网络接口，创建虚拟网络接口，网络接口的桥接，VLAN管理，NAT网络设置，为客户机分配虚拟网络接口，等等。](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=4337&rangeEnd=4466>)
> ⏱ 2021-09-19 19:04:18 ^24229708-27-4337-4466


> 📌 [）提供一个稳定、可靠、高效的应用程序接口，以便可以完成前面的4个管理功能。](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=4496&rangeEnd=4553>)
> ⏱ 2021-09-19 19:05:04 ^24229708-27-4496-4553


> 📌 [libvirt主要由3个部分组成，分别是：应用程序编程接口库、一个守护进程（libvirtd）和一个默认命令行管理工具（virsh）](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=4589&rangeEnd=4655>)
> ⏱ 2021-09-19 19:05:21 ^24229708-27-4589-4655


> 📌 [由于libvirt是跨平台的，而且还支持微软公司的Hyper-V虚拟化，所以在Windows上也可以安装libvirt，甚至可以编译libvirt。可以到libvirt官方的网页（https://libvirt.org/windows.html）中查看更多关于libvirt对Windows的支持。](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=5988&rangeEnd=6184>)
> ⏱ 2021-09-19 19:18:03 ^24229708-27-5988-6233


> 📌 [/etc/libvirt/libvirt.conf](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=6732&rangeEnd=6757>)
> ⏱ 2021-09-19 19:18:48 ^24229708-27-6732-6786


> 📌 [libvirt.conf文件用于配置一些常用libvirt连接（通常是远程连接）的别名](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=6786&rangeEnd=6829>)
> ⏱ 2021-09-19 19:22:16 ^24229708-27-6786-6829


> 📌 [/etc/libvirt/libvirtd.conf](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=8362&rangeEnd=8388>)
> ⏱ 2021-09-19 19:22:07 ^24229708-27-8362-8417


> 📌 [libvirtd.conf是libvirt的守护进程libvirtd的配置文件，被修改后需要让libvirtd重新加载配置文件（或重启libvirtd）才会生效。](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=8417&rangeEnd=8498>)
> ⏱ 2021-09-19 19:23:14 ^24229708-27-8417-8498


> 📌 [要让TCP、TLS等连接生效，需要在启动libvirtd时加上--listen参数（简写为-l）。而默认的systemctl start libvirtd命令在启动libvirtd服务时并没带--listen参数。所以如果要使用TCP等连接方式，可以使用libvirtd--listen-d命令来启动libvirtd。](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=9058&rangeEnd=9217>)
> ⏱ 2021-09-19 19:26:29 ^24229708-27-9058-9217


> 📌 [/etc/libvirt/qemu.conf](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=9747&rangeEnd=9769>)
> ⏱ 2021-09-19 19:27:50 ^24229708-27-9747-9798


> 📌 [/etc/libvirt/qemu/目录](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=9923&rangeEnd=9943>)
> ⏱ 2021-09-19 19:27:54 ^24229708-27-9923-9972


> 📌 [在RHEL 7.3中，libvirtd是作为一个服务（service）配置在系统中的，所以可以通过systemctl命令来对其进行操作（RHEL 6.x等系统中使用service命令）。常用的操作方式有：“systemctl start libvirtd”命令表示启动libvirtd，“systemctl restart libvirtd”表示重启libvirtd，“systemctl reload libvirtd”表示不重启服务但重新加载配置文件（即/etc/libvirt/libvirtd.conf配置文件），“systemctl status libvirtd”表示查询libvirtd服务的运行状态](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=10690&rangeEnd=10997>)
> ⏱ 2021-09-19 19:34:08 ^24229708-27-10690-10997


> 📌 [在默认情况下，libvirtd在监听一个本地的Unix domain socket，而没有监听基于网络的TCP/IP socket，需要使用“-l或--listen”的命令行参数来开启对libvirtd.conf配置文件中TCP/IP socket的配置。另外，libvirtd守护进程的启动或停止，并不会直接影响正在运行中的客户机。libvirtd在启动或重启完成时，只要客户机的XML配置文件是存在的，libvirtd会自动加载这些客户的配置，获取它们的信息。当然，如果客户机没有基于libvirt格式的XML文件来运行（例如直接使用qemu命令行来启动的客户机），libvirtd则不能自动发现它。](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=12315&rangeEnd=12617>)
> ⏱ 2021-09-19 19:37:15 ^24229708-27-12315-12617


> 📌 [在libvirt中，客户机（即域）的配置是采用XML格式来描述的。下面展示了笔者使用virt-manager创建的一个客户机的配置文件（即在4.1.2节中看到的centos7u2-1.xml文件）](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=14336&rangeEnd=14434>)
> ⏱ 2021-09-19 19:41:15 ^24229708-27-14336-14434


> 📌 [通过libvirt启动客户机，经过文件解析和命令参数的转换，最终也会调用qemu命令行工具来实际完成客户机的创建。用这个XML配置文件启动的客户机，它的qemu命令行参数是非常详细、非常冗长的一行。](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=19767&rangeEnd=19866>)
> ⏱ 2021-09-19 19:41:53 ^24229708-27-19767-19866


> 📌 [RHEL 7.3系统中默认的QEMU工具为/usr/libexec/qemu-kvm](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=20563&rangeEnd=20605>)
> ⏱ 2021-09-19 19:43:21 ^24229708-27-20563-20605


> 📌 [对于这里看到的CPU模型：Haswell-noTSX，可以在文件/usr/share/libvirt/cpu_map.xml中查看详细描述](<weread://bestbookmark?bookId=24229708&chapterUid=27&rangeStart=21379&rangeEnd=21448>)
> ⏱ 2021-09-19 19:44:42 ^24229708-27-21379-21448


# 读书笔记

# 本书评论
