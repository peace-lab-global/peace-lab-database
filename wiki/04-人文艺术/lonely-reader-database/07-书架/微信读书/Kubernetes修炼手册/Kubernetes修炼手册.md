---
doc_type: weread-highlights-reviews
bookId: "38153670"
title: Kubernetes修炼手册
reviewCount: 0
noteCount: 268
author: 奈吉尔·波尔顿
cover: https://cdn.weread.qq.com/weread/cover/5/YueWen_38153670/t6_YueWen_38153670.jpg
readingStatus: "2"
progress: 75%
readingTime: 10小时44分钟
readingDate: 2024-03-23
isbn: 9787115561091
lastReadDate: 2024-05-26

---
# 元数据
> [!abstract] Kubernetes修炼手册
> - ![ Kubernetes修炼手册|200](https://cdn.weread.qq.com/weread/cover/5/YueWen_38153670/t6_YueWen_38153670.jpg)
> - 书名： Kubernetes修炼手册
> - 作者： 奈吉尔·波尔顿
> - 简介： 本书是一本Kubernetes入门图书，共分为12章，涵盖了Kubernetes的基础知识，并附带了大量的配置案例。此外，还介绍了Kubernetes架构、构建Kubernetes集群、在Kubernetes上部署和管理应用程序、Kubernetes安全，以及云本地、微服务、容器化等术语的含义。本书在内容上不断进行充实和完善，可以帮助读者快速入门Kubernetes。本书适合系统管理员、开发人员，以及对Kubernetes感兴趣的初学者阅读。
> - 出版时间： 2021-05-01 00:00:00
> - ISBN： 9787115561091
> - 分类： 计算机-计算机综合
> - 出版社： 人民邮电出版社
> - PC地址：https://weread.qq.com/web/reader/faa3296072462dc6faa52bf

# 高亮划线
### 1.1 Kubernetes的背景

> 📌 [主要用于对容器化的云原生微服务应用进行编排。](<weread://bestbookmark?bookId=38153670&chapterUid=9&rangeStart=416&rangeEnd=438>)
> ⏱ 2024-03-23 08:40:37 ^38153670-9-416-438


> 📌 [编排器是一套部署和管理应用程序的系统。它能够部署应用，并动态地响应变化。](<weread://bestbookmark?bookId=38153670&chapterUid=9&rangeStart=609&rangeEnd=645>)
> ⏱ 2024-03-23 08:40:27 ^38153670-9-609-645


> 📌 [所谓容器化应用就是运行在容器中的应用。](<weread://bestbookmark?bookId=38153670&chapterUid=9&rangeStart=1018&rangeEnd=1037>)
> ⏱ 2024-03-23 08:40:24 ^38153670-9-1018-1037


> 📌 [容器是关于应用打包和运行方式的新的迭代，它更加快速、轻量，也比服务器或虚拟机更加适合现代的业务需求。](<weread://bestbookmark?bookId=38153670&chapterUid=9&rangeStart=1091&rangeEnd=1141>)
> ⏱ 2024-03-23 08:40:57 ^38153670-9-1091-1141


> 📌 [一个微服务应用，是指由许多小而专的服务组件，通过互相通信而组成的一套完整的业务系统。](<weread://bestbookmark?bookId=38153670&chapterUid=9&rangeStart=1811&rangeEnd=1853>)
> ⏱ 2024-03-23 08:46:53 ^38153670-9-1811-1853


> 📌 [每个微服务都可以由不同的团队负责研发和运维，可以拥有自己的发布节奏，并且独自进行扩缩容](<weread://bestbookmark?bookId=38153670&chapterUid=9&rangeStart=2123&rangeEnd=2166>)
> ⏱ 2024-03-23 08:47:21 ^38153670-9-2123-2166


> 📌 [扩缩容、故障自愈和在线升级](<weread://bestbookmark?bookId=38153670&chapterUid=9&rangeStart=2410&rangeEnd=2423>)
> ⏱ 2024-03-23 08:47:49 ^38153670-9-2410-2423

### 1.2 Kubernetes的诞生

> 📌 [slack.k8s.io是一个不错的用于沟通的Slack频道。](<weread://bestbookmark?bookId=38153670&chapterUid=10&rangeStart=1301&rangeEnd=1339>)
> ⏱ 2024-03-23 08:59:04 ^38153670-10-1301-1339


> 📌 [通常人们会使用Docker进行应用的开发，然后用Kubernetes在生产环境中对应用进行编排。](<weread://bestbookmark?bookId=38153670&chapterUid=10&rangeStart=1483&rangeEnd=1531>)
> ⏱ 2024-03-23 08:59:17 ^38153670-10-1483-1531


> 📌 [Docker是一种更加偏向底层的技术，它负责诸如启停容器的操作；而Kubernetes是一种更加偏向上层的技术，它注重集群范畴的管理，比如决定在哪个节点上运行容器、决定什么适合进行扩缩容或升级。](<weread://bestbookmark?bookId=38153670&chapterUid=10&rangeStart=1786&rangeEnd=1883>)
> ⏱ 2024-03-23 09:31:02 ^38153670-10-1786-1883


> 📌 [容器运行时接口（Container Runtime Interface, CRI）是Kubernetes用来与第三方容器运行时进行对接的标准化的抽象层。这样容器运行时与Kubernetes是解耦的，同时又能够以一种标准化的方式予以支持。](<weread://bestbookmark?bookId=38153670&chapterUid=10&rangeStart=2295&rangeEnd=2413>)
> ⏱ 2024-03-23 09:33:07 ^38153670-10-2295-2413


> 📌 [Containerd已经赶超Docker成为Kubernetes中最普遍使用的容器运行时。它实际上是Docker的精简版本，只保留了Kubernetes需要的部分。](<weread://bestbookmark?bookId=38153670&chapterUid=10&rangeStart=2596&rangeEnd=2678>)
> ⏱ 2024-03-23 09:33:33 ^38153670-10-2596-2678


> 📌 [然而需要明确的是，Kubernetes并非Borg或Omega的开源版本](<weread://bestbookmark?bookId=38153670&chapterUid=10&rangeStart=3449&rangeEnd=3485>)
> ⏱ 2024-03-23 09:36:58 ^38153670-10-3449-3485


> 📌 [Kubernetes（读作koo-ber-net-eez）一词来源于希腊语“舵手”——轮船的掌舵之人](<weread://bestbookmark?bookId=38153670&chapterUid=10&rangeStart=4122&rangeEnd=4172>)
> ⏱ 2024-03-23 09:41:08 ^38153670-10-4122-4172

### 1.3 云操作系统

> 📌 [Kubernetes已经成为部署和管理云原生应用的事实上的标准平台。从多种方面来看，它就类似于云上的操作系统（OS）](<weread://bestbookmark?bookId=38153670&chapterUid=11&rangeStart=375&rangeEnd=433>)
> ⏱ 2024-03-23 09:42:44 ^38153670-11-375-433


> 📌 [当在云上安装Kubernetes时，它会对云上的资源进行抽象，并对多种云原生微服务应用进行调度。](<weread://bestbookmark?bookId=38153670&chapterUid=11&rangeStart=564&rangeEnd=612>)
> ⏱ 2024-03-23 09:43:23 ^38153670-11-564-612


> 📌 [Kubernetes能够实现真正意义上的混合云，使用户跨越不同的公有云或私有云实现对负载的无缝迁移和均衡](<weread://bestbookmark?bookId=38153670&chapterUid=11&rangeStart=784&rangeEnd=836>)
> ⏱ 2024-03-23 11:31:17 ^38153670-11-784-836


> 📌 [一台典型的计算机是由CPU、RAM、存储和网络构成的](<weread://bestbookmark?bookId=38153670&chapterUid=11&rangeStart=1427&rangeEnd=1453>)
> ⏱ 2024-03-23 11:31:31 ^38153670-11-1427-1453


> 📌 [Kubernetes中的应用也是类似的。将应用打包成容器，声明其运行方式，然后交给Kubernetes来启动它们并保持其运行状态。Kubernetes同样也提供了丰富的用来检查运行状态的工具和API。特别好用。](<weread://bestbookmark?bookId=38153670&chapterUid=11&rangeStart=2163&rangeEnd=2268>)
> ⏱ 2024-03-23 11:31:12 ^38153670-11-2163-2268

### 2.1 Kubernetes概览

> 📌 [控制平面对外提供API，对内负责各节点的任务分配与调度，并在持久化存储中记录各节点的状态。应用服务就运行在每个节点上。](<weread://bestbookmark?bookId=38153670&chapterUid=14&rangeStart=618&rangeEnd=677>)
> ⏱ 2024-03-23 11:31:22 ^38153670-14-618-677


> 📌 [负责将这些应用组织起来并保持顺畅的运行，当出现一些特定事件或者变化时也要做出响应。](<weread://bestbookmark?bookId=38153670&chapterUid=14&rangeStart=1896&rangeEnd=1937>)
> ⏱ 2024-03-23 11:31:21 ^38153670-14-1896-1937


> 📌 [主节点负责管理整个集群，有时主节点也被称为头结点（head node）。这意味着主节点完成调度决策、监控集群、响应事件与集群变化等工作。因此通常将主节点称作控制平面（control plan）。](<weread://bestbookmark?bookId=38153670&chapterUid=14&rangeStart=2287&rangeEnd=2384>)
> ⏱ 2024-03-23 11:31:34 ^38153670-14-2287-2384


> 📌 [使用更高层面的控制面板将Pod在集群中部署，例如Deployment、DaemonSet、StatefulSet、CronJob等。](<weread://bestbookmark?bookId=38153670&chapterUid=14&rangeStart=2696&rangeEnd=2762>)
> ⏱ 2024-03-23 11:31:19 ^38153670-14-2696-2762


> 📌 [部署（Deployment）提供可扩展性和滚动更新，DaemonSet在集群的每个工作节点中都运行相应服务的实例，有状态应用部署于StatefulSet，同时那些需要不定期运行的临时任务则由定时任务（CronJob）来管理。](<weread://bestbookmark?bookId=38153670&chapterUid=14&rangeStart=2848&rangeEnd=2960>)
> ⏱ 2024-03-23 11:31:16 ^38153670-14-2848-2960

### 2.2 主节点与工作节点

> 📌 [一个Kubernetes集群由主节点（master）与工作节点（node）组成](<weread://bestbookmark?bookId=38153670&chapterUid=15&rangeStart=378&rangeEnd=473>)
> ⏱ 2024-03-23 11:31:11 ^38153670-15-378-473


> 📌 [一般来说，建议使用3或5个副本来完成一个主节点高可用性部署方案。](<weread://bestbookmark?bookId=38153670&chapterUid=15&rangeStart=1019&rangeEnd=1051>)
> ⏱ 2024-03-23 11:31:18 ^38153670-15-1019-1051


> 📌 [API Server（API服务）是Kubernetes的中央车站。所有组件之间的通信，都需要通过API Server来完成。](<weread://bestbookmark?bookId=38153670&chapterUid=15&rangeStart=1190&rangeEnd=1253>)
> ⏱ 2024-03-23 11:31:32 ^38153670-15-1190-1253


> 📌 [API Server对外通过HTTPS的方式提供了RESTful风格的API接口，读者上传YAML配置文件也是通过这种接口实现的](<weread://bestbookmark?bookId=38153670&chapterUid=15&rangeStart=1355&rangeEnd=1419>)
> ⏱ 2024-03-23 11:31:34 ^38153670-15-1355-1419


> 📌 [访问API Server的全部请求都必须经过授权与认证](<weread://bestbookmark?bookId=38153670&chapterUid=15&rangeStart=1617&rangeEnd=1644>)
> ⏱ 2024-03-23 11:31:13 ^38153670-15-1617-1644


> 📌 [在整个控制层中，只有集群存储是有状态（stateful）的部分，它持久化地存储了整个集群的配置与状态。](<weread://bestbookmark?bookId=38153670&chapterUid=15&rangeStart=1768&rangeEnd=1847>)
> ⏱ 2024-03-23 11:31:33 ^38153670-15-1768-1847


> 📌 [etcd认为一致性比可用性更加重要。这意味着etcd在出现脑裂的情况时，会停止为集群提供更新能力，来保证存储数据的一致性。](<weread://bestbookmark?bookId=38153670&chapterUid=15&rangeStart=2078&rangeEnd=2139>)
> ⏱ 2024-03-23 11:31:18 ^38153670-15-2078-2139


> 📌 [etcd使用业界流行的RAFT一致性算法来解决这个问题。](<weread://bestbookmark?bookId=38153670&chapterUid=15&rangeStart=2276&rangeEnd=2304>)
> ⏱ 2024-03-23 11:31:15 ^38153670-15-2276-2304


> 📌 [controller管理器实现了全部的后台控制循环，完成对集群的监控并对事件作出响应。](<weread://bestbookmark?bookId=38153670&chapterUid=15&rangeStart=2388&rangeEnd=2431>)
> ⏱ 2024-03-23 11:31:29 ^38153670-15-2388-2431


> 📌 [从整体上来看，调度器的职责就是通过监听API Server来启动新的工作任务，并将其分配到适合的且处于正常运行状态的节点中。](<weread://bestbookmark?bookId=38153670&chapterUid=15&rangeStart=3366&rangeEnd=3428>)
> ⏱ 2024-03-23 11:31:20 ^38153670-15-3366-3428


> 📌 [云controller管理器负责集成底层的公有云服务，例如实例、负载均衡以及存储等。](<weread://bestbookmark?bookId=38153670&chapterUid=15&rangeStart=4119&rangeEnd=4161>)
> ⏱ 2024-03-23 11:31:13 ^38153670-15-4119-4161


> 📌 [一个主节点由无数个负责特定功能的控制循环与服务组成，其中包括API Server、集群存储、controller管理器以及调度器。](<weread://bestbookmark?bookId=38153670&chapterUid=15&rangeStart=4370&rangeEnd=4435>)
> ⏱ 2024-03-23 11:31:15 ^38153670-15-4370-4435


> 📌 [Kubelet的一个重要职责就是负责监听API Server新分配的任务。每当其监听到一个任务时，Kubelet就会负责执行该任务，并维护与控制平面之间的一个通信频道，准备将执行结果反馈回去。](<weread://bestbookmark?bookId=38153670&chapterUid=15&rangeStart=5778&rangeEnd=5874>)
> ⏱ 2024-03-23 11:31:14 ^38153670-15-5778-5874


> 📌 [Kubelet需要一个容器运行时（container runtime）来执行依赖容器才能执行的任务，例如拉取镜像并启动或停止容器。](<weread://bestbookmark?bookId=38153670&chapterUid=15&rangeStart=6112&rangeEnd=6205>)
> ⏱ 2024-03-23 11:31:11 ^38153670-15-6112-6205


> 📌 [CRI屏蔽了Kubernetes内部运行机制，并向第三方容器运行时提供了文档化接口来接入。](<weread://bestbookmark?bookId=38153670&chapterUid=15&rangeStart=6325&rangeEnd=6370>)
> ⏱ 2024-03-23 11:31:21 ^38153670-15-6325-6370


> 📌 [kube-proxy运行在集群中的每个工作节点，负责本地集群网络。](<weread://bestbookmark?bookId=38153670&chapterUid=15&rangeStart=6848&rangeEnd=6881>)
> ⏱ 2024-03-23 11:33:48 ^38153670-15-6848-6881

### 2.3 Kubernetes DNS

> 📌 [每个Kubernetes集群都有自己内部的DNS服务](<weread://bestbookmark?bookId=38153670&chapterUid=16&rangeStart=403&rangeEnd=429>)
> ⏱ 2024-03-23 14:11:16 ^38153670-16-403-429


> 📌 [集群DNS服务有一个静态IP地址，并且这个IP地址集群总每个Pod上都是硬编码的](<weread://bestbookmark?bookId=38153670&chapterUid=16&rangeStart=471&rangeEnd=511>)
> ⏱ 2024-03-23 11:44:13 ^38153670-16-471-511


> 📌 [集群DNS是基于CoreDNS来实现的。](<weread://bestbookmark?bookId=38153670&chapterUid=16&rangeStart=662&rangeEnd=682>)
> ⏱ 2024-03-23 11:45:01 ^38153670-16-662-682

### 2.4 Kubernetes的应用打包

> 📌 [最常见的controller就是Deployment，它提供了可扩容、自愈与滚动升级等特性。](<weread://bestbookmark?bookId=38153670&chapterUid=17&rangeStart=908&rangeEnd=982>)
> ⏱ 2024-03-23 14:11:18 ^38153670-17-908-982

### 2.5 声明式模型与期望状态

> 📌 [需要使用哪个镜像、有多少副本需要运行、哪个网络端口需要监听，以及如何执行更新。](<weread://bestbookmark?bookId=38153670&chapterUid=18&rangeStart=1135&rangeEnd=1174>)
> ⏱ 2024-03-23 14:11:23 ^38153670-18-1135-1174


> 📌 [kubectl会将manifest文件通过HTTP POST请求发送到控制平面，通常HTTP服务使用的端口是443。](<weread://bestbookmark?bookId=38153670&chapterUid=18&rangeStart=1266&rangeEnd=1324>)
> ⏱ 2024-03-23 14:11:20 ^38153670-18-1266-1324


> 📌 [调度工作包括拉取镜像、启动容器、构建网络以及启动应用进程。](<weread://bestbookmark?bookId=38153670&chapterUid=18&rangeStart=1558&rangeEnd=1587>)
> ⏱ 2024-03-23 14:11:15 ^38153670-18-1558-1587


> 📌 [命令式模式是指用户需要指定一大串针对特定平台的命令来解决相应的问题。](<weread://bestbookmark?bookId=38153670&chapterUid=18&rangeStart=2114&rangeEnd=2148>)
> ⏱ 2024-03-23 14:11:20 ^38153670-18-2114-2148

### 2.6 Pod

> 📌 [用户无法直接在Kubernetes集群中运行一个容器，容器必须并且总是需要在Pod中才能运行。](<weread://bestbookmark?bookId=38153670&chapterUid=19&rangeStart=741&rangeEnd=788>)
> ⏱ 2024-03-23 14:11:22 ^38153670-19-741-788


> 📌 [在Kubernetes中会将包含了一组容器的事物称作Pod。](<weread://bestbookmark?bookId=38153670&chapterUid=19&rangeStart=993&rangeEnd=1051>)
> ⏱ 2024-03-23 14:11:14 ^38153670-19-993-1051


> 📌 [Pod就是为用户在宿主机操作系统中划出有限的一部分特定区域，构建一个网络栈，创建一组内核命名空间，并且在其中运行一个或者多个容器，这就是Pod。](<weread://bestbookmark?bookId=38153670&chapterUid=19&rangeStart=1859&rangeEnd=1931>)
> ⏱ 2024-03-23 14:11:19 ^38153670-19-1859-1931


> 📌 [如果容器间并不存在如此紧密的关系，则更好的方式是将容器封装到不同的Pod，通过网络以松耦合的方式来运行](<weread://bestbookmark?bookId=38153670&chapterUid=19&rangeStart=2656&rangeEnd=2707>)
> ⏱ 2024-03-23 14:11:21 ^38153670-19-2656-2707


> 📌 [当然这样也会导致大量的未加密的网络流量产生。读者在使用时，最好考虑通过服务网格来完成Pod与应用服务间的加密。](<weread://bestbookmark?bookId=38153670&chapterUid=19&rangeStart=2736&rangeEnd=2791>)
> ⏱ 2024-03-23 14:11:21 ^38153670-19-2736-2791


> 📌 [多容器Pod仅适用于那种两个的确是不同容器但又需要共享资源的场景](<weread://bestbookmark?bookId=38153670&chapterUid=19&rangeStart=2964&rangeEnd=2996>)
> ⏱ 2024-03-23 14:11:12 ^38153670-19-2964-2996


> 📌 [尽管新启动的Pod看起来跟原来的Pod完全一样，本质上却并不是同一个。这是一个有全新的ID与IP地址的Pod。](<weread://bestbookmark?bookId=38153670&chapterUid=19&rangeStart=3688&rangeEnd=3743>)
> ⏱ 2024-03-23 14:11:23 ^38153670-19-3688-3743

### 2.7 Deployment

> 📌 [上层的控制器包括Deployment、DaemonSet以及StatefulSet。](<weread://bestbookmark?bookId=38153670&chapterUid=20&rangeStart=406&rangeEnd=532>)
> ⏱ 2024-03-23 14:11:15 ^38153670-20-406-532


> 📌 [Deployment是对Pod的更高一层的封装，除Pod之外，还提供了如扩缩容管理、不停机更新以及版本控制等其他特性。](<weread://bestbookmark?bookId=38153670&chapterUid=20&rangeStart=565&rangeEnd=624>)
> ⏱ 2024-03-23 14:11:24 ^38153670-20-565-624

### 2.8 服务与稳定的网络

> 📌 [Service为一组Pod提供了可靠且稳定的网络。](<weread://bestbookmark?bookId=38153670&chapterUid=21&rangeStart=803&rangeEnd=828>)
> ⏱ 2024-03-23 14:11:13 ^38153670-21-803-828


> 📌 [Kubernetes Service提供了一个稳定的服务名称与IP地址，并且对于其下的两个Pod提供了请求级别的负载均衡机制。](<weread://bestbookmark?bookId=38153670&chapterUid=21&rangeStart=908&rangeEnd=971>)
> ⏱ 2024-03-23 14:11:11 ^38153670-21-908-971


> 📌 [DNS名称、IP地址与端口共同组成了其前端。在其后端实现了对一组Pod间的动态负载均衡](<weread://bestbookmark?bookId=38153670&chapterUid=21&rangeStart=1063&rangeEnd=1106>)
> ⏱ 2024-03-23 14:11:12 ^38153670-21-1063-1106


> 📌 [这就是Service的职责：一个稳定的网络终端，提供了基组动态Pod集合的TCP以及UDP负载均衡能力。](<weread://bestbookmark?bookId=38153670&chapterUid=21&rangeStart=1505&rangeEnd=1557>)
> ⏱ 2024-03-23 14:11:25 ^38153670-21-1505-1557


> 📌 [Service使用标签（label）与一个标签选择器（label selector）来决定应当将流量负载均衡到哪一个Pod集合](<weread://bestbookmark?bookId=38153670&chapterUid=21&rangeStart=1750&rangeEnd=1869>)
> ⏱ 2024-03-23 14:11:16 ^38153670-21-1750-1869


> 📌 [Service只会将流量路由到健康的Pod，这意味着如果Pod的健康检查失败，那么Pod就不会接收到任何流量。](<weread://bestbookmark?bookId=38153670&chapterUid=21&rangeStart=2799&rangeEnd=2854>)
> ⏱ 2024-03-23 14:11:17 ^38153670-21-2799-2854


> 📌 [Service为不稳定的Pod集合提供了稳定的IP地址以及DNS名称。](<weread://bestbookmark?bookId=38153670&chapterUid=21&rangeStart=2899&rangeEnd=2934>)
> ⏱ 2024-03-23 14:11:18 ^38153670-21-2899-2934

### 2.9 总结

> 📌 [Pod是执行构建的最小单元。Deployment在Pod基础上增加了自愈、水平扩缩容与更新能力。而Service提供了稳定的网络与负载均能能力。](<weread://bestbookmark?bookId=38153670&chapterUid=22&rangeStart=841&rangeEnd=913>)
> ⏱ 2024-03-23 14:11:13 ^38153670-22-841-913

### 3.9 kubectl

> 📌 [kubectl是在进行Kubernetes管理的过程中使用的主要命令行工具。将kubectl看作Kubernetes的SSH有助于理解其作用。](<weread://bestbookmark?bookId=38153670&chapterUid=32&rangeStart=377&rangeEnd=448>)
> ⏱ 2024-03-23 14:19:58 ^38153670-32-377-448


> 📌 [作为主要的命令行工具，kubectl的次版本号与集群的次版本号的数字差距应不大于1。](<weread://bestbookmark?bookId=38153670&chapterUid=32&rangeStart=504&rangeEnd=546>)
> ⏱ 2024-03-23 14:20:06 ^38153670-32-504-546


> 📌 [kubectl的作用是将对用户友好的命令转换成API Server所能理解的JSON格式。它基于一个配置文件来决定将其POST到哪个集群的API Server。](<weread://bestbookmark?bookId=38153670&chapterUid=32&rangeStart=641&rangeEnd=744>)
> ⏱ 2024-03-23 14:22:19 ^38153670-32-641-744


> 📌 [kubectl的配置文件位于$HOME/.kube/config。](<weread://bestbookmark?bookId=38153670&chapterUid=32&rangeStart=776&rangeEnd=832>)
> ⏱ 2024-03-23 14:22:27 ^38153670-32-776-832

### 4.1 Pod原理

> 📌 [在Kubernetes的世界中，最小单元是Pod。因此，在Kubernetes中部署应用即在Pod中进行应用的部署。](<weread://bestbookmark?bookId=38153670&chapterUid=35&rangeStart=563&rangeEnd=621>)
> ⏱ 2024-03-23 14:28:58 ^38153670-35-563-621


> 📌 [第3章提到，Pod中托管了一个或多个容器。从“规格”的角度来看，Pod介于容器和VM之间——它比容器大，又远小于VM。更确切地说，一个Pod就是由一个或多个容器共享的运行环境。](<weread://bestbookmark?bookId=38153670&chapterUid=35&rangeStart=1160&rangeEnd=1274>)
> ⏱ 2024-03-23 14:29:32 ^38153670-35-1160-1274


> 📌 [而对于多容器Pod来说，其中一个“以应用为中心”的使用场景，就是用于承载被共同调度的紧耦合的工作负载。比如，集群中共享内存的两个容器，在被调度到不同的节点上时将无法正常运行的情况。通过将两个容器置于同一个Pod中，可以确保它们被调度到同一个节点，并且共享同样的执行环境。](<weread://bestbookmark?bookId=38153670&chapterUid=35&rangeStart=1387&rangeEnd=1522>)
> ⏱ 2024-03-23 14:33:13 ^38153670-35-1387-1522


> 📌 [一般来说，在微服务的设计模式中应当分离需求点，意思就是一个容器实现一个需求点。](<weread://bestbookmark?bookId=38153670&chapterUid=35&rangeStart=2033&rangeEnd=2072>)
> ⏱ 2024-03-23 14:33:42 ^38153670-35-2033-2072


> 📌 [多容器Pod的使用场景包括：两个容器需要共享内存或卷（volume）](<weread://bestbookmark?bookId=38153670&chapterUid=35&rangeStart=2542&rangeEnd=2576>)
> ⏱ 2024-03-23 14:38:48 ^38153670-35-2542-2576


> 📌 [实现卷共享的最简单的方式就是使两个容器运行在同一个Pod中。这可以确保它们总是运行在同一个节点上，并共享同样的执行环境（包括卷）。](<weread://bestbookmark?bookId=38153670&chapterUid=35&rangeStart=2811&rangeEnd=2876>)
> ⏱ 2024-03-23 14:38:30 ^38153670-35-2811-2876


> 📌 [这些系统资源就是内核命名空间（kernel namespace）](<weread://bestbookmark?bookId=38153670&chapterUid=35&rangeStart=4051&rangeEnd=4083>)
> ⏱ 2024-03-23 14:43:59 ^38153670-35-4051-4083


> 📌 [每个Pod会创建其自己的网络命名空间。其中包括一个IP地址、一组TCP和UDP端口范围，以及一个路由表。](<weread://bestbookmark?bookId=38153670&chapterUid=35&rangeStart=4426&rangeEnd=4478>)
> ⏱ 2024-03-23 14:44:13 ^38153670-35-4426-4478


> 📌 [Pod中的每个容器都共享Pod的整个网络命名空间——IP地址、localhost适配器、端口范围、路由表等。](<weread://bestbookmark?bookId=38153670&chapterUid=35&rangeStart=4848&rangeEnd=4925>)
> ⏱ 2024-03-23 14:45:39 ^38153670-35-4848-4925


> 📌 [Pod持有所有的命名空间，并被Pod中的所有容器继承和共享。](<weread://bestbookmark?bookId=38153670&chapterUid=35&rangeStart=5008&rangeEnd=5038>)
> ⏱ 2024-03-23 14:45:48 ^38153670-35-5008-5038


> 📌 [Pod内通信——属于同一个Pod的两个容器间的通信—可以借助Pod的localhost接口实现](<weread://bestbookmark?bookId=38153670&chapterUid=35&rangeStart=5678&rangeEnd=5748>)
> ⏱ 2024-03-23 14:47:44 ^38153670-35-5678-5748


> 📌 [每个容器都有其自己的端口，同一个Pod中的容器不能使用同一个端口。](<weread://bestbookmark?bookId=38153670&chapterUid=35&rangeStart=6017&rangeEnd=6050>)
> ⏱ 2024-03-23 14:47:54 ^38153670-35-6017-6050


> 📌 [Kubernetes中的所有都是基于Pod的，Pod被部署、Pod获取IP、Pod拥有所有的命名空间，等等。Pod即是Kubernetes的核心。](<weread://bestbookmark?bookId=38153670&chapterUid=35&rangeStart=6081&rangeEnd=6154>)
> ⏱ 2024-03-23 14:47:58 ^38153670-35-6081-6154


> 📌 [控制组（Control Group, CGroup）用于避免某个容器消耗掉节点上所有可用的CPU、RAM和IOPS。可以说是CGroup限制了资源的使用。](<weread://bestbookmark?bookId=38153670&chapterUid=35&rangeStart=6244&rangeEnd=6321>)
> ⏱ 2024-03-23 14:48:24 ^38153670-35-6244-6321


> 📌 [部署一个Pod是一种原子操作](<weread://bestbookmark?bookId=38153670&chapterUid=35&rangeStart=6606&rangeEnd=6620>)
> ⏱ 2024-03-23 15:10:28 ^38153670-35-6606-6620


> 📌 [也是在开发应用的时候应当注意不要保存Pod的状态（state）的原因，也是不应依赖Pod的IP的原因。单例的Pod是不可靠的！](<weread://bestbookmark?bookId=38153670&chapterUid=35&rangeStart=7778&rangeEnd=7841>)
> ⏱ 2024-03-24 19:56:08 ^38153670-35-7778-7841

### 4.2 Pod实战

> 📌 [apiVersion定义了两个属性：用来创建部署对象的API组和API版本](<weread://bestbookmark?bookId=38153670&chapterUid=36&rangeStart=1793&rangeEnd=1837>)
> ⏱ 2024-03-24 19:55:59 ^38153670-36-1793-1837


> 📌 [kind属性告诉Kubernetes要部署的对象类型。](<weread://bestbookmark?bookId=38153670&chapterUid=36&rangeStart=2717&rangeEnd=2751>)
> ⏱ 2024-03-24 19:56:12 ^38153670-36-2717-2751


> 📌 [metadata部分可以用来定义名称和标签（label）](<weread://bestbookmark?bookId=38153670&chapterUid=36&rangeStart=2894&rangeEnd=2929>)
> ⏱ 2024-03-24 19:56:09 ^38153670-36-2894-2929


> 📌 [简单来说，namespace可以用于从管理层面对集群进行逻辑上的划分。实际使用过程中，强烈建议使用namespace，不过，它并不能作为安全屏障来使用。](<weread://bestbookmark?bookId=38153670&chapterUid=36&rangeStart=2999&rangeEnd=3075>)
> ⏱ 2024-03-24 19:56:10 ^38153670-36-2999-3075


> 📌 [metadata中并未指定namespace，因此会使用default命名空间。不过在生产环境中，并不建议使用default命名空间。](<weread://bestbookmark?bookId=38153670&chapterUid=36&rangeStart=3266&rangeEnd=3386>)
> ⏱ 2024-03-24 19:56:15 ^38153670-36-3266-3386


> 📌 [spec部分中定义Pod所运行的容器。](<weread://bestbookmark?bookId=38153670&chapterUid=36&rangeStart=3428&rangeEnd=3454>)
> ⏱ 2024-03-24 19:56:14 ^38153670-36-3428-3454


> 📌 [清单文件：共情即代码](<weread://bestbookmark?bookId=38153670&chapterUid=36&rangeStart=3740&rangeEnd=3750>)
> ⏱ 2024-03-24 19:56:13 ^38153670-36-3740-3750


> 📌 [Kubelet进程是Kubernetes在节点上的代理（agent）程序。](<weread://bestbookmark?bookId=38153670&chapterUid=36&rangeStart=5322&rangeEnd=5359>)
> ⏱ 2024-03-24 19:56:06 ^38153670-36-5322-5359


> 📌 [一旦进入容器，就可以安装curl工具，并执行curl命令来获取在8080端口的进程上监听的数据。](<weread://bestbookmark?bookId=38153670&chapterUid=36&rangeStart=8978&rangeEnd=9095>)
> ⏱ 2024-03-24 19:55:55 ^38153670-36-8978-9095


> 📌 [Pod中有多个容器的情况，需要在执行kubectl exec命令时添加--container参数，通过给出容器名称来指定想要创建exec会话的容器。如果不指定，则会进入Pod的第一个容器中执行](<weread://bestbookmark?bookId=38153670&chapterUid=36&rangeStart=9990&rangeEnd=10132>)
> ⏱ 2024-03-24 19:55:59 ^38153670-36-9990-10132

### 4.3 总结

> 📌 [如果只是在集群中部署一个独立的Pod（不是通过controller部署的Pod），如果Pod所在的节点宕机，那么这个Pod不会被调度到其他的节点上。因此，绝大多数情况下应该借助更高阶的controller（Deployment和DaemonSet）来部署Pod。它们能够提供诸如自愈和回滚等能够真正发挥出Kubernetes威力的特性。](<weread://bestbookmark?bookId=38153670&chapterUid=37&rangeStart=898&rangeEnd=1066>)
> ⏱ 2024-03-24 19:56:11 ^38153670-37-898-1066

### 5.1 Deployment原理

> 📌 [一个Deployment对象只能管理一个Pod模板](<weread://bestbookmark?bookId=38153670&chapterUid=39&rangeStart=794&rangeEnd=819>)
> ⏱ 2024-03-24 19:56:07 ^38153670-39-794-819


> 📌 [Deployment在底层利用了另一种名为ReplicaSet的对象](<weread://bestbookmark?bookId=38153670&chapterUid=39&rangeStart=1093&rangeEnd=1127>)
> ⏱ 2024-03-24 19:55:56 ^38153670-39-1093-1127


> 📌 [Deployment使用ReplicaSet来提供自愈和扩缩容能力。](<weread://bestbookmark?bookId=38153670&chapterUid=39&rangeStart=1194&rangeEnd=1228>)
> ⏱ 2024-03-24 19:55:53 ^38153670-39-1194-1228


> 📌 [可以理解为Deployment管理ReplicaSet，ReplicaSet管理Pod](<weread://bestbookmark?bookId=38153670&chapterUid=39&rangeStart=1550&rangeEnd=1593>)
> ⏱ 2024-03-24 19:56:04 ^38153670-39-1550-1593


> 📌 [如果Deployment管理的Pod出现故障，那么它会被替换掉——自愈](<weread://bestbookmark?bookId=38153670&chapterUid=39&rangeStart=1874&rangeEnd=1909>)
> ⏱ 2024-03-24 19:55:52 ^38153670-39-1874-1909


> 📌 [如果Deployment管理的Pod承担的负载增加，那么可以轻松地扩展同样的Pod来处理负载——扩容。](<weread://bestbookmark?bookId=38153670&chapterUid=39&rangeStart=1937&rangeEnd=1988>)
> ⏱ 2024-03-24 19:55:51 ^38153670-39-1937-1988


> 📌 [●期望状态（desired state）。●当前状态（current state / actual state / observed state）。●声明式模型（declarative model](<weread://bestbookmark?bookId=38153670&chapterUid=39&rangeStart=2269&rangeEnd=2419>)
> ⏱ 2024-03-24 19:56:11 ^38153670-39-2269-2419


> 📌 [声明式模型只关注最终结果——告诉Kubernetes我们想要的什么。命令式模型则包含达成最终结果所需的一系列命令——告诉Kubernetes如何来实现。以下两个简单的例子有助于理解。](<weread://bestbookmark?bookId=38153670&chapterUid=39&rangeStart=2687&rangeEnd=2804>)
> ⏱ 2024-03-24 19:56:05 ^38153670-39-2687-2804


> 📌 [声明式：我想要一个能够供10个人享用的巧克力蛋糕。●命令式：开车去商店；购买鸡蛋、牛奶、面粉、可可粉等；开车回家；打开烤箱；混合食材；放入烤盘；把烤盘放入烤箱待30min；从烤箱中取出并关闭烤箱；加糖衣。](<weread://bestbookmark?bookId=38153670&chapterUid=39&rangeStart=2831&rangeEnd=2959>)
> ⏱ 2024-03-24 19:56:01 ^38153670-39-2831-2959


> 📌 [5个在80端口监听的前端Pod的副本，以及2个在27017端口监听的后端Pod的副本。这是期望的状态](<weread://bestbookmark?bookId=38153670&chapterUid=39&rangeStart=3264&rangeEnd=3314>)
> ⏱ 2024-03-24 19:56:01 ^38153670-39-3264-3314


> 📌 [Kubernetes还会通过定时检测的机制来判断运行状态是否正常——当前状态是否与期望状态一致。](<weread://bestbookmark?bookId=38153670&chapterUid=39&rangeStart=3471&rangeEnd=3519>)
> ⏱ 2024-03-24 19:55:58 ^38153670-39-3471-3519


> 📌 [Kubernetes支持两种模型，不过更加青睐于声明式模型。](<weread://bestbookmark?bookId=38153670&chapterUid=39&rangeStart=3892&rangeEnd=3922>)
> ⏱ 2024-03-24 19:56:02 ^38153670-39-3892-3922


> 📌 [期望状态能够实现的基础是底层调谐循环（reconciliation loop，也称作control loop）的概念。](<weread://bestbookmark?bookId=38153670&chapterUid=39&rangeStart=3997&rangeEnd=4056>)
> ⏱ 2024-03-24 19:56:09 ^38153670-39-3997-4056


> 📌 [每次创建一个Deployment，都会自动生成一个管理Pod的ReplicaSet。](<weread://bestbookmark?bookId=38153670&chapterUid=39&rangeStart=4841&rangeEnd=4883>)
> ⏱ 2024-03-24 19:56:03 ^38153670-39-4841-4883


> 📌 [最佳实践是，不要直接管理ReplicaSet，而应仅与Deployment打交道，让Deployment自行管理ReplicaSet。](<weread://bestbookmark?bookId=38153670&chapterUid=39&rangeStart=4938&rangeEnd=5005>)
> ⏱ 2024-03-24 19:56:03 ^38153670-39-4938-5005


> 📌 [旧版的ReplicaSet已经暂停并且不再管理任何Pod。然而，仍然保留了所有的配置信息。这使回滚到前一版本成为可能。](<weread://bestbookmark?bookId=38153670&chapterUid=39&rangeStart=6468&rangeEnd=6527>)
> ⏱ 2024-03-24 19:56:00 ^38153670-39-6468-6527


> 📌 [回滚与滚动升级的过程正好相反：启用旧的ReplicaSet，停用当前的ReplicaSet。就是这么简单。](<weread://bestbookmark?bookId=38153670&chapterUid=39&rangeStart=6553&rangeEnd=6606>)
> ⏱ 2024-03-24 19:55:57 ^38153670-39-6553-6606


> 📌 [启动阶段的监测（startup probe）、就绪状态的监测（readiness probe），以及运行状态的监测（liveness probe）来监控Pod的健康状态](<weread://bestbookmark?bookId=38153670&chapterUid=39&rangeStart=6961&rangeEnd=7045>)
> ⏱ 2024-03-24 19:56:13 ^38153670-39-6961-7045

### 5.2 如何创建一个Deployment

> 📌 [Deployment会自动创建相对应的ReplicaSet。可使用如下的kubectl命令予以验证。](<weread://bestbookmark?bookId=38153670&chapterUid=40&rangeStart=3493&rangeEnd=3566>)
> ⏱ 2024-03-23 18:26:22 ^38153670-40-3493-3566


> 📌 [ReplicaSet的名称其实是Deployment的名称与一个hash值的拼接](<weread://bestbookmark?bookId=38153670&chapterUid=40&rangeStart=3813&rangeEnd=3853>)
> ⏱ 2024-03-23 18:26:32 ^38153670-40-3813-3853


> 📌 [Pod模板部分（spec.template下的所有内容](<weread://bestbookmark?bookId=38153670&chapterUid=40&rangeStart=3873&rangeEnd=3923>)
> ⏱ 2024-03-23 18:26:42 ^38153670-40-3873-3923


> 📌 [Service对象能够为这一组Pod提供一个固定的DNS域名或IP地址就够了](<weread://bestbookmark?bookId=38153670&chapterUid=40&rangeStart=4193&rangeEnd=4231>)
> ⏱ 2024-03-23 18:32:00 ^38153670-40-4193-4231


> 📌 [.在集群内部，通过DNS名称hello-svc和端口8080访问。2.在集群外部，通过集群任一节点和端口号30001访问](<weread://bestbookmark?bookId=38153670&chapterUid=40&rangeStart=4955&rangeEnd=5110>)
> ⏱ 2024-03-23 18:34:40 ^38153670-40-4955-5110


> 📌 [使用minikube ip命令来获取Minikube的IP地址。](<weread://bestbookmark?bookId=38153670&chapterUid=40&rangeStart=5607&rangeEnd=5662>)
> ⏱ 2024-03-23 18:35:15 ^38153670-40-5607-5662

### 5.3 执行滚动升级

> 📌 [spec.minReady Seconds，它的值被设置为10，也就是告诉Kubernetes每个Pod的更新动作之间间隔10s](<weread://bestbookmark?bookId=38153670&chapterUid=41&rangeStart=1752&rangeEnd=1846>)
> ⏱ 2024-03-23 18:37:17 ^38153670-41-1752-1846


> 📌 [●不允许出现比期望状态指定的Pod数量多超过一个的情况（maxSure:1）。](<weread://bestbookmark?bookId=38153670&chapterUid=41&rangeStart=2196&rangeEnd=2258>)
> ⏱ 2024-03-23 18:37:44 ^38153670-41-2196-2258


> 📌 [在本例中，期望状态是Pod数量为10个副本，那么maxSure:1的意思是在更新过程中，Pod数量不能超过11个，而maxUnavailable:1的意思是不能少于9个。导致的结果就是，在滚动更新的过程中，最多只能同时更新两个Pod（11减9）。](<weread://bestbookmark?bookId=38153670&chapterUid=41&rangeStart=2284&rangeEnd=2453>)
> ⏱ 2024-03-23 18:37:39 ^38153670-41-2284-2453

### 5.4 执行回滚操作

> 📌 [由于当时使用了--record参数，因此Kubernetes会维护该Deployment的版本历史记录。](<weread://bestbookmark?bookId=38153670&chapterUid=42&rangeStart=438&rangeEnd=513>)
> ⏱ 2024-03-24 19:56:05 ^38153670-42-438-513


> 📌 [在实际操作中，执行这样的回滚操作之后，应当手动更新YAML文件，以便正确反映回滚操作带来的变化。](<weread://bestbookmark?bookId=38153670&chapterUid=42&rangeStart=3393&rangeEnd=3441>)
> ⏱ 2024-03-24 19:56:07 ^38153670-42-3393-3441

## 第6章 Kubernetes Service

> 📌 [尽管Deployment有种种优点，仍有一点问题未解决——毕竟我们不能仅仅依靠各Pod的IP来访问它们。这时候就需要Kubernetes的Service对象出马了——它能够为一组动态的Pod提供稳定可靠的网络管理能力。](<weread://bestbookmark?bookId=38153670&chapterUid=44&rangeStart=483&rangeEnd=592>)
> ⏱ 2024-03-24 19:56:34 ^38153670-44-483-592

### 6.1 要点前瞻

> 📌 [Pod的IP地址是不可靠的。在某个Pod失效之后，它会被一个拥有新的IP的Pod代替。Deployment扩容也会引入拥有新IP的Pod；而缩容则会删除Pod。这会导致大量的IP流失，因而Pod的IP地址是不可靠的。](<weread://bestbookmark?bookId=38153670&chapterUid=45&rangeStart=391&rangeEnd=499>)
> ⏱ 2024-03-24 19:56:44 ^38153670-45-391-499


> 📌 [一个Kubernetes Service是指我们在部署文件中定义的API中的一个REST对象，最终需要POST到API Server。其次，每一个Service都拥有固定的IP地址、固定的DNS名称，以及固定的端口。最后，Service利用Label来动态选择将流量转发至哪些Pod。](<weread://bestbookmark?bookId=38153670&chapterUid=45&rangeStart=677&rangeEnd=871>)
> ⏱ 2024-03-24 19:57:36 ^38153670-45-677-871

### 6.2 原理

> 📌 [直接与独立的Pod进行通信是不明智的，因为这些Pod可能在进行扩容、升级、回滚或发生故障等过程中失效。](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=463&rangeEnd=514>)
> ⏱ 2024-03-24 20:00:27 ^38153670-46-463-514


> 📌 [这个Service可以将各个Pod与客户端一侧，通过固定的IP、DNS和端口连接起来。同时还可以对请求进行负载均衡。](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=773&rangeEnd=831>)
> ⏱ 2024-03-24 20:00:38 ^38153670-46-773-831


> 📌 [Service与Pod之间是通过Label和Label筛选器（selector）松耦合在一起的。Deployment和Pod之间也是通过这种方式进行关联的，这种松耦合方式是Kubernetes具备足够的灵活性的关键](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=1372&rangeEnd=1479>)
> ⏱ 2024-03-24 20:01:32 ^38153670-46-1372-1479


> 📌 [对于Service与Pod的关联关系来说，所有匹配的Pod必须拥有Service Label筛选器中定义的所有Label。](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=1923&rangeEnd=1984>)
> ⏱ 2024-03-24 20:03:09 ^38153670-46-1923-1984


> 📌 [被匹配的Pod要拥有Service所查找的所有Label。](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=2461&rangeEnd=2490>)
> ⏱ 2024-03-24 21:48:11 ^38153670-46-2461-2490


> 📌 [其中的匹配关系是通过Label筛选器和名为Endpoint对象的结构共同完成的。](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=4255&rangeEnd=4295>)
> ⏱ 2024-03-25 22:09:49 ^38153670-46-4255-4295


> 📌 [整个Endpoint对象其实就是一个动态的列表，其中包含集群中所有的匹配Service Label筛选器的健康Pod。](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=4359&rangeEnd=4418>)
> ⏱ 2024-03-25 22:10:03 ^38153670-46-4359-4418


> 📌 [当Service需要将流量转发到Pod的时候，就会到Endpoint对象中最新的Pod的列表中进行查找。](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=4572&rangeEnd=4624>)
> ⏱ 2024-03-25 22:09:57 ^38153670-46-4572-4624


> 📌 [当要通过Service转发流量到Pod时，通常会先在集群的内部DNS中查询Service的IP地址](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=4650&rangeEnd=4699>)
> ⏱ 2024-03-25 22:09:54 ^38153670-46-4650-4699


> 📌 [Kubernetes原生应用（知悉Kubernetes集群并且能够访问Kubernetes API的应用）是可以直接查询Endpoint API，而无须查找DNS和使用Service IP的。](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=4736&rangeEnd=4832>)
> ⏱ 2024-03-25 22:10:04 ^38153670-46-4736-4832


> 📌 [ClusterIP Service拥有固定的IP地址和端口号，并且仅能够从集群内部访问得到](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=5049&rangeEnd=5094>)
> ⏱ 2024-03-25 22:10:02 ^38153670-46-5049-5094


> 📌 [总之，ClusterIP与对应的Service名称一起被注册在集群内部的DNS服务中。集群中的所有Pod都“知道”集群的DNS服务，故而所有的Pod都能够解析Service名称。](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=5224&rangeEnd=5313>)
> ⏱ 2024-03-25 22:09:55 ^38153670-46-5224-5313


> 📌 [集群中的IPTABLES或IPVS规则将确保发送至ClusterIP的流量被正确路由至相应的Pod。](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=5608&rangeEnd=5658>)
> ⏱ 2024-03-25 22:09:56 ^38153670-46-5608-5658


> 📌 [只要Pod（应用的微服务）知道Service的名称，就能够解析对应的ClusterIP，进而连接到所需的Pod。](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=5689&rangeEnd=5745>)
> ⏱ 2024-03-25 22:09:51 ^38153670-46-5689-5745


> 📌 [NodePort Service](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=5935&rangeEnd=5951>)
> ⏱ 2024-03-25 22:09:59 ^38153670-46-5935-5951


> 📌 [ClusterIP是默认的Service类型，并且它会在集群DNS中注册一个DNS名称、一个虚拟IP和端口号。而NodePort Service在此基础上增加了另一个端口，这个用来从集群外部访问到Service的端口叫作NodePort。](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=6011&rangeEnd=6130>)
> ⏱ 2024-03-25 22:09:58 ^38153670-46-6011-6130


> 📌 [此外，也可以从集群外部，通过发送请求到集群中的任何一个节点的IP上的端口30050来访问它。](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=6466&rangeEnd=6535>)
> ⏱ 2024-03-25 22:10:03 ^38153670-46-6466-6535


> 📌 [从集群外部，到达集群中的任何一个节点的NodePort的流量都可以直接到达应用（Pod）。](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=6674&rangeEnd=6719>)
> ⏱ 2024-03-25 22:10:05 ^38153670-46-6674-6719


> 📌 [①步，来自一个外部客户端的请求到达Node2的30050端](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=6822&rangeEnd=6874>)
> ⏱ 2024-03-25 22:10:00 ^38153670-46-6822-6874


> 📌 [请求被转发至Service对象（即使Node2上压根没有运行该Service关联的Pod）。](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=6880&rangeEnd=6926>)
> ⏱ 2024-03-25 22:09:58 ^38153670-46-6880-6926


> 📌 [Kubernetes还有其他类型的Service，比如LoadBalancer和ExternalName。](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=7325&rangeEnd=7378>)
> ⏱ 2024-03-25 22:04:09 ^38153670-46-7325-7378


> 📌 [ExternalName Service能够将流量路由至Kubernetes集群之外的系统中去](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=7677&rangeEnd=7724>)
> ⏱ 2024-03-25 22:09:49 ^38153670-46-7677-7724


> 📌 [基于DNS的服务发现需要DNS集群插件（cluster-add-on）——它其实就是Kubernetes的DNS原生服务的另一种说法。](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=7977&rangeEnd=8044>)
> ⏱ 2024-03-25 22:09:47 ^38153670-46-7977-8044


> 📌 [Service的核心作用就是为Pod提供稳定的网络连接。除此之外，还提供负载均衡和从集群外部访问Pod的途径。](<weread://bestbookmark?bookId=38153670&chapterUid=46&rangeStart=8769&rangeEnd=8824>)
> ⏱ 2024-03-25 22:10:01 ^38153670-46-8769-8824

### 6.3 Service实战

> 📌 [Selector是Service的Label筛选器中定义的一系列Label。●IP是Service的终身内部ClusterIP（VIP）。●Port是Service在集群内部监听的端口。●TargetPort是应用正在监听的端口。●NodePort是可在集群外部访问该Service的端口。●Endpoints是当前能够匹配该Service的Label筛选器的所有健康Pod的IP的动态列表。](<weread://bestbookmark?bookId=38153670&chapterUid=47&rangeStart=3197&rangeEnd=3645>)
> ⏱ 2024-04-01 14:48:47 ^38153670-47-3197-3645


> 📌 [必须知道集群中至少一个节点的IP地址，如果是通过互联网提供服务，那么就需要一个可以在公网路由到的IP。](<weread://bestbookmark?bookId=38153670&chapterUid=47&rangeStart=3741&rangeEnd=3792>)
> ⏱ 2024-03-25 22:09:54 ^38153670-47-3741-3792


> 📌 [默认情况下，集群范围的端口（NodePort）是介于30000～32767之间的。](<weread://bestbookmark?bookId=38153670&chapterUid=47&rangeStart=4295&rangeEnd=4382>)
> ⏱ 2024-03-25 22:09:48 ^38153670-47-4295-4382


> 📌 [nodePort的值表示对外部请求监听30001端口。targetPort的值则是Service后端应用的端口，用来让Kubernetes将流量转发至Pod的8080端口。另外，还指定了所使用的协议为TCP（默认值）。](<weread://bestbookmark?bookId=38153670&chapterUid=47&rangeStart=5755&rangeEnd=5963>)
> ⏱ 2024-03-25 22:09:51 ^38153670-47-5755-5963


> 📌 [ClusterIP。这是默认的类型，这种Service面向集群内部有固定的IP地址。但是在集群外是不可访问的。](<weread://bestbookmark?bookId=38153670&chapterUid=47&rangeStart=6360&rangeEnd=6422>)
> ⏱ 2024-03-25 22:09:56 ^38153670-47-6360-6422


> 📌 [NodePort。它在ClusterIP的基础之上增加了一个集群范围的TCP或UDP的端口，从而使Service可以从集群外部访问。](<weread://bestbookmark?bookId=38153670&chapterUid=47&rangeStart=6465&rangeEnd=6538>)
> ⏱ 2024-03-25 22:09:53 ^38153670-47-6465-6538


> 📌 [LoadBalancer。这种Service基于NodePort，并且集成了基于云的负载均衡器。](<weread://bestbookmark?bookId=38153670&chapterUid=47&rangeStart=6581&rangeEnd=6636>)
> ⏱ 2024-03-25 22:10:00 ^38153670-47-6581-6636


> 📌 [我们将Service作为一个NodePort暴露在整个集群的30001端口。从而可以通过浏览器输入任意一个节点的IP以及端口30001来访问该Service，及其代理的Pod。当然，我们要确保所连接的节点的IP是可达的，并且防火墙和其他安全规则是放开的。](<weread://bestbookmark?bookId=38153670&chapterUid=47&rangeStart=8178&rangeEnd=8351>)
> ⏱ 2024-03-25 22:09:50 ^38153670-47-8178-8351


> 📌 [每一个Service都有一个与其同名的Endpoint对象。这个对象维护着所有与该Service匹配的动态的Pod列表。](<weread://bestbookmark?bookId=38153670&chapterUid=47&rangeStart=8760&rangeEnd=8820>)
> ⏱ 2024-03-25 22:09:52 ^38153670-47-8760-8820

### 6.4 实例

> 📌 [有一个Service筛选的是能够同时匹配app=biz1和zone=prod的Pod](<weread://bestbookmark?bookId=38153670&chapterUid=48&rangeStart=649&rangeEnd=737>)
> ⏱ 2024-04-01 14:45:25 ^38153670-48-649-737


> 📌 [Service是能够对两个版本（version=4.1和version=4.2）的应用进行负载均衡的](<weread://bestbookmark?bookId=38153670&chapterUid=48&rangeStart=1347&rangeEnd=1443>)
> ⏱ 2024-04-01 14:45:53 ^38153670-48-1347-1443


> 📌 [当确认新版本没有问题之后，可以通过对Service的Label筛选器追加version=4.2来强制所有的流量转向新版本](<weread://bestbookmark?bookId=38153670&chapterUid=48&rangeStart=1524&rangeEnd=1607>)
> ⏱ 2024-04-01 14:47:14 ^38153670-48-1524-1607

### 6.5 总结

> 📌 [Service能够为部署在Kubernetes中的应用提供稳定可靠的网络访问方式。此外，还能够进行负载均衡，并让应用为外部世界（Kubernetes集群之外）提供服务。](<weread://bestbookmark?bookId=38153670&chapterUid=49&rangeStart=377&rangeEnd=461>)
> ⏱ 2024-04-01 14:53:04 ^38153670-49-377-461


> 📌 [推荐采用声明式的方式来使用Service。](<weread://bestbookmark?bookId=38153670&chapterUid=49&rangeStart=644&rangeEnd=665>)
> ⏱ 2024-04-01 14:54:44 ^38153670-49-644-665

### 7.1 快速入门

> 📌 [应用运行在容器中，而容器运行在Pod中。每一个Kubernetes的Pod都拥有唯一的IP地址，所有的Pod都通过被称为Pod网络的平面网络（flat network）互相连接。不过，Pod的生命周期可能是短暂的。换句话说，它们可能随时被创建或删除，是不可靠的。比如，扩容、滚动升级、回滚和故障都可能导致Pod从网络中被添加或删除。](<weread://bestbookmark?bookId=38153670&chapterUid=51&rangeStart=374&rangeEnd=540>)
> ⏱ 2024-04-01 14:56:52 ^38153670-51-374-540


> 📌 [鉴于Pod这种天生不稳定的特性，Kubernetes通过使用Service对象来为一组Pod提供固定的名称、IP地址和端口。客户端通过连接Service对象，来进一步以负载均衡的方式连接到目标Pod。](<weread://bestbookmark?bookId=38153670&chapterUid=51&rangeStart=566&rangeEnd=666>)
> ⏱ 2024-04-01 14:58:38 ^38153670-51-566-666


> 📌 [现代的云原生应用由多个独立的微服务协同合作而成。为了便于通力合作，这些微服务需要能够互相发现和连接。这时候就需要服务发现（Service discovery）功能出场了。](<weread://bestbookmark?bookId=38153670&chapterUid=51&rangeStart=885&rangeEnd=970>)
> ⏱ 2024-04-01 14:59:00 ^38153670-51-885-970

### 7.2 服务注册

> 📌 [关于服务注册的几点重要说明如下。1.Kubernetes使用一个内部DNS服务作为服务注册中心。2.服务是基于DNS注册的（而非具体的Pod）。3.每个服务的名称、IP地址和网络端口都会被注册。](<weread://bestbookmark?bookId=38153670&chapterUid=52&rangeStart=652&rangeEnd=827>)
> ⏱ 2024-04-01 14:59:46 ^38153670-52-652-827


> 📌 [运行在kube-system命名空间](<weread://bestbookmark?bookId=38153670&chapterUid=52&rangeStart=952&rangeEnd=993>)
> ⏱ 2024-04-01 15:00:05 ^38153670-52-952-993


> 📌 [并被一个名为coredns的Deployment管理着的一组Pod](<weread://bestbookmark?bookId=38153670&chapterUid=52&rangeStart=995&rangeEnd=1051>)
> ⏱ 2024-04-01 15:00:10 ^38153670-52-995-1051


> 📌 [kube-dns](<weread://bestbookmark?bookId=38153670&chapterUid=52&rangeStart=1090&rangeEnd=1098>)
> ⏱ 2024-04-01 15:00:16 ^38153670-52-1090-1098


> 📌 [每一个Kubernetes Service都会在创建之时被自动注册到集群DNS中](<weread://bestbookmark?bookId=38153670&chapterUid=52&rangeStart=1994&rangeEnd=2034>)
> ⏱ 2024-04-01 15:06:49 ^38153670-52-1994-2034


> 📌 [实现了一个控制器（controller）来监视API Server](<weread://bestbookmark?bookId=38153670&chapterUid=52&rangeStart=2540&rangeEnd=2573>)
> ⏱ 2024-04-01 15:07:23 ^38153670-52-2540-2573


> 📌 [一旦发现有新创建的Service对象，就会创建一个能够将该Service的名称解析到其集群IP的DNS记录](<weread://bestbookmark?bookId=38153670&chapterUid=52&rangeStart=2591&rangeEnd=2644>)
> ⏱ 2024-04-01 15:07:30 ^38153670-52-2591-2644


> 📌 [注册的Service的名称是保存在metadata.name属性中的值。ClusterIP是由Kubernetes动态分配的。](<weread://bestbookmark?bookId=38153670&chapterUid=52&rangeStart=2731&rangeEnd=2817>)
> ⏱ 2024-04-01 15:07:42 ^38153670-52-2731-2817


> 📌 [Kubernetes自动为每个Service创建一个Endpoint对象（或Endpoint slice）。它维护着一组能够匹配Label筛选器的Pod列表，这些Pod能够接收转发自Service的流量。这一点对于流量如何从ClusterIP被路由至Pod的IP是至关重要的](<weread://bestbookmark?bookId=38153670&chapterUid=52&rangeStart=3576&rangeEnd=3713>)
> ⏱ 2024-04-01 15:08:16 ^38153670-52-3576-3713


> 📌 [Service ent会负载均衡到两个Pod，Endpoint维护着可以匹配Label筛选器的两个Pod及其IP。](<weread://bestbookmark?bookId=38153670&chapterUid=52&rangeStart=4062&rangeEnd=4142>)
> ⏱ 2024-04-01 15:09:15 ^38153670-52-4062-4142


> 📌 [每个节点上的Kubelet进程都会监视API Server上出现的新的Endpoint对象。一旦发现，Kubelet就会创建相应的网络规则，将ClusterIP的流量转发至Pod的IP。如今基于Linux的Kubernetes集群中要创建这些规则的技术使用的是Linux IPVirtual Server（IP虚拟服务器，IPVS）。较旧版本的Kubernetes使用的是iptables。](<weread://bestbookmark?bookId=38153670&chapterUid=52&rangeStart=4369&rangeEnd=4565>)
> ⏱ 2024-04-01 15:09:52 ^38153670-52-4369-4565


> 📌 [到此为止，Service已经完全被注册并可以被发现了。●其前端（front-end）配置被注册到DNS中。●其后端（back-end）配置被存储在一个Endpoint对象中，同时承载流量的网络也就绪了](<weread://bestbookmark?bookId=38153670&chapterUid=52&rangeStart=4591&rangeEnd=4743>)
> ⏱ 2024-04-01 15:10:06 ^38153670-52-4591-4743


> 📌 [每一个节点上都运行着一个kube-proxy，它能够为新的Service和Endpoint创建IPVS规则，从而到达Service的ClusterIP的流量会被转发至匹配Label筛选器的某一个Pod上。](<weread://bestbookmark?bookId=38153670&chapterUid=52&rangeStart=5079&rangeEnd=5181>)
> ⏱ 2024-04-12 23:06:25 ^38153670-52-5079-5181

### 7.3 服务发现

> 📌 [服务发现之所以能起作用，是因为每个微服务都知道以下两点。1.需要取得连接的远程微服务的名称。2.如何将名称转换为IP地址。应用的开发人员负责第1点——编码的时候使用需要连接的微服务的名称。而Kubernetes则负责第2点。](<weread://bestbookmark?bookId=38153670&chapterUid=53&rangeStart=1034&rangeEnd=1224>)
> ⏱ 2024-04-02 13:17:59 ^38153670-53-1034-1224


> 📌 [如果enterprise应用中的Pod需要连接voyager应用中的Pod，会首先向集群DNS发送一个将名称voy解析为IP地址的DNS请求。集群DNS会返回voy的ClusterIP（192.168.200.217）。](<weread://bestbookmark?bookId=38153670&chapterUid=53&rangeStart=2419&rangeEnd=2621>)
> ⏱ 2024-04-02 13:20:20 ^38153670-53-2419-2621


> 📌 [在Pod知道对方Service的ClusterIP之后，就可以向该IP地址发送请求了。不过，这个地址在一个特殊的名为服务网络（Service network）的网络上，是没有路由可达的！也就是说，应用的容器并不知道应该将流量发往何处，因此只得发送至默认网关（default gateway）。](<weread://bestbookmark?bookId=38153670&chapterUid=53&rangeStart=2869&rangeEnd=3015>)
> ⏱ 2024-04-02 13:20:46 ^38153670-53-2869-3015


> 📌 [如果设备没有目标网络的路由，那么流量会从一个默认的网关发往下一个，直至找到具体的路由。](<weread://bestbookmark?bookId=38153670&chapterUid=53&rangeStart=3270&rangeEnd=3313>)
> ⏱ 2024-04-02 13:21:13 ^38153670-53-3270-3313


> 📌 [每一个Kubernetes节点都运行着一个名为kube-proxy的系统服务。总体来说，kube proxy负责捕获发送至ClusterIP的流量，并转发至匹配Service的Label筛选器的Pod的IP地址。具体如何实现呢？](<weread://bestbookmark?bookId=38153670&chapterUid=53&rangeStart=3482&rangeEnd=3642>)
> ⏱ 2024-04-02 13:21:46 ^38153670-53-3482-3642


> 📌 [Kubernetes原本使用iptables来进行捕获和负载均衡。然而在Kubernetes 1.11之后替换为IPVS。这是因为IPVS在进行基于内核的4层负载均衡时有更高的性能，它相对于iptables来说扩展性更强，负载均衡算法也更好。](<weread://bestbookmark?bookId=38153670&chapterUid=53&rangeStart=3980&rangeEnd=4101>)
> ⏱ 2024-04-02 13:22:34 ^38153670-53-3980-4101


> 📌 [该请求会被节点的内核处理，此时会触发一次捕获（trap），从而将请求转发至匹配目标Service的Label筛选器的某个Pod的IP地址。](<weread://bestbookmark?bookId=38153670&chapterUid=53&rangeStart=4647&rangeEnd=4716>)
> ⏱ 2024-04-02 13:23:31 ^38153670-53-4647-4716

### 7.4 服务发现与命名空间

> 📌 [若想要理解服务发现是如何在命名空间（namespace）内部和之间工作的，有两点很重要。1.每一个集群都有一个地址空间。2.命名空间为集群的地址空间的分区。](<weread://bestbookmark?bookId=38153670&chapterUid=54&rangeStart=379&rangeEnd=509>)
> ⏱ 2024-04-04 09:54:50 ^38153670-54-379-509


> 📌 [每一个集群都有一个基于DNS域（domain）的地址空间，我们通常称之为集群域（cluster domain）。默认名称是cluster.local，Service对象都被放在这个地址空间中](<weread://bestbookmark?bookId=38153670&chapterUid=54&rangeStart=535&rangeEnd=653>)
> ⏱ 2024-04-04 09:56:45 ^38153670-54-535-653


> 📌 [FQDN的格式是<object-name>.<namespace>.svc.cluster.local。](<weread://bestbookmark?bookId=38153670&chapterUid=54&rangeStart=760&rangeEnd=847>)
> ⏱ 2024-04-02 13:25:38 ^38153670-54-760-847


> 📌 [命名空间可以用来对集群域下的地址空间进行分区。比如，创建prod和dev两个命名空间之后，就会拥有可以安排Service和其他对象的两个地址空间了。](<weread://bestbookmark?bookId=38153670&chapterUid=54&rangeStart=873&rangeEnd=993>)
> ⏱ 2024-04-04 10:00:38 ^38153670-54-873-993


> 📌 [同一命名空间内部的对象名称必须是唯一的，不过不同命名空间之间的对象可以重名。](<weread://bestbookmark?bookId=38153670&chapterUid=54&rangeStart=1214&rangeEnd=1252>)
> ⏱ 2024-04-04 09:58:53 ^38153670-54-1214-1252


> 📌 [命名空间能够对集群的地址空间进行分区。同时，它还可用于实现访问控制和资源限额。不过，它不能作为流量隔离的手段来使用，因此不能用于隔离有害负载。](<weread://bestbookmark?bookId=38153670&chapterUid=54&rangeStart=1980&rangeEnd=2051>)
> ⏱ 2024-04-02 13:30:03 ^38153670-54-1980-2051


> 📌 [以上测试证明了短名称会被解析到自身所在的命名空间，而跨命名空间的连接则需要使用FQDN。](<weread://bestbookmark?bookId=38153670&chapterUid=54&rangeStart=7959&rangeEnd=8003>)
> ⏱ 2024-04-04 10:09:33 ^38153670-54-7959-8003

### 7.5 服务发现问题排查

> 📌 [服务注册和发现涉及许多环节。其中任何一个环节出现故障，都可能导致整个过程中断。](<weread://bestbookmark?bookId=38153670&chapterUid=55&rangeStart=378&rangeEnd=417>)
> ⏱ 2024-04-04 18:19:02 ^38153670-55-378-417


> 📌 [Pod：由coredns Deployment管理。●Service：一个名为kube-dns的ClusterIP Service，其监听端口为TCP/UDP 53。●Endpoint：也叫kube-dns。](<weread://bestbookmark?bookId=38153670&chapterUid=55&rangeStart=610&rangeEnd=835>)
> ⏱ 2024-04-04 18:18:55 ^38153670-55-610-835

### 8.1 概述

> 📌 [无论什么类型的存储，或来自哪里，在其对接到Kubernetes集群中后，都会被统称为卷（volume）](<weread://bestbookmark?bookId=38153670&chapterUid=58&rangeStart=459&rangeEnd=536>)
> ⏱ 2024-04-04 18:19:09 ^38153670-58-459-536


> 📌 [Kubernetes上所有的存储都被称为卷。](<weread://bestbookmark?bookId=38153670&chapterUid=58&rangeStart=611&rangeEnd=633>)
> ⏱ 2024-04-04 18:19:00 ^38153670-58-611-633


> 📌 [持久化卷（Persistent Volume, PV）允许用户将外部存储映射到集群，而持久化卷申请（Persistent Volume Claim, PVC）则类似于许可证，使有授权的应用（Pod）可以使用PV。](<weread://bestbookmark?bookId=38153670&chapterUid=58&rangeStart=1557&rangeEnd=1663>)
> ⏱ 2024-04-04 18:18:56 ^38153670-58-1557-1663


> 📌 [某Kubernetes集群运行在AWS上，AWS管理员创建了一个名为“ebs-vol”的25GB的EBS卷。Kubernetes管理员创建了一个名为“k8s-vol”的PV，该PV通过kubenetes.io/aws-ebs插件连接后端的“ebs-vol”](<weread://bestbookmark?bookId=38153670&chapterUid=58&rangeStart=1936&rangeEnd=2087>)
> ⏱ 2024-04-04 18:18:54 ^38153670-58-1936-2087


> 📌 [Pod通过一个PVC来申请对PV的使用。](<weread://bestbookmark?bookId=38153670&chapterUid=58&rangeStart=2139&rangeEnd=2159>)
> ⏱ 2024-04-04 18:19:02 ^38153670-58-2139-2159


> 📌 [对于多个Pod访问同一个卷的情况，有相应的规则来确保正常访问。2.一个外部存储卷只能被一个PV使用。例如，一个50GB的外部卷不能分成两个25GB的Kubernetes PV来使用。](<weread://bestbookmark?bookId=38153670&chapterUid=58&rangeStart=2220&rangeEnd=2337>)
> ⏱ 2024-04-04 18:18:59 ^38153670-58-2220-2337

### 8.3 容器存储接口（CSI）

> 📌 [CSI是一个开源项目，定义了一套基于标准的接口，从而使存储能够以一种统一的方式被不同的容器编排工具使用](<weread://bestbookmark?bookId=38153670&chapterUid=60&rangeStart=467&rangeEnd=518>)
> ⏱ 2024-04-04 18:18:52 ^38153670-60-467-518


> 📌 [CSI仅暴露出一些简洁的接口，而隐藏了Kubernetes代码中丑陋的卷机制（无意冒犯）。](<weread://bestbookmark?bookId=38153670&chapterUid=60&rangeStart=727&rangeEnd=772>)
> ⏱ 2024-04-04 18:18:57 ^38153670-60-727-772

### 8.4 Kubernetes持久化卷子系统

> 📌 [PV代表的是Kubernetes中的存储；PVC就像许可证，赋予Pod访问PV的权限；CS则使分配过程是动态的。](<weread://bestbookmark?bookId=38153670&chapterUid=61&rangeStart=961&rangeEnd=1017>)
> ⏱ 2024-04-04 18:18:54 ^38153670-61-961-1017


> 📌 [PVC就像许可证，能够准许一个Pod（应用）使用一个PV](<weread://bestbookmark?bookId=38153670&chapterUid=61&rangeStart=1346&rangeEnd=1374>)
> ⏱ 2024-04-04 18:19:10 ^38153670-61-1346-1374


> 📌 [应用有了PVC之后，就可以将相应的PV作为卷挂载到Pod中](<weread://bestbookmark?bookId=38153670&chapterUid=61&rangeStart=1375&rangeEnd=1404>)
> ⏱ 2024-04-04 18:18:52 ^38153670-61-1375-1404


> 📌 [（1）创建PV。（2）创建PVC。（3）在PodSpec中定义卷。（4）挂载到一个容器上。](<weread://bestbookmark?bookId=38153670&chapterUid=61&rangeStart=1760&rangeEnd=1883>)
> ⏱ 2024-04-04 18:18:56 ^38153670-61-1760-1883


> 📌 [spec.accessModes定义了PV是如何被挂载的。可选项包括以下几种。●ReadWriteOnce（RWO）。●ReadWriteMany（RWM）。●ReadOnlyMany（ROM）。](<weread://bestbookmark?bookId=38153670&chapterUid=61&rangeStart=3642&rangeEnd=3963>)
> ⏱ 2024-04-04 18:19:08 ^38153670-61-3642-3963


> 📌 [ReadWriteOnce限制一个PV只能以读写方式被挂载或绑定到一个PVC。尝试将其绑定到多个PVC的话会失败。](<weread://bestbookmark?bookId=38153670&chapterUid=61&rangeStart=4005&rangeEnd=4069>)
> ⏱ 2024-04-04 18:18:58 ^38153670-61-4005-4069


> 📌 [ReadWriteMany则允许一个PV能够以读写方式被绑定到多个PVC上。这种模式通常只支持诸如NFS这样的文件或对象存储。块存储通常只支持RWO。](<weread://bestbookmark?bookId=38153670&chapterUid=61&rangeStart=4111&rangeEnd=4216>)
> ⏱ 2024-04-04 18:19:09 ^38153670-61-4111-4216


> 📌 [ReadOnlyMany允许PV以只读方式绑定到多个PVC。](<weread://bestbookmark?bookId=38153670&chapterUid=61&rangeStart=4258&rangeEnd=4295>)
> ⏱ 2024-04-04 18:19:00 ^38153670-61-4258-4295


> 📌 [Pod不能直接与PV对接，而是必须通过PVC与某个PV绑定。](<weread://bestbookmark?bookId=38153670&chapterUid=61&rangeStart=4384&rangeEnd=4414>)
> ⏱ 2024-04-04 18:18:58 ^38153670-61-4384-4414


> 📌 [spec.persistentVolumeReclaimPolicy，用于定义在PVC被释放之后，如何处理对应的PV。具体来说有两种策略。](<weread://bestbookmark?bookId=38153670&chapterUid=61&rangeStart=4623&rangeEnd=4699>)
> ⏱ 2024-04-04 18:19:01 ^38153670-61-4623-4699


> 📌 [现在已经有PV了，下面再创建一个PVC，这样Pod就可以声明（claim）对PV的使用了。](<weread://bestbookmark?bookId=38153670&chapterUid=61&rangeStart=5755&rangeEnd=5800>)
> ⏱ 2024-04-08 06:05:07 ^38153670-61-5755-5800


> 📌 [PV可以拥有比PVC更大的容量。比如，一个10GB的PVC可以绑定到一个15GB的PV上（显然会浪费5GB的PV空间）](<weread://bestbookmark?bookId=38153670&chapterUid=61&rangeStart=6496&rangeEnd=6555>)
> ⏱ 2024-04-08 06:05:05 ^38153670-61-6496-6555


> 📌 [我们基于Deployment和StatefuSet这种高层次的控制器来部署应用](<weread://bestbookmark?bookId=38153670&chapterUid=61&rangeStart=7517&rangeEnd=7556>)
> ⏱ 2024-04-08 06:05:06 ^38153670-61-7517-7556


> 📌 [volumes   - name: data    persistentVolumeClaim:       claimName: pvc1](<weread://bestbookmark?bookId=38153670&chapterUid=61&rangeStart=7936&rangeEnd=8015>)
> ⏱ 2024-04-08 06:05:04 ^38153670-61-7936-8015


> 📌 [volumeMounts:     - mountPath: /data       name: data](<weread://bestbookmark?bookId=38153670&chapterUid=61&rangeStart=8151&rangeEnd=8247>)
> ⏱ 2024-04-08 06:05:08 ^38153670-61-8151-8247


> 📌 [如果想让Pod使用PV，需要一个PVC。这就像是发给Pod的许可证，给了Pod使用PV的权限。一旦PV和PVC对象完成创建和绑定，该PVC就可以被一个PodSpec引用，以便在容器中将其关联的PV挂载为一个卷。](<weread://bestbookmark?bookId=38153670&chapterUid=61&rangeStart=9214&rangeEnd=9319>)
> ⏱ 2024-04-08 06:05:07 ^38153670-61-9214-9319

### 8.5 存储类和动态置备

> 📌 [在一个大规模的Kubernetes环境中，手动创建和维护大量的PV和PVC是难以完成的任务。因此需要一些动态置备的手段。](<weread://bestbookmark?bookId=38153670&chapterUid=62&rangeStart=410&rangeEnd=470>)
> ⏱ 2024-04-08 06:05:05 ^38153670-62-410-470

### 8.6 示例

> 📌 [YAML中还对声明策略（reclaim policy）进行了设置，以便在释放PVC的绑定之后不会丢失数据。最后，我们使用注解（annotation）来尝试将其设置为集群的默认存储类。](<weread://bestbookmark?bookId=38153670&chapterUid=63&rangeStart=1219&rangeEnd=1310>)
> ⏱ 2024-04-07 13:13:41 ^38153670-63-1219-1310


> 📌 [使用如下的YAML文件创建一个PVC对象来关联刚刚创建的slow StorageClass](<weread://bestbookmark?bookId=38153670&chapterUid=63&rangeStart=2458&rangeEnd=2526>)
> ⏱ 2024-04-07 13:15:01 ^38153670-63-2458-2526


> 📌 [可见PVC已经绑定到pvc-881a23...卷上——我们不需要手动创建PV](<weread://bestbookmark?bookId=38153670&chapterUid=63&rangeStart=3452&rangeEnd=3513>)
> ⏱ 2024-04-07 13:16:50 ^38153670-63-3452-3513


> 📌 [1.创建存储类slow。2.创建一个监视API Server的轮询（loop），等待有新的PVC引用slow存储类。3.此时创建PVC pv-ticket，请求绑定一个来自slow存储类的25GB的卷。4.存储类发现了该PVC，然后动态创建所需的PV。](<weread://bestbookmark?bookId=38153670&chapterUid=63&rangeStart=3552&rangeEnd=3877>)
> ⏱ 2024-04-07 13:16:38 ^38153670-63-3552-3877


> 📌 [使用以下的YAML文件来定义一个单容器的Pod。Pod模板中指定一个名为data的卷使用PVC pvc-ticket。容器将这个data卷挂载到了容器中的/data目录](<weread://bestbookmark?bookId=38153670&chapterUid=63&rangeStart=4184&rangeEnd=4360>)
> ⏱ 2024-04-07 13:20:08 ^38153670-63-4184-4360


> 📌 [已经完成了StorageClass的部署，并使用PVC动态创建了一个PV。此外，还有一个Pod将该PVC作为卷挂载在其内的容器上。](<weread://bestbookmark?bookId=38153670&chapterUid=63&rangeStart=4996&rangeEnd=5061>)
> ⏱ 2024-04-07 13:20:35 ^38153670-63-4996-5061

### 8.7 总结

> 📌 [每一个存储后端都需要一个插件来让自身的存储资源在Kubernetes集群中得到使用，推荐的插件是CSI插件。启用插件后，就可以用PV来指代外部存储资源，用PVC来为Pod提供对PV的访问能力。](<weread://bestbookmark?bookId=38153670&chapterUid=64&rangeStart=446&rangeEnd=542>)
> ⏱ 2024-04-07 13:21:28 ^38153670-64-446-542


> 📌 [存储类使应用可以动态地请求存储资源。我们可以通过创建StorageClass对象来指代存储后端的一个类/层。一旦存储类创建完成，就会持续监视API Server上是否有引用自身的PVC出现。在匹配的PVC出现后，SC就会动态创建存储并使其以PV卷的形式挂载在Pod（容器）中。](<weread://bestbookmark?bookId=38153670&chapterUid=64&rangeStart=568&rangeEnd=706>)
> ⏱ 2024-04-07 13:21:52 ^38153670-64-568-706

### 9.1 概述

> 📌 [●构建3个不同的镜像（分别部署到dev、test和prod）。●将镜像存储在3个不同的库中（dev、test和prod）。●在不同的环境中运行不同版本的镜像（dev、test和prod）。](<weread://bestbookmark?bookId=38153670&chapterUid=66&rangeStart=1024&rangeEnd=1170>)
> ⏱ 2024-04-07 13:22:28 ^38153670-66-1024-1170


> 📌 [当某次升级中同时包含应用程序和配置的更新时，对其进行问题排查就更加困难。](<weread://bestbookmark?bookId=38153670&chapterUid=66&rangeStart=1652&rangeEnd=1688>)
> ⏱ 2024-05-26 19:20:53 ^38153670-66-1652-1688


> 📌 [●构建的镜像可以被所有3个环境共享。●镜像被保存在一个构件仓库中。●在所有的环境中都运行同一版本的镜像。](<weread://bestbookmark?bookId=38153670&chapterUid=66&rangeStart=1915&rangeEnd=2019>)
> ⏱ 2024-04-07 13:24:49 ^38153670-66-1915-2019


> 📌 [在这种模式下，只需要构建和测试一个版本的应用镜像，然后将其保存到一个仓库中。所有的人都可以从镜像仓库中获取这个镜像，因为其中并不包含任何敏感信息。最终，可以独立地对程序和配置分别进行更新——更新一个简单的拼写错误再也不需要重新构建和部署整个应用程序和配置了。](<weread://bestbookmark?bookId=38153670&chapterUid=66&rangeStart=2223&rangeEnd=2352>)
> ⏱ 2024-04-07 13:25:30 ^38153670-66-2223-2352

### 9.2 ConfigMap原理

> 📌 [Kubernetes通过提供一个名为ConfigMap（CM）的对象，将配置数据从Pod中剥离出来。使用它可以动态地在Pod运行时注入数据。](<weread://bestbookmark?bookId=38153670&chapterUid=67&rangeStart=381&rangeEnd=451>)
> ⏱ 2024-04-07 13:25:37 ^38153670-67-381-451


> 📌 [注：当提到Pod的时候，实际上是指Pod及其所有的容器。毕竟最终是Pod内的容器获取了配置数据。](<weread://bestbookmark?bookId=38153670&chapterUid=67&rangeStart=497&rangeEnd=552>)
> ⏱ 2024-04-07 13:25:46 ^38153670-67-497-552


> 📌 [●可以使用Kubectl命令来操作它。●可以使用YAML文件来定义和部署它。](<weread://bestbookmark?bookId=38153670&chapterUid=67&rangeStart=764&rangeEnd=828>)
> ⏱ 2024-04-07 13:25:59 ^38153670-67-764-828


> 📌 [●环境变量的值。●整个配置文件（比如Web Server的配置和数据库的配置）。●主机名（hostname）。●服务端口（Service port）。●账号名称（Account name）。](<weread://bestbookmark?bookId=38153670&chapterUid=67&rangeStart=906&rangeEnd=1105>)
> ⏱ 2024-04-07 13:26:07 ^38153670-67-906-1105


> 📌 [我们不应使用ConfigMap来存储诸如凭证和密码等的敏感数据。Kubernetes提供了另一种名为Secret的对象来存储敏感数据。](<weread://bestbookmark?bookId=38153670&chapterUid=67&rangeStart=1131&rangeEnd=1198>)
> ⏱ 2024-05-26 19:20:51 ^38153670-67-1131-1198


> 📌 [ConfigMap是保存配置数据的地方，它可以无缝地将配置注入运行中的容器，并且能够被应用以一种方便的方式使用。](<weread://bestbookmark?bookId=38153670&chapterUid=67&rangeStart=1385&rangeEnd=1441>)
> ⏱ 2024-05-26 19:20:51 ^38153670-67-1385-1441


> 📌 [在后台，ConfigMap是一个保存有一组键值对（key/value pair）的map，每一个键值对称为一个entry。](<weread://bestbookmark?bookId=38153670&chapterUid=67&rangeStart=1506&rangeEnd=1593>)
> ⏱ 2024-04-08 06:36:14 ^38153670-67-1506-1593


> 📌 [key和value之间用冒号隔开——key:value。](<weread://bestbookmark?bookId=38153670&chapterUid=67&rangeStart=1794&rangeEnd=1855>)
> ⏱ 2024-04-08 06:36:42 ^38153670-67-1794-1855


> 📌 [Kubernetes原生应用能够通过API直接访问ConfigMap数据，而无须使用类似环境变量或卷的方式。](<weread://bestbookmark?bookId=38153670&chapterUid=67&rangeStart=3226&rangeEnd=3280>)
> ⏱ 2024-04-12 23:25:59 ^38153670-67-3226-3280

### 9.3 ConfigMap实战

> 📌 [命令行中的字面值（--from-literal）。●命令行中指定的文件（--from-file）。](<weread://bestbookmark?bookId=38153670&chapterUid=68&rangeStart=695&rangeEnd=816>)
> ⏱ 2024-05-26 19:21:04 ^38153670-68-695-816


> 📌 [这个YAML中在entry的key之后有一个管道符号（|）。它告诉Kubernetes这个符号之后的所有内容都需要被作为一个字面值来看待](<weread://bestbookmark?bookId=38153670&chapterUid=68&rangeStart=5496&rangeEnd=5590>)
> ⏱ 2024-05-26 19:21:02 ^38153670-68-5496-5590


> 📌 [目前有3种将ConfigMap数据注入容器的途径。●作为环境变量。●作为容器启动命令的参数。●作为某个卷上的文件。](<weread://bestbookmark?bookId=38153670&chapterUid=68&rangeStart=7126&rangeEnd=7261>)
> ⏱ 2024-05-26 19:21:00 ^38153670-68-7126-7261


> 📌 [Pod被调度、容器被创建之后，FIRSTNAME和LASTNAME会作为标准的Linux环境变量出现在容器中。从而可以被运行在容器中的应用使用。](<weread://bestbookmark?bookId=38153670&chapterUid=68&rangeStart=8309&rangeEnd=8427>)
> ⏱ 2024-05-26 19:21:03 ^38153670-68-8309-8427


> 📌 [将ConfigMap作为环境变量来使用是有缺点的，即环境变量是静态的。也就是说，所有对ConfigMap的更新操作并不会影响到运行中的容器。](<weread://bestbookmark?bookId=38153670&chapterUid=68&rangeStart=8953&rangeEnd=9023>)
> ⏱ 2024-05-26 19:20:50 ^38153670-68-8953-9023


> 📌 [3.ConfigMap](<weread://bestbookmark?bookId=38153670&chapterUid=68&rangeStart=11189&rangeEnd=11200>)
> ⏱ 2024-05-26 19:21:00 ^38153670-68-11189-11200


> 📌 [[插图]图9.4如](<weread://bestbookmark?bookId=38153670&chapterUid=68&rangeStart=11693&rangeEnd=11888>)
> ⏱ 2024-05-26 19:20:47 ^38153670-68-11693-11888


> 📌 [spec.volumes创建了一个特殊类型的卷，称为ConfigMap卷。卷的名称是volmap，它基于ConfigMap multimap。这意味着卷中的内容将来自ConfigMap的data部分定义的各个entry。](<weread://bestbookmark?bookId=38153670&chapterUid=68&rangeStart=12849&rangeEnd=13035>)
> ⏱ 2024-05-26 19:20:56 ^38153670-68-12849-13035

### 10.1 StatefulSet原理

> 📌 [Deployment和StatefulSet都支持自愈、自动扩缩容、滚动更新等特性。](<weread://bestbookmark?bookId=38153670&chapterUid=71&rangeStart=534&rangeEnd=576>)
> ⏱ 2024-05-26 19:20:59 ^38153670-71-534-576


> 📌 [当然，StatefulSet与Deployment还是有显著不同的，StatefulSet能够确保以下几点。●Pod的名字是可预知和保持不变的。●DNS主机名是可预知和保持不变的。●卷的绑定是可预知和保持不变的。](<weread://bestbookmark?bookId=38153670&chapterUid=71&rangeStart=602&rangeEnd=786>)
> ⏱ 2024-05-26 19:20:57 ^38153670-71-602-786


> 📌 [举个简单的例子，由StatefulSet管理的Pod，在发生故障后会被新的Pod代替，不过依然保持相同的名字、相同的DNS主机名和相同的卷。即使新的Pod在另一个节点上启动，亦是如此。然而Deployment管理下的Pod就无法实现这一点。](<weread://bestbookmark?bookId=38153670&chapterUid=71&rangeStart=974&rangeEnd=1094>)
> ⏱ 2024-05-26 19:21:01 ^38153670-71-974-1094


> 📌 [StatefulSet的Pod名字遵循<StatefulSetName>-<Integer>的规则](<weread://bestbookmark?bookId=38153670&chapterUid=71&rangeStart=2052&rangeEnd=2136>)
> ⏱ 2024-05-26 19:20:58 ^38153670-71-2052-2136


> 📌 [StatefulSet每次仅创建一个Pod，并且总是等前一个Pod达到运行且就绪状态之后才开始创建下一个Pod](<weread://bestbookmark?bookId=38153670&chapterUid=71&rangeStart=2580&rangeEnd=2635>)
> ⏱ 2024-05-26 19:20:54 ^38153670-71-2580-2635


> 📌 [而Deployment在使用ReplicaSet控制器创建Pod时则是并行开始的，这可能会引发潜在的竞态条件（race condition）。](<weread://bestbookmark?bookId=38153670&chapterUid=71&rangeStart=2636&rangeEnd=2707>)
> ⏱ 2024-05-26 19:20:49 ^38153670-71-2636-2707


> 📌 [所谓运行且就绪，表示Pod中所有的容器都处于运行状态，且能够对请求提供服务。](<weread://bestbookmark?bookId=38153670&chapterUid=71&rangeStart=3161&rangeEnd=3227>)
> ⏱ 2024-05-26 19:20:55 ^38153670-71-3161-3227


> 📌 [当缩容时，则遵循相反的规则：控制器会首先终止拥有最高索引号的Pod，等待其被完全删除之后，再继续删除下一个拥有最高索引号的Pod。](<weread://bestbookmark?bookId=38153670&chapterUid=71&rangeStart=3383&rangeEnd=3448>)
> ⏱ 2024-05-26 19:20:40 ^38153670-71-3383-3448


> 📌 [StatefulSet控制器能够自行完成自愈和扩缩容。而Deployment是通过一个独立的ReplicaSet控制器来完成这些操作的，二者从架构上是不同的。](<weread://bestbookmark?bookId=38153670&chapterUid=71&rangeStart=3734&rangeEnd=3813>)
> ⏱ 2024-05-26 19:20:54 ^38153670-71-3734-3813


> 📌 [我们可以使用terminationGracePeriodSeconds来调整间隔时间。通常应至少将该参数设置为10，以便让Pod中的应用能够有机会将本地缓存中的数据落盘，](<weread://bestbookmark?bookId=38153670&chapterUid=71&rangeStart=4049&rangeEnd=4157>)
> ⏱ 2024-05-26 19:20:52 ^38153670-71-4049-4157


> 📌 [当进行Pod的替换时，只需要再次连接同一个卷即可。即使替换的新Pod被调度到另一个节点上时，亦是如此。](<weread://bestbookmark?bookId=38153670&chapterUid=71&rangeStart=4832&rangeEnd=4883>)
> ⏱ 2024-05-26 19:20:42 ^38153670-71-4832-4883


> 📌 [在Kubernetes替换故障节点上的Pod之前，是需要人工干预的。](<weread://bestbookmark?bookId=38153670&chapterUid=71&rangeStart=5648&rangeEnd=5682>)
> ⏱ 2024-05-26 19:20:37 ^38153670-71-5648-5682


> 📌 [StatefulSet使用了一个headless Service来为每一个Pod副本创建一个可预知的DNS主机名](<weread://bestbookmark?bookId=38153670&chapterUid=71&rangeStart=5861&rangeEnd=5917>)
> ⏱ 2024-05-26 19:20:37 ^38153670-71-5861-5917


> 📌 [所谓的headless Service，就是一个将spec.clusterIP设置为None的常规Kubernetes Service对象。当这个headless Service被设置为StatefulSet的spec.ServiceName时，它就成为了StatefulSet的governing Service。](<weread://bestbookmark?bookId=38153670&chapterUid=71&rangeStart=6487&rangeEnd=6714>)
> ⏱ 2024-05-26 19:20:48 ^38153670-71-6487-6714

### 10.2 StatefulSet实战

> 📌 [StatefulSet需要使用能够自动创建的卷。](<weread://bestbookmark?bookId=38153670&chapterUid=72&rangeStart=1090&rangeEnd=1114>)
> ⏱ 2024-04-14 18:35:38 ^38153670-72-1090-1114


> 📌 [当讨论到headless Service时，为了帮助理解，我们可以将Service想象为一个包含头和身的对象。所谓头，就是暴露在网络上的固定的IP，而身则是Service所匹配的所有Pod。因此，一个headless Service（无头Service）就是没有ClusterIP的Service对象。](<weread://bestbookmark?bookId=38153670&chapterUid=72&rangeStart=2528&rangeEnd=2679>)
> ⏱ 2024-05-26 19:20:57 ^38153670-72-2528-2679


# 读书笔记

# 本书评论
