---
doc_type: weread-highlights-reviews
bookId: "26297916"
title: Kubernetes权威指南：从Docker到Kubernetes实践全接触（第4版）
reviewCount: 0
noteCount: 12
author: 龚正等
cover: https://cdn.weread.qq.com/weread/cover/14/YueWen_26297916/t6_YueWen_26297916.jpg
readingStatus: "2"
progress: 29%
readingTime: 0小时46分钟
readingDate: 2021-09-15
isbn: 9787121362354
lastReadDate: 2022-02-28

---
# 元数据
> [!abstract] Kubernetes权威指南：从Docker到Kubernetes实践全接触（第4版）
> - ![ Kubernetes权威指南：从Docker到Kubernetes实践全接触（第4版）|200](https://cdn.weread.qq.com/weread/cover/14/YueWen_26297916/t6_YueWen_26297916.jpg)
> - 书名： Kubernetes权威指南：从Docker到Kubernetes实践全接触（第4版）
> - 作者： 龚正等
> - 简介： Kubernetes是由谷歌开源的Docker容器集群管理系统，为容器化的应用提供了资源调度、部署运行、服务发现、扩容及缩容等一整套功能。本书从架构师、开发人员和运维人员的角度，阐述了Kubernetes的基本概念、实践指南、核心原理、开发指导、运维指南、新特性演进等内容，图文并茂、内容丰富、由浅入深、讲解全面；并围绕在生产环境中可能出现的问题，给出了大量的典型案例，比如安全配置方案、网络方案、共享存储方案、高可用方案及TroubleShooting技巧等，有很强的实战指导意义。本书内容随着Kubernetes的版本更新不断完善，目前涵盖了Kubernetes从1.0到1.14版本的主要特性，努力为Kubernetes用户提供全方位的Kubernetes技术指南。本书源码已上传至GitHub的kubeguide/K8sDefinitiveGuide-V4-Sourcecode目录，可自行下载本书源码进行练习。无论是对于软件工程师、测试工程师、运维工程师、软件架构师、技术经理，还是对于资深IT人士，本书都极具参考价值。
> - 出版时间： 2019-05-01 00:00:00
> - ISBN： 9787121362354
> - 分类： 计算机-理论知识
> - 出版社： 电子工业出版社
> - PC地址：https://weread.qq.com/web/reader/9fc329507191463c9fcee6d

# 高亮划线
## 第1章 Kubernetes入门

> 📌 [首先，它是一个全新的基于容器技术的分布式架构领先方案](<weread://bestbookmark?bookId=26297916&chapterUid=6&rangeStart=574&rangeEnd=600>)
> ⏱ 2022-02-28 10:47:14 ^26297916-6-574-600


> 📌 [正是由于站在Borg这个前辈的肩膀上，汲取了Borg过去十年间的经验与教训，所以Kubernetes一经开源就一鸣惊人，并迅速称霸容器领域。](<weread://bestbookmark?bookId=26297916&chapterUid=6&rangeStart=906&rangeEnd=976>)
> ⏱ 2022-02-28 10:44:12 ^26297916-6-906-976


> 📌 [我们不必再费心于负载均衡器的选型和部署实施问题，不必再考虑引入或自己开发一个复杂的服务治理框架，不必再头疼于服务监控和故障处理模块的开发](<weread://bestbookmark?bookId=26297916&chapterUid=6&rangeStart=1082&rangeEnd=1150>)
> ⏱ 2022-02-28 10:46:39 ^26297916-6-1082-1150


> 📌 [不论是用Java、Go、C++还是用Python编写的服务，都可以被映射为Kubernetes的Service（服务），并通过标准的TCP通信协议进行交互。](<weread://bestbookmark?bookId=26297916&chapterUid=6&rangeStart=1343&rangeEnd=1421>)
> ⏱ 2022-02-28 10:46:54 ^26297916-6-1343-1421


> 📌 [Kubernetes具有完备的集群管理能力，包括多层次的安全防护和准入机制、多租户应用支撑能力、透明的服务注册和服务发现机制、内建的智能负载均衡器、强大的故障发现和自我修复能力、服务滚动升级和在线扩容能力、可扩展的资源自动调度机制，以及多粒度的资源配额管理能力](<weread://bestbookmark?bookId=26297916&chapterUid=6&rangeStart=1552&rangeEnd=1682>)
> ⏱ 2022-02-28 10:44:44 ^26297916-6-1552-1682


> 📌 [在Kubernetes中，Service是分布式集群架构的核心，一个Service对象拥有如下关键特征。◎ 拥有唯一指定的名称（比如mysql-server）。◎ 拥有一个虚拟IP（Cluster IP、Service IP或VIP）和端口号。◎ 能够提供某种远程服务能力。◎ 被映射到提供这种服务能力的一组容器应用上。](<weread://bestbookmark?bookId=26297916&chapterUid=6&rangeStart=1928&rangeEnd=2204>)
> ⏱ 2022-02-28 10:47:27 ^26297916-6-1928-2204


> 📌 [Endpoint（IP+Port）访问点](<weread://bestbookmark?bookId=26297916&chapterUid=6&rangeStart=2370&rangeEnd=2390>)
> ⏱ 2022-02-28 10:49:53 ^26297916-6-2370-2390


> 📌 [Service（虚拟Cluster IP +Service Port）](<weread://bestbookmark?bookId=26297916&chapterUid=6&rangeStart=2409&rangeEnd=2444>)
> ⏱ 2022-02-28 10:50:05 ^26297916-6-2409-2444


> 📌 [容器提供了强大的隔离功能，所以有必要把为Service提供服务的这组进程放入容器中进行隔离。为此，Kubernetes设计了Pod对象，将每个服务进程都包装到相应的Pod中，使其成为在Pod中运行的一个容器（Container）。](<weread://bestbookmark?bookId=26297916&chapterUid=6&rangeStart=2641&rangeEnd=2756>)
> ⏱ 2022-02-28 10:51:02 ^26297916-6-2641-2756


> 📌 [该Service要作用于所有包含name=mysql Label的Pod。](<weread://bestbookmark?bookId=26297916&chapterUid=6&rangeStart=2938&rangeEnd=2975>)
> ⏱ 2022-02-28 10:51:44 ^26297916-6-2938-2975


> 📌 [Pod运行在一个被称为节点（Node）的环境中，这个节点既可以是物理机，也可以是私有云或者公有云中的一个虚拟机，通常在一个节点上运行几百个Pod](<weread://bestbookmark?bookId=26297916&chapterUid=6&rangeStart=3049&rangeEnd=3121>)
> ⏱ 2022-02-28 10:55:12 ^26297916-6-3049-3121


> 📌 [在每个Pod中都运行着一个特殊的被称为Pause的容器，其他容器则为业务容器，这些业务容器共享Pause容器的网络栈和Volume挂载卷，因此它们之间的通信和数据交换更为高效，在设计时我们可以充分利用这一特性将一组密切相关的服务进程放入同一个Pod中](<weread://bestbookmark?bookId=26297916&chapterUid=6&rangeStart=3125&rangeEnd=3250>)
> ⏱ 2022-02-28 10:55:32 ^26297916-6-3125-3250


# 读书笔记

# 本书评论
