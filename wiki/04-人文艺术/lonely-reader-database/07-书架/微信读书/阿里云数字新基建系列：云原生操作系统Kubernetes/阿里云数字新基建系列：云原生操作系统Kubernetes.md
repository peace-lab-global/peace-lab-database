---
doc_type: weread-highlights-reviews
bookId: "35808614"
title: 阿里云数字新基建系列：云原生操作系统Kubernetes
reviewCount: 11
noteCount: 281
author: 罗建龙等
cover: https://cdn.weread.qq.com/weread/cover/67/YueWen_35808614/t6_YueWen_35808614.jpg
readingStatus: "4"
progress: 89%
readingTime: 9小时33分钟
readingDate: 2021-06-26
finishedDate: 2021-06-30
isbn: 9787121399473
lastReadDate: 2023-08-11

---
# 元数据
> [!abstract] 阿里云数字新基建系列：云原生操作系统Kubernetes
> - ![ 阿里云数字新基建系列：云原生操作系统Kubernetes|200](https://cdn.weread.qq.com/weread/cover/67/YueWen_35808614/t6_YueWen_35808614.jpg)
> - 书名： 阿里云数字新基建系列：云原生操作系统Kubernetes
> - 作者： 罗建龙等
> - 简介： 阿里云数字新基建系列包括5本书，题材涉及Kubernetes、混合云架构、云数据库、CDN原理与流媒体技术、云服务器运维（Windows），囊括了领先的云技术知识与阿里云技术团队独到的实践经验，是国内IT技术图书又一套重磅作品！ 本书是阿里云容器服务产品线上实践的技术沉淀，主要包括理论篇和实践篇两部分内容。理论篇注重理论介绍，核心是Kubernetes on Cloud，即着重介绍Kubernetes和阿里云产品的结合。实践篇是疑难问题的诊断案例，希望通过案例来和读者分享Kubernetes深度问题诊断经验。 　　 我们相信，Kubernetes on Cloud是未来十年云原生应用的底座，在这个底座之上势必会产生无数创新和实践，所以我们希望这本书可以对此技术的发展产生些许推动作用。
> - 出版时间： 2020-11-01 00:00:00
> - ISBN： 9787121399473
> - 分类： 计算机-计算机综合
> - 出版社： 电子工业出版社
> - PC地址：https://weread.qq.com/web/reader/7f132120722265667f121fa

# 高亮划线
## 本书编委会

> 📌 [顾　　问：李　津、刘湘雯、刘　松、沈乘黄、张　卓、孟晋宇主　　编：万谊平执行主编：江　冉、张　雯策　　划：周裕峰](<weread://bestbookmark?bookId=35808614&chapterUid=5&rangeStart=452&rangeEnd=572>)
> ⏱ 2021-06-26 13:27:30 ^35808614-5-452-572

## 推荐语

> 📌 [阿里云全球技术服务部将容器编排系统Kubernetes（云原生操作系统）的技术原理与客户疑难诊断案例结合，希望帮助广大企业在云原生技术落地的进程中做好充分的技术准备，使数字化转型价值最大化。](<weread://bestbookmark?bookId=35808614&chapterUid=8&rangeStart=1808&rangeEnd=1903>)
> ⏱ 2021-06-26 13:29:39 ^35808614-8-1808-1903

## 前言

> 📌 [，Kubernetes集群有很多Worker节点，这些节点都部署了Kubelet和Proxy这两个代理。Kubelet负责管理Worker节点，包括应用在节点上启动和停止之类的工作。Proxy负责把服务的定义落实成具体的iptables或者ipvs规则。其实这里服务的概念，简单来说就是利用iptables或者ipvs来实现负载均衡。](<weread://bestbookmark?bookId=35808614&chapterUid=9&rangeStart=6490&rangeEnd=6657>)
> ⏱ 2023-08-11 21:56:24 ^35808614-9-6490-6657

## 上篇 理论篇（技术进阶）

> 📌 [Kubernetes on Cloud是这套技术栈的主框架。这里的Kubernetes on Cloud，说的是各个云厂商基于自己的云产品和开源Kubernetes软件实现的容器集群产品。](<weread://bestbookmark?bookId=35808614&chapterUid=11&rangeStart=563&rangeEnd=657>)
> ⏱ 2021-06-27 09:19:09 ^35808614-11-563-657


> 📌 [吸收了云的弹性和Kubernetes的自动化运维等属性，给用户带来一加一大于二的资源优势和人效优势。](<weread://bestbookmark?bookId=35808614&chapterUid=11&rangeStart=717&rangeEnd=767>)
> ⏱ 2021-06-27 09:20:20 ^35808614-11-717-767


> 📌 [从全景视野角度，以阿里云的实现为范本，总结云上Kubernetes的组成原理](<weread://bestbookmark?bookId=35808614&chapterUid=11&rangeStart=809&rangeEnd=847>)
> ⏱ 2021-06-27 09:20:42 ^35808614-11-809-847

#### 1.1 内容概要

> 📌 [从整体架构上来看，我们可以把阿里云Kubernetes集群分为四层结构，如图1-1所示。自下而上分别是云资源层、单机系统层、集群系统层，以及功能扩展层。](<weread://bestbookmark?bookId=35808614&chapterUid=12&rangeStart=452&rangeEnd=528>)
> ⏱ 2021-06-27 09:21:59 ^35808614-12-452-528

#### 1.2 云资源层

> 📌 [从本质上来说，Kubernetes本身并不提供任何计算、网络或存储资源，它仅仅是这些底层资源的封装。](<weread://bestbookmark?bookId=35808614&chapterUid=13&rangeStart=563&rangeEnd=613>)
> ⏱ 2021-06-27 09:32:38 ^35808614-13-563-613


> 📌 [用户除了可以通过容器服务的接口使用集群外，还可以通过底层资源的接口（如负载均衡控制台）来对集群底层资源做操作。但是这种操作具有一定程度的风险，如无必要，不要直接操作底层资源。](<weread://bestbookmark?bookId=35808614&chapterUid=13&rangeStart=665&rangeEnd=752>)
> ⏱ 2021-06-27 09:32:56 ^35808614-13-665-752


> 📌 [阿里云容器集群三种形态的组成原理，包括专有版、托管版及Serverless版。](<weread://bestbookmark?bookId=35808614&chapterUid=13&rangeStart=779&rangeEnd=818>)
> ⏱ 2021-06-27 09:35:30 ^35808614-13-779-818


> 📌 [阿里云专有版Kubernetes集群组成原理](<weread://bestbookmark?bookId=35808614&chapterUid=13&rangeStart=1247&rangeEnd=1269>)
> ⏱ 2021-06-27 10:01:20 ^35808614-13-1247-1269


> 📌 [VPC实例被创建之后，其他所有集群资源，都必然和这个VPC实例相关联。VPC的安全组，在这里扮演着集群网络的防火墙角色。](<weread://bestbookmark?bookId=35808614&chapterUid=13&rangeStart=1335&rangeEnd=1395>)
> ⏱ 2021-06-27 10:16:09 ^35808614-13-1335-1395


> 📌 [集群节点和RAM（访问控制）的角色绑定，以授权集群内部组件访问其他云资源。](<weread://bestbookmark?bookId=35808614&chapterUid=13&rangeStart=1505&rangeEnd=1542>)
> ⏱ 2021-06-27 10:15:56 ^35808614-13-1505-1542


> 📌 [最后是接口实现。集群使用NAT网关作为集群默认的网络出口，使用SLB（负载均衡）作为集群的入口，这包括API Server入口，以及图中未包括的Service的入口。](<weread://bestbookmark?bookId=35808614&chapterUid=13&rangeStart=1580&rangeEnd=1663>)
> ⏱ 2021-06-27 10:28:42 ^35808614-13-1580-1663


> 📌 [托管版与专有版的第一个差别，在于管控组件方面。托管版集群的管控组件，是用户不可见的。这些组件以Pod的形式运行在专门的Master集群里，如图1-3所示。](<weread://bestbookmark?bookId=35808614&chapterUid=13&rangeStart=1835&rangeEnd=1912>)
> ⏱ 2021-06-27 10:28:43 ^35808614-13-1835-1912


> 📌 [这会引入一个非常核心的问题，就是位于Master集群里的API Server Pod与位于客户集群里的节点之间的通信问题。因为Master集群是阿里云生产账号创建的集群，所以这实际上是一个跨账号、跨VPC通信的问题。](<weread://bestbookmark?bookId=35808614&chapterUid=13&rangeStart=1925&rangeEnd=2033>)
> ⏱ 2021-06-27 10:28:43 ^35808614-13-1925-2033


> 📌 [解决方法是使用一种特殊的弹性网卡ENI。这种网卡逻辑上位于客户集群所在的VPC里，所以可以和VPC里的节点通信，而物理上被安装在API Server Pod里，即位于Master集群里。这就完美解决了API Server Pod与托管版集群节点之间的通信问题。](<weread://bestbookmark?bookId=35808614&chapterUid=13&rangeStart=2046&rangeEnd=2176>)
> ⏱ 2021-06-27 10:28:43 ^35808614-13-2046-2176


> 📌 [首先，Serverless集群因为用到的云资源较少，且变化不大，所以我们直接通过编码的方式实现了资源管理。
   其次，Serverless使用ECI（弹性容器实例）来运行Pod，没有使用云服务器这样的计算资源。
   最后，集群直接依靠运行于Master集群里的Virtual Kubelet来管理ECI实例。](<weread://bestbookmark?bookId=35808614&chapterUid=13&rangeStart=2842&rangeEnd=3017>)
> ⏱ 2021-06-27 10:28:43 ^35808614-13-2842-3017

#### 1.4 集群系统层

> 📌 [集群系统层是指Kubernetes及其组件，比如网络组件CNI、存储插件FlexVolume等。这部分内容，实际上是大部分工程师学习Kubernetes的起点，也是工程师相对比较熟悉的一部分内容。](<weread://bestbookmark?bookId=35808614&chapterUid=15&rangeStart=453&rangeEnd=551>)
> ⏱ 2021-06-27 10:28:44 ^35808614-15-453-551


> 📌 [在Master节点上，运行着集群中心数据库Etcd，以及集群管控的三大件API Server、Controller Manager和Scheduler，另外包括Cloud Controller Manager等定制组件。
   在Worker节点上，运行着服务代理Proxy、节点代理Kubelet，以及网络插件和存储插件等自定义组件](<weread://bestbookmark?bookId=35808614&chapterUid=15&rangeStart=847&rangeEnd=1023>)
> ⏱ 2021-06-27 10:29:42 ^35808614-15-847-1023


> 📌 [在托管版集群的实现中，Kubernetes管控三大件被封装成Pod，运行在Master集群隔离的命名空间中](<weread://bestbookmark?bookId=35808614&chapterUid=15&rangeStart=1364&rangeEnd=1417>)
> ⏱ 2021-06-27 10:31:28 ^35808614-15-1364-1417


> 📌 [不一样的地方在于，Serverless版集群在Master集群里部署了Virtual Kubelet组件，这个组件会直接通过ECI编程接口来管理ECI实例生命周期，给Pod提供运行环境。](<weread://bestbookmark?bookId=35808614&chapterUid=15&rangeStart=1948&rangeEnd=2041>)
> ⏱ 2021-06-27 10:32:20 ^35808614-15-1948-2041

#### 1.5 功能扩展层

> 📌 [功能扩展层是对包括日志、监控、存储、镜像、路由、负载均衡、伸缩、DNS和包管理在内的，大量Kubernetes on Cloud集群扩展组件的合称。](<weread://bestbookmark?bookId=35808614&chapterUid=16&rangeStart=453&rangeEnd=527>)
> ⏱ 2021-06-27 10:34:43 ^35808614-16-453-527


> 📌 [如果没有功能扩展层，那么Kubernetes集群在云上的实现，基本上只能被称为IaaS+，即没有从根本上改变用户使用底层云资源的方式。而有了不断丰富的功能扩展层，集群才不断地接近PaaS。](<weread://bestbookmark?bookId=35808614&chapterUid=16&rangeStart=540&rangeEnd=634>)
> ⏱ 2021-06-27 10:34:52 ^35808614-16-540-634


> 📌 [大部分扩展组件都是基于某些云产品，同时采用自定义控制器的方式来实现的。比如监控扩展组件，就包括了云监控和监控控制器等部分。](<weread://bestbookmark?bookId=35808614&chapterUid=16&rangeStart=647&rangeEnd=708>)
> ⏱ 2021-06-27 10:35:14 ^35808614-16-647-708


> 📌 [监控的实现，可以分为三个阶段，分别是应用分组的创建、性能数据的收集，以及性能数据的上传和显示。](<weread://bestbookmark?bookId=35808614&chapterUid=16&rangeStart=875&rangeEnd=922>)
> ⏱ 2021-06-27 10:35:22 ^35808614-16-875-922


> 📌 [性能数据的收集有两个方面，一个是云监控插件对集群节点性能数据的收集，另一个是Metrics Server通过集群管控入口对集群Pod性能数据的收集。](<weread://bestbookmark?bookId=35808614&chapterUid=16&rangeStart=1021&rangeEnd=1095>)
> ⏱ 2021-06-27 10:37:27 ^35808614-16-1021-1095


> 📌 [性能数据的上传和显示，有三部分内容，一是Metrics Server将性能数据上传到集群控制台并使其显示出来，二是Metrics Server将性能数据上传到应用分组并使其显示出来，三是云监控插件将主机性能数据上传到云监控并使其显示出来。](<weread://bestbookmark?bookId=35808614&chapterUid=16&rangeStart=1108&rangeEnd=1227>)
> ⏱ 2021-06-27 10:38:05 ^35808614-16-1108-1227


> 📌 [阿里云Kubernetes集群的日志扩展组件，大体上也可以分为三个阶段，分别是组件部署阶段、日志配置阶段和日志收集阶段](<weread://bestbookmark?bookId=35808614&chapterUid=16&rangeStart=1617&rangeEnd=1676>)
> ⏱ 2021-06-27 10:41:37 ^35808614-16-1617-1676


> 📌 [集群对DNS的扩展实现，可以分两种情况，分别是基于Core DNS的实现和基于云解析DNS的实现。前一种实现适用于专有版和托管版集群，后一种实现适用于Serverless版集群。](<weread://bestbookmark?bookId=35808614&chapterUid=16&rangeStart=2238&rangeEnd=2340>)
> ⏱ 2021-06-27 10:43:24 ^35808614-16-2238-2340


> 📌 [首先是Kubernetes服务发现机制。Core DNS在收到Pod发出的域名解析请求的时候，第一步是去Kubernetes查询。
   其次是云DNS服务。如果Core DNS从Kubernetes得到的响应是找不到对应的域名，则会进一步去云DNS服务查询。](<weread://bestbookmark?bookId=35808614&chapterUid=16&rangeStart=2405&rangeEnd=2544>)
> ⏱ 2021-06-27 10:47:27 ^35808614-16-2405-2544

#### 1.6 总结

> 📌 [总的来说，我们可以把Kubernetes on Cloud看作云原生技术栈的主框架，所有其他的扩展，包括服务网格等，都使这个主框架更加丰富。](<weread://bestbookmark?bookId=35808614&chapterUid=17&rangeStart=450&rangeEnd=520>)
> ⏱ 2021-06-27 11:20:12 ^35808614-17-450-520


> 📌 [章以分层的方法，研究了Kubernetes on Cloud的组成原理，包括了云资源层、单机系统层、集群系统层，以及功能扩展层。我们的研究基于阿里云容器服务Kubernetes版。](<weread://bestbookmark?bookId=35808614&chapterUid=17&rangeStart=534&rangeEnd=624>)
> ⏱ 2021-06-27 11:20:01 ^35808614-17-534-624

### 第2章 认识集群的大脑

> 📌 [当我们尝试去理解Kubernetes工作原理的时候，控制器肯定是一个难点。我们经常听到的几个概念，如声明式API、Operator、面向终态设计等，背后其实都是在讲一件事情，就是控制器模式。](<weread://bestbookmark?bookId=35808614&chapterUid=18&rangeStart=500&rangeEnd=595>)
> ⏱ 2021-06-27 11:20:25 ^35808614-18-500-595


> 📌 [Kubernetes控制器模式不易理解，究其原因有两点：一是控制器有很多，具体实现大相径庭，逐一理解不太现实；二是控制器的实现用到了一些比较晦涩的机制，这些机制很难掌握。但是，我们又绕不开控制器模式，因为它是集群的大脑。](<weread://bestbookmark?bookId=35808614&chapterUid=18&rangeStart=608&rangeEnd=718>)
> ⏱ 2021-06-27 11:20:45 ^35808614-18-608-718

#### 2.1 从控制器视角看集群

> 📌 [我们可以看到Kubernetes的简易架构。架构图包括了集群核心数据库Etcd、调度器Scheduler、集群入口API Server、控制器Controller、服务代理Proxy，以及直接管理容器的节点代理Kubelet。](<weread://bestbookmark?bookId=35808614&chapterUid=19&rangeStart=464&rangeEnd=577>)
> ⏱ 2021-06-27 11:44:20 ^35808614-19-464-577


> 📌 [逻辑上来划分，这些组件可以被分为三个部分：核心组件Etcd、对Etcd进行直接操作的入口组件API Server，以及其他组](<weread://bestbookmark?bookId=35808614&chapterUid=19&rangeStart=591&rangeEnd=653>)
> ⏱ 2021-06-27 11:44:49 ^35808614-19-591-653

#### 2.2 控制器的产生与演进

> 📌 [当用户打开门的时候，控制器“观察”到了门的变化，帮助用户打开冰箱内的灯；当用户调节温控器的时候，控制器“观察”到了用户设置的温度，替用户管理制冷系统以便调整冰箱内温度。](<weread://bestbookmark?bookId=35808614&chapterUid=20&rangeStart=1745&rangeEnd=1829>)
> ⏱ 2021-06-27 11:47:40 ^35808614-20-1745-1829


> 📌 [因为冰箱有照明系统和制冷系统，所以与一个控制器管理着两个组件相比，为每个组件分别设置一个控制器是更为合理的选择。同时为了方便管理，可以设置一个控制器管理器来统一维护所有这些控制器，以确保这些控制器在正常工作](<weread://bestbookmark?bookId=35808614&chapterUid=20&rangeStart=2168&rangeEnd=2271>)
> ⏱ 2021-06-27 11:49:03 ^35808614-20-2168-2271


> 📌 [这时我们可以把监控冰箱组件状态变化这件事情，交给一个新的模块Shared Informer来做](<weread://bestbookmark?bookId=35808614&chapterUid=20&rangeStart=2800&rangeEnd=2847>)
> ⏱ 2021-06-27 11:50:44 ^35808614-20-2800-2847


> 📌 [Shared Informer作为控制器的代理，替控制器监控冰箱组件的状态变化，并根据控制器的“喜好”，把不同组件状态的变化通知对应的控制器。
   Shared Informer模块的增加，实际上可以极大地缓解冰箱操作入口的压力。](<weread://bestbookmark?bookId=35808614&chapterUid=20&rangeStart=2848&rangeEnd=2973>)
> ⏱ 2021-06-27 11:50:55 ^35808614-20-2848-2973


> 📌 [Shared Informer方便了控制器对冰箱组件的监控，而这个机制最核心的功能，当然是主动获取组件状态和被动接收组件状态变化的通知。这两个功能加起来，就是List Watcher机制](<weread://bestbookmark?bookId=35808614&chapterUid=20&rangeStart=3331&rangeEnd=3424>)
> ⏱ 2021-06-27 11:52:12 ^35808614-20-3331-3424


> 📌 [假设Shared Informer和冰箱入口通过HTTP协议通信的，那么HTTP分块编码（chunked transfer encoding）就是实现List Watcher的一个好的选择。](<weread://bestbookmark?bookId=35808614&chapterUid=20&rangeStart=3446&rangeEnd=3541>)
> 💭 todo 
> ⏱ 2021-06-27 11:52:36 ^35808614-20-3446-3541

> 📌 [用HTTP分块编码机制实现List Watcher](<weread://bestbookmark?bookId=35808614&chapterUid=20&rangeStart=4115&rangeEnd=4140>)
> ⏱ 2021-06-27 11:53:59 ^35808614-20-4115-4140

#### 2.3 控制器示例

> 📌 [我们比较常用的控制器有Pod控制器、Deployment控制器、Service控制器、Route控制器、ReplicaSet控制器等。这些控制器一部分是由Kube Controller Manager这个管理器实现和管理的，另一部分则是由Cloud Controller Manager实现的，比如Service（服务）控制器和Route（路由）控制器。](<weread://bestbookmark?bookId=35808614&chapterUid=21&rangeStart=617&rangeEnd=794>)
> ⏱ 2021-06-27 11:54:28 ^35808614-21-617-794


> 📌 [增加路由项这件事情，就是由路由控制器来做的](<weread://bestbookmark?bookId=35808614&chapterUid=21&rangeStart=1792&rangeEnd=1813>)
> ⏱ 2021-06-27 11:56:04 ^35808614-21-1792-1813

#### 2.4 总结

> 📌 [总体来说，Kubernetes集群的控制器扮演着集群大脑的角色。有了控制器，Kubernetes集群才摆脱了机械和被动，变成一个自动、智能、有大用的系统。](<weread://bestbookmark?bookId=35808614&chapterUid=22&rangeStart=450&rangeEnd=527>)
> ⏱ 2021-06-27 11:58:52 ^35808614-22-450-527

### 第3章 网络与通信原理

> 📌 [集群网络目前有两种实现方案，分别是Flannel和Terway](<weread://bestbookmark?bookId=35808614&chapterUid=23&rangeStart=582&rangeEnd=613>)
> ⏱ 2021-06-27 12:00:14 ^35808614-23-582-613


> 📌 [Terway和Flannel的不同之处在于，Terway支持Pod使用ENI（弹性网卡），并支持Network Policy特性。](<weread://bestbookmark?bookId=35808614&chapterUid=23&rangeStart=614&rangeEnd=679>)
> ⏱ 2021-06-27 12:00:31 ^35808614-23-614-679

#### 3.1 背景

> 📌 [本地容器之间的通信（相同网络命名空间内容器之间的通信）、不同网络命名空间中容器之间的通信，以及跨节点容器之间的通信。](<weread://bestbookmark?bookId=35808614&chapterUid=24&rangeStart=610&rangeEnd=668>)
> ⏱ 2021-06-27 12:01:08 ^35808614-24-610-668


> 📌 [本地通信使用的是Loopback虚拟网络接口。](<weread://bestbookmark?bookId=35808614&chapterUid=24&rangeStart=768&rangeEnd=791>)
> ⏱ 2021-06-27 12:04:00 ^35808614-24-768-791


> 📌 [不同网络命名空间中容器之间的通信以及跨节点容器之间的通信这两个子问题相对比较难解决，原因就在于通信双方分别使用完全独立的网络协议栈，这就涉及到网络包跨网络命名空间，甚至跨集群节点的转发。](<weread://bestbookmark?bookId=35808614&chapterUid=24&rangeStart=898&rangeEnd=991>)
> ⏱ 2021-06-27 12:04:50 ^35808614-24-898-991

#### 3.2 阿里云Kubernetes集群网络大图

> 📌 [总体上来说，阿里云Kubernetes集群网络搭建完成之后，包括集群的CIDR、VPC路由表、节点网络、节点的podCIDR、节点上的虚拟网桥Cni0、连接Pod和网桥的Veth组等部分](<weread://bestbookmark?bookId=35808614&chapterUid=25&rangeStart=467&rangeEnd=560>)
> ⏱ 2021-06-27 12:07:08 ^35808614-25-467-560


> 📌 [与这三种情况对应的，其实是对集群网络IP地址段的三次划分。三次划分分别是分配集群CIDR、在集群CIDR里划分节点podCIDR，以及在节点podCIDR网段里分配Pod的地址。](<weread://bestbookmark?bookId=35808614&chapterUid=25&rangeStart=1210&rangeEnd=1299>)
> ⏱ 2021-06-27 12:10:08 ^35808614-25-1210-1299

#### 3.3 集群网络搭建

> 📌 [在初始阶段的基础上，集群创建阶段会为集群指定CIDR，如图3-4所示。这个值会以参数的形式传递给集群节点初始化脚本，并被脚本传递给集群节点配置工具Kubeadm。之后Kubeadm会把这个参数固化到控制器管理器的编排文件里。](<weread://bestbookmark?bookId=35808614&chapterUid=26&rangeStart=1009&rangeEnd=1121>)
> ⏱ 2021-06-27 12:11:35 ^35808614-26-1009-1121


> 📌 [经过以上阶段，Kubernetes就有了集群CIDR，以及为每个节点划分的podCIDR。](<weread://bestbookmark?bookId=35808614&chapterUid=26&rangeStart=1640&rangeEnd=1698>)
> ⏱ 2021-06-27 12:12:49 ^35808614-26-1640-1698


> 📌 [在此基础上，集群会把Flanneld部署到每个节点上，进一步为节点搭建Pod使用的网络主干道](<weread://bestbookmark?bookId=35808614&chapterUid=26&rangeStart=1698&rangeEnd=1744>)
> ⏱ 2021-06-27 12:13:28 ^35808614-26-1698-1744


> 📌 [第一个是通过Cloud Controller Manager给每个节点配置一个VPC路由项。路由项的作用是，如果VPC收到的数据包的目标地址属于某个节点的podCIDR子网段，那么VPC会把这个数据包转发到对应的节点上。](<weread://bestbookmark?bookId=35808614&chapterUid=26&rangeStart=2003&rangeEnd=2113>)
> ⏱ 2021-06-27 12:15:46 ^35808614-26-2003-2113


> 📌 [第二个是Flanneld创建虚拟网桥Cni0，以及Cni0相关的主机路由。这些主机路由的作用是，从节点外部进来的网络包，如果其目标地址属于podCIDR，则该网络包会被主机路由转发到Cni0虚拟局域网内。](<weread://bestbookmark?bookId=35808614&chapterUid=26&rangeStart=2126&rangeEnd=2228>)
> ⏱ 2021-06-27 12:15:56 ^35808614-26-2126-2228


> 📌 [这里要注意的是，Cni0其实是在第一个Pod被调度到节点上的时候创建的，但是从逻辑上来说，Cni0属于节点网络，不属于Pod网络，所以在此讲解。](<weread://bestbookmark?bookId=35808614&chapterUid=26&rangeStart=2241&rangeEnd=2313>)
> ⏱ 2021-06-27 12:16:22 ^35808614-26-2241-2313


> 📌 [这个时候，如果集群把一个Pod调度到节点上，Kubelet会调用Flannel CNI插件，为这个Pod创建网络命名空间和Veth设备组。其中一个Veth设备会被加入Cni0虚拟网桥，而另一个Veth设备则被安装到Pod上。这样一来，Pod就和网络主干道连接在了一起](<weread://bestbookmark?bookId=35808614&chapterUid=26&rangeStart=2465&rangeEnd=2598>)
> ⏱ 2021-06-27 12:18:11 ^35808614-26-2465-2598


> 📌 [这里需要强调的是，前一节的Flanneld和这一节的Flannel CNI完全是两个组件。Flanneld是DaemonSet下发到每个节点的Pod，它的作用是搭建网络主干道。而Flannel CNI是节点创建的时候，通过kubernetes-cni这个Rpm包安装的CNI插件，其作用是，被Kubelet调用为具体的Pod创建网络分支。](<weread://bestbookmark?bookId=35808614&chapterUid=26&rangeStart=2620&rangeEnd=2789>)
> ⏱ 2021-06-27 12:21:55 ^35808614-26-2620-2789


> 📌 [比如/run/flannel/subnet.env，是Flanneld创建的为Flannel CNI提供输入的一个环境变量文件](<weread://bestbookmark?bookId=35808614&chapterUid=26&rangeStart=2849&rangeEnd=2912>)
> ⏱ 2021-06-27 12:22:46 ^35808614-26-2849-2912


> 📌 [比如/etc/cni/net.d/10-flannel.conf，是Flanneld拷贝到节点目录给Flannel CNI使用的子网配置文件。](<weread://bestbookmark?bookId=35808614&chapterUid=26&rangeStart=2914&rangeEnd=2985>)
> ⏱ 2021-06-27 12:23:01 ^35808614-26-2914-2985

#### 3.4 通信原理

> 📌 [基于这个网络干道，Pod可以完成图3-7所示的四种通信，分别是本地通信、同节点Pod通信、跨节点Pod通信，以及Pod和Pod之外网络实体的通信。](<weread://bestbookmark?bookId=35808614&chapterUid=27&rangeStart=478&rangeEnd=551>)
> ⏱ 2021-06-27 12:27:01 ^35808614-27-478-551


> 📌 [本地通信说的是Pod内部不同容器之间的通信。因为Pod内网容器共享同一个网络协议栈，所以它们之间的通信可以通过Loopback设备完成。](<weread://bestbookmark?bookId=35808614&chapterUid=27&rangeStart=1016&rangeEnd=1084>)
> ⏱ 2021-06-27 14:13:53 ^35808614-27-1016-1084


> 📌 [同节点Pod之间的通信，是Cni0虚拟网桥内部的通信，相当于一个二层局域网内部设备通信。](<weread://bestbookmark?bookId=35808614&chapterUid=27&rangeStart=1097&rangeEnd=1141>)
> ⏱ 2021-06-27 14:14:16 ^35808614-27-1097-1141


> 📌 [跨节点Pod通信略微复杂一点，但也很直观，发送端数据包通过Cni0网桥的网关流转到节点上，然后经过节点eth0发送给VPC路由。这不会经过任何封包操作。当VPC路由收到数据包时，它通过查询路由表，确认数据包目的地，并把数据包发送给对应的ECS节点。而进入节点之后，因为Flanneld在节点上创建了Cni0的路由，所以数据包会被发送到目的地的Cni0局域网，再到目的地Pod。](<weread://bestbookmark?bookId=35808614&chapterUid=27&rangeStart=1154&rangeEnd=1342>)
> ⏱ 2021-06-27 14:05:45 ^35808614-27-1154-1342


> 📌 [最后一种情况，Pod与非Pod网络的实体通信，需要经过节点上的iptables规则做源地址转换，而此规则就是Flanneld依据命令行--ip-masq选项做的配置](<weread://bestbookmark?bookId=35808614&chapterUid=27&rangeStart=1355&rangeEnd=1437>)
> ⏱ 2021-06-27 14:16:07 ^35808614-27-1355-1437

#### 4.1 节点增加原理

> 📌 [节点的增加涉及的组件有节点准备、ESS（弹性伸缩）、集群管控、Cluster Autoscaler和调度](<weread://bestbookmark?bookId=35808614&chapterUid=30&rangeStart=541&rangeEnd=593>)
> ⏱ 2021-06-27 14:22:26 ^35808614-30-541-593


> 📌 [总体上来说，节点准备就做两件事情：读和写。读即数据收集，写即节点配置](<weread://bestbookmark?bookId=35808614&chapterUid=30&rangeStart=1478&rangeEnd=1512>)
> ⏱ 2021-06-27 14:24:07 ^35808614-30-1478-1512


> 📌 [唯一需要特别说明的是Kubeadm把节点注册到Master的过程，此过程需要新加节点和集群Master之间建立互信。](<weread://bestbookmark?bookId=35808614&chapterUid=30&rangeStart=1802&rangeEnd=1873>)
> ⏱ 2021-06-27 14:24:31 ^35808614-30-1802-1873


> 📌 [如果两个签名一致，则说明cluster-info和bootstrap token来自同一集群](<weread://bestbookmark?bookId=35808614&chapterUid=30&rangeStart=2233&rangeEnd=2279>)
> ⏱ 2021-06-27 14:25:35 ^35808614-30-2233-2279


> 📌 [管控使用了ECS Userdata的特性，把类似以上节点准备的脚本写入ECS Userdata，然后重启ECS并更换系统盘](<weread://bestbookmark?bookId=35808614&chapterUid=30&rangeStart=2695&rangeEnd=2756>)
> ⏱ 2021-06-27 14:27:30 ^35808614-30-2695-2756


> 📌 [当ECS重启之后，会自动执行Userdata里边的脚本，来完成节点添加的过程。](<weread://bestbookmark?bookId=35808614&chapterUid=30&rangeStart=2757&rangeEnd=2796>)
> ⏱ 2021-06-27 14:27:34 ^35808614-30-2757-2796


> 📌 [为了实现自动化，这里引入了另外一个组件Cluster Autoscale](<weread://bestbookmark?bookId=35808614&chapterUid=30&rangeStart=3708&rangeEnd=3744>)
> ⏱ 2021-06-27 14:28:11 ^35808614-30-3708-3744


> 📌 [不同的地方在于，其针对自动伸缩这种场景增加了一些专门的标记](<weread://bestbookmark?bookId=35808614&chapterUid=30&rangeStart=3837&rangeEnd=3866>)
> ⏱ 2021-06-27 14:28:31 ^35808614-30-3837-3866


> 📌 [实现自动增加节点的关键。这里引入了一个新的组件Autoscaler，它以Pod的形式运行在Kubernetes集群中。从理论上来说，我们可以把这个组件当作一个控制器。因为它的作用与控制器类似，基本上还是监听Pod状态，以便在Pod因为节点资源不足而不能被调度时，去修改ESS的伸缩规则来增加新的节点。](<weread://bestbookmark?bookId=35808614&chapterUid=30&rangeStart=4090&rangeEnd=4240>)
> ⏱ 2021-06-27 14:28:52 ^35808614-30-4090-4240


> 📌 [集群调度器衡量资源是否充足的标准是“预订率”，而不是“使用率”](<weread://bestbookmark?bookId=35808614&chapterUid=30&rangeStart=4489&rangeEnd=4520>)
> ⏱ 2021-06-27 14:29:29 ^35808614-30-4489-4520


> 📌 [开启自动伸缩功能的时候，我们需要设置缩容阈值，就是“预订率”的下限。之所以不需要设置扩容阈值，是因为Autoscaler扩容集群依靠的是Pod的调度状态：当Pod因为节点资源“预订率”太高而无法被调度的时候，Autoscaler就会扩容集群。](<weread://bestbookmark?bookId=35808614&chapterUid=30&rangeStart=4568&rangeEnd=4689>)
> ⏱ 2021-06-27 14:31:27 ^35808614-30-4568-4689

#### 4.2 节点减少原理

> 📌 [通过添加已有节点加入的节点，需要三步去移除：管控通过ECS API清除ECS Userdata；管控通过Kubernetes API从集群中删除节点；管控通过ECS InvokeCommand在ECS上执行kubeadm reset命令清理节点。](<weread://bestbookmark?bookId=35808614&chapterUid=31&rangeStart=528&rangeEnd=664>)
> ⏱ 2021-06-27 14:31:57 ^35808614-31-528-664


> 📌 [通过集群扩容加入的节点，则在前面步骤的基础上增加了断开ESS和ECS关系的操作。此操作由管控调用ESS API完成。](<weread://bestbookmark?bookId=35808614&chapterUid=31&rangeStart=664&rangeEnd=722>)
> ⏱ 2021-06-27 14:32:03 ^35808614-31-664-722


> 📌 [经过Cluster Autoscaler动态增加的节点，在集群CPU资源“预订率”降低的时候，由Cluster Autoscaler自动移除释放。其触发点是CPU“预订率](<weread://bestbookmark?bookId=35808614&chapterUid=31&rangeStart=961&rangeEnd=1046>)
> ⏱ 2021-06-27 14:32:11 ^35808614-31-961-1046

#### 4.3 节点池原理

> 📌 [容器服务Kubernetes需要提供更有层次的节点维度的管理功能。为此，我们设计了节点池的概念，利用节点池我们可以对不同节点类型做分组管理。](<weread://bestbookmark?bookId=35808614&chapterUid=32&rangeStart=1099&rangeEnd=1169>)
> ⏱ 2021-06-27 14:33:17 ^35808614-32-1099-1169

#### 4.4 总结

> 📌 [Kubernetes集群节点的增加与减少主要涉及四个组件，分别是Cluster Autoscaler、ESS、管控和节点本身（节点的准备与清理）。](<weread://bestbookmark?bookId=35808614&chapterUid=33&rangeStart=456&rangeEnd=529>)
> ⏱ 2021-06-27 14:34:30 ^35808614-33-456-529


> 📌 [根据场景的不同，我们需要排查不同的组件。其中Cluster Autoscaler是一个普通的Pod，其日志的获取和其他Pod无异。ESS有其专门的控制台，我们可以在控制台排查其伸缩配置、伸缩规则等相关子实例日志和状态。而管控的日志，可以通过查看日志功能来查看。对于节点的准备与清理，其实就是排查对应的脚本的执行过程。](<weread://bestbookmark?bookId=35808614&chapterUid=33&rangeStart=542&rangeEnd=700>)
> ⏱ 2021-06-27 14:34:54 ^35808614-33-542-700

### 第5章 认证与调度系统

> 📌 [比较Kubernetes和单机操作系统，Kubernetes相当于内核，它负责集群软硬件资源管理，并对外提供统一的入口，用户可以通过这个入口来使用集群，和集群沟通。
   ￼](<weread://bestbookmark?bookId=35808614&chapterUid=34&rangeStart=921&rangeEnd=1178>)
> ⏱ 2021-06-27 14:35:26 ^35808614-34-921-1178

#### 5.1 “关在笼子里”的程序

> 📌 [我们使用Go语言写了一个简单的Web服务器程序app.go，这个程序监听2580这个端口。通过HTTP协议访问这个服务的根路径，服务会返回“This is a small app for kubernetes...”字符串。](<weread://bestbookmark?bookId=35808614&chapterUid=35&rangeStart=549&rangeEnd=661>)
> ⏱ 2021-06-27 14:36:05 ^35808614-35-549-661


> 📌 [镜像地址可以拆分成四个部分：仓库地址/命名空间/镜像名称:镜像版本。](<weread://bestbookmark?bookId=35808614&chapterUid=35&rangeStart=2014&rangeEnd=2048>)
> ⏱ 2021-06-27 14:39:50 ^35808614-35-2014-2048

#### 5.2 得其门而入

> 📌 [Kubernetes的API被实现为运行在集群节点上的组件API Server，如图5-3所示。这个组件是典型的Web服务器程序，通过对外暴露http(s)接口来提供服务。](<weread://bestbookmark?bookId=35808614&chapterUid=36&rangeStart=626&rangeEnd=885>)
> ⏱ 2021-06-27 14:40:29 ^35808614-36-626-885


> 📌 [从概念上来讲，数字证书是用来验证网络通信参与者的一个文件。这和学校颁发给学生的毕业证书类似。](<weread://bestbookmark?bookId=35808614&chapterUid=36&rangeStart=1288&rangeEnd=1334>)
> ⏱ 2021-06-27 14:41:10 ^35808614-36-1288-1334


> 📌 [以图5-4为例，假设最右边的参与者是一个网站，最左边的参与者是一个浏览器，浏览器“相信”网站的数据，不是因为网站有证书，也不是因为网站的证书是CA签发的，而是因为浏览器相信最上面的CA，这就是信任关系。](<weread://bestbookmark?bookId=35808614&chapterUid=36&rangeStart=1726&rangeEnd=1827>)
> ⏱ 2021-06-27 14:44:13 ^35808614-36-1726-1827


> 📌 [客户端信任集群CA，所以它信任拥有集群CA签发证书的API Server；反过来，API Server需要信任客户端CA，然后才愿意与客户端通信。](<weread://bestbookmark?bookId=35808614&chapterUid=36&rangeStart=1983&rangeEnd=2056>)
> ⏱ 2021-06-27 14:45:26 ^35808614-36-1983-2056


> 📌 [阿里云Kubernetes集群CA证书和客户端CA证书，在实现上其实是一张证书](<weread://bestbookmark?bookId=35808614&chapterUid=36&rangeStart=2297&rangeEnd=2336>)
> ⏱ 2021-06-27 14:45:43 ^35808614-36-2297-2336


> 📌 [登录集群管理控制台，我们可以看到KubeConfig文件。这个文件包括了客户端证书、集群CA证书，以及其他证书。](<weread://bestbookmark?bookId=35808614&chapterUid=36&rangeStart=2701&rangeEnd=2757>)
> ⏱ 2021-06-27 14:46:22 ^35808614-36-2701-2757


> 📌 [证书使用Base64编码，所以我们可以使用Base64工具解码证书，并使用openssl查看证书文本。](<weread://bestbookmark?bookId=35808614&chapterUid=36&rangeStart=2770&rangeEnd=2821>)
> ⏱ 2021-06-27 14:46:04 ^35808614-36-2770-2821


> 📌 [只有在API Server信任客户端CA证书的情况下，上面的客户端证书才能通过API Server的验证](<weread://bestbookmark?bookId=35808614&chapterUid=36&rangeStart=3070&rangeEnd=3122>)
> ⏱ 2021-06-27 14:47:45 ^35808614-36-3070-3122


> 📌 [kube-apiserver进程通过client-ca-file这个参数指定其信任的客户端CA证书，其指定的证书是/etc/kubernetes/pki/apiserver-ca. crt](<weread://bestbookmark?bookId=35808614&chapterUid=36&rangeStart=3123&rangeEnd=3217>)
> ⏱ 2021-06-27 14:48:01 ^35808614-36-3123-3217


> 📌 [再次，API Server使用的证书，由kube-apiserver的参数tls-cert-file决定，这个参数指向证书/etc/kubernetes/pki/apiserver.crt。这个证书的CN是kube-apiserver，签发者是c0256a，即集群CA证书。](<weread://bestbookmark?bookId=35808614&chapterUid=36&rangeStart=3467&rangeEnd=3604>)
> ⏱ 2021-06-27 14:49:34 ^35808614-36-3467-3604

#### 5.3 择优而居

> 📌 [Master节点和Worker节点](<weread://bestbookmark?bookId=35808614&chapterUid=37&rangeStart=618&rangeEnd=635>)
> ⏱ 2021-06-27 14:50:16 ^35808614-37-618-635


> 📌 [Master节点负责整个集群的管理，其上运行的以集群管理组件为主，这些组件包括实现集群入口的API Server；而Worker节点主要负责承载普通任务。](<weread://bestbookmark?bookId=35808614&chapterUid=37&rangeStart=675&rangeEnd=752>)
> ⏱ 2021-06-27 14:50:24 ^35808614-37-675-752


> 📌 [在Kubernetes集群中，任务被定义为Pod。Pod是集群可承载任务的原子单元。Pod被翻译成容器组，其实是意译，因为一个Pod实际上封装了多个容器化的应用。从原则上讲，被封装在一个Pod里边的容器之间应该存在较大程度上的耦合关系。](<weread://bestbookmark?bookId=35808614&chapterUid=37&rangeStart=765&rangeEnd=883>)
> ⏱ 2021-06-27 14:50:45 ^35808614-37-765-883


> 📌 [调度算法需要解决的问题，是替Pod选择一个舒适的“居所”，让Pod所定义的任务可以在这个节点上顺利地完成。](<weread://bestbookmark?bookId=35808614&chapterUid=37&rangeStart=1224&rangeEnd=1277>)
> ⏱ 2021-06-27 14:51:37 ^35808614-37-1224-1277


> 📌 [为了实现“择优而居”的目标，Kubernetes集群调度算法采用了两步走的策略：第一步，从所有节点中排除不满足条件的节点，这一步是预选；第二步，给剩余的节点打分，最后得分高者胜出，这一步是优选。](<weread://bestbookmark?bookId=35808614&chapterUid=37&rangeStart=1290&rangeEnd=1387>)
> ⏱ 2021-06-27 14:51:48 ^35808614-37-1290-1387


> 📌 [分别是镜像地址、命令及容器的端口。](<weread://bestbookmark?bookId=35808614&chapterUid=37&rangeStart=1608&rangeEnd=1625>)
> ⏱ 2021-06-27 14:52:35 ^35808614-37-1608-1625


> 📌 [集群调度算法被实现为运行在Master节点上的系统组件，这一点和API Server类似。其对应的进程名是kube-scheduler。](<weread://bestbookmark?bookId=35808614&chapterUid=37&rangeStart=2074&rangeEnd=2142>)
> ⏱ 2021-06-27 14:53:36 ^35808614-37-2074-2142


> 📌 [。不同版本的Kubernetes所实现的预选规则有很大的不同，但基本趋势是，预选规则会越来越丰富。](<weread://bestbookmark?bookId=35808614&chapterUid=37&rangeStart=2920&rangeEnd=2969>)
> ⏱ 2021-06-27 14:54:47 ^35808614-37-2920-2969


> 📌 [比较常见的两个预选规则是PodFitsResourcesPred和PodFitsHostPortsPred](<weread://bestbookmark?bookId=35808614&chapterUid=37&rangeStart=2982&rangeEnd=3035>)
> ⏱ 2021-06-27 14:54:56 ^35808614-37-2982-3035


> 📌 [某些类型的存储卷只能挂载到一个节点上，这个规则可以过滤掉不满足Pod对存储卷需求的节点。](<weread://bestbookmark?bookId=35808614&chapterUid=37&rangeStart=3181&rangeEnd=3225>)
> ⏱ 2021-06-27 14:55:44 ^35808614-37-3181-3225


> 📌 [目前，CPU和内存是调度算法考量的两种主要资源，但考量的方式并不是简单地认为剩余CPU、内存资源越多得分就越高。](<weread://bestbookmark?bookId=35808614&chapterUid=37&rangeStart=3843&rangeEnd=3899>)
> ⏱ 2021-06-27 14:56:48 ^35808614-37-3843-3899


> 📌 [除了资源之外，优选算法会考虑其他一些因素，比如Pod与节点的亲和性，或者当一个服务由多个相同Pod组成时，多个Pod在不同节点上的分散程度，这是保证高可用的一种策略。](<weread://bestbookmark?bookId=35808614&chapterUid=37&rangeStart=4541&rangeEnd=4624>)
> ⏱ 2021-06-27 14:59:36 ^35808614-37-4541-4624


> 📌 [最后，调度算法会让所有的得分乘它们的权重，然后求和得到每个节点最终的得分](<weread://bestbookmark?bookId=35808614&chapterUid=37&rangeStart=5107&rangeEnd=5143>)
> ⏱ 2021-06-27 15:00:18 ^35808614-37-5107-5143

#### 5.4 总结

> 📌 [在分析过程中，我们弃用了一些便利的工具，比如kubectl和控制台。我们用了一些更接近底层的方法，比如拆解KubeConfig文件，再比如分析调度器日志来分析认证和调度算法的运作原理。希望这些对大家进一步理解Kubernetes集群有所帮助。](<weread://bestbookmark?bookId=35808614&chapterUid=38&rangeStart=549&rangeEnd=670>)
> ⏱ 2021-06-27 15:01:41 ^35808614-38-549-670

### 第6章 简洁的服务模型

> 📌 [在CNCF（云原生计算基金会）对云原生的定义中，容器、微服务、服务网格、不可变基础设施和声明式API被作为云原生的代表性技术。](<weread://bestbookmark?bookId=35808614&chapterUid=39&rangeStart=455&rangeEnd=518>)
> ⏱ 2021-06-27 15:02:30 ^35808614-39-455-518


> 📌 [容器、不可变基础设施和声明式API的作用是建立一个自动化的、容错性强的应用承载平台](<weread://bestbookmark?bookId=35808614&chapterUid=39&rangeStart=521&rangeEnd=562>)
> ⏱ 2021-06-27 15:02:21 ^35808614-39-521-562


> 📌 [微服务和服务网格的作用则是为应用提供优秀的内部模块间的互通机制和对外服务接口机制。](<weread://bestbookmark?bookId=35808614&chapterUid=39&rangeStart=564&rangeEnd=605>)
> ⏱ 2021-06-27 15:02:26 ^35808614-39-564-605


> 📌 [虽然Kubernetes的服务机制上手比较容易，但是在对云上海量问题的处理过程中，我们发现大多数工程师对服务机制，或者说机制背后的原理不是很清楚，这会严重影响工程师的运维开发效率。](<weread://bestbookmark?bookId=35808614&chapterUid=39&rangeStart=722&rangeEnd=812>)
> ⏱ 2021-06-27 15:02:52 ^35808614-39-722-812

#### 6.1 服务的本质是什么

> 📌 [从概念上来讲，Kubernetes集群的服务，其实就是负载均衡或反向代理。这跟阿里云的负载均衡产品有很多类似的地方。和负载均衡一样，服务有它的IP地址以及前端端口，同时服务后面会挂载多个容器组作为其“后端服务器”，这些“后端服务器”有自己的IP地址以及监听端口](<weread://bestbookmark?bookId=35808614&chapterUid=40&rangeStart=456&rangeEnd=586>)
> ⏱ 2021-06-27 15:03:18 ^35808614-40-456-586


> 📌 [Kubernetes集群是Google多年来自动化运维实践的结晶，这样的实现显然与其自动化运维的哲学是相背离的。](<weread://bestbookmark?bookId=35808614&chapterUid=40&rangeStart=984&rangeEnd=1040>)
> ⏱ 2021-06-27 15:07:22 ^35808614-40-984-1040

#### 6.2 自带通信员

> 📌 [边车（sidecar）模式是微服务领域的核心概念。边车模式换一个通俗一点的说法，就是自带通信员模式。熟](<weread://bestbookmark?bookId=35808614&chapterUid=41&rangeStart=453&rangeEnd=504>)
> ⏱ 2021-06-27 15:07:36 ^35808614-41-453-504

#### 6.3 让服务照进现实

> 📌 [Kubernetes集群的服务本质上是负载均衡，即反向代理；同时我们知道了，在具体实现中，这个反向代理，并不是部署在集群某一个节点上的，而是作为集群节点的sidecar部署在每个节点上的。](<weread://bestbookmark?bookId=35808614&chapterUid=42&rangeStart=467&rangeEnd=561>)
> ⏱ 2021-06-27 15:09:00 ^35808614-42-467-561


> 📌 [在这里让服务“照”进反向代理这个“现实”的，是Kubernetes集群的一个控制器，即kube-proxy。简单来说，kube-proxy作为部署在集群节点上的控制器，通过集群API Server监听着集群状态变化。当有新的服务被创建的时候，kube-proxy会把集群服务的状态、属性，翻译成反向代理的配置](<weread://bestbookmark?bookId=35808614&chapterUid=42&rangeStart=574&rangeEnd=728>)
> ⏱ 2021-06-27 15:09:16 ^35808614-42-574-728

#### 6.4 基于Netfilter的实现

> 📌 [Kubernetes集群节点实现服务反向代理的方法目前主要有三种，即userspace、iptables以及ipvs。](<weread://bestbookmark?bookId=35808614&chapterUid=43&rangeStart=462&rangeEnd=521>)
> ⏱ 2021-06-27 15:10:01 ^35808614-43-462-521


> 📌 [首先我们不能随便切开水管，所以我们要把水管的切口固定下来。以上面的场景为例，我们确保水管只能有一个切口。其次，我们抽象出水的两种变化：物理变化和化学变化，从而可以设计两种处理方式。](<weread://bestbookmark?bookId=35808614&chapterUid=43&rangeStart=1464&rangeEnd=1554>)
> ⏱ 2021-06-27 15:11:22 ^35808614-43-1464-1554


> 📌 [设计这个框架，我们主要做了两件事情，一个是固定水管切口位置，另外一个是抽象并设计出两种水处理方式。理解了这两件事情之后，我们可以来看一下iptables，或者更准确的名称——Netfilter的工作原理。](<weread://bestbookmark?bookId=35808614&chapterUid=43&rangeStart=1957&rangeEnd=2072>)
> ⏱ 2021-06-27 15:11:39 ^35808614-43-1957-2072


> 📌 [Netfilter实际上就是一个过滤器框架。Netfilter在网络包收发及路由的“管道”上，一共“切”了5个口，分别是PREROUTING、FORWARD、POSTROUTING、INPUT以及OUTPUT，同时Netfilter定义了包括NAT、Filter在内的若干个网络包处理方式。](<weread://bestbookmark?bookId=35808614&chapterUid=43&rangeStart=2072&rangeEnd=2217>)
> ⏱ 2021-06-27 15:12:08 ^35808614-43-2072-2217


> 📌 [实现反向代理，归根结底就是做DNAT，即把发送给集群服务IP地址和端口的数据包，修改成发给具体容器组的IP地址和端口](<weread://bestbookmark?bookId=35808614&chapterUid=43&rangeStart=2981&rangeEnd=3039>)
> ⏱ 2021-06-27 15:17:33 ^35808614-43-2981-3039


> 📌 [因为这里需要做的是DNAT，需要改变目的地址，这样的修改必须在路由（Routing）之前发生以保证数据包可以被路由正确处理，所以实现反向代理的规则，需要被加到PREROUTING和OUTPUT两个位置。](<weread://bestbookmark?bookId=35808614&chapterUid=43&rangeStart=3392&rangeEnd=3506>)
> ⏱ 2021-06-27 15:47:49 ^35808614-43-3392-3506


> 📌 [在“过滤器框架”一节，我们看到Netfilter是一个过滤器框架。Netfilter在数据“管道”上“切”了5个口，分别在这5个口上做了一些数据包处理工作。虽然固定切口位置以及网络包处理方式分类已经极大地优化了过滤器框架，但是有一个关键的问题，就是我们还是得在管道上做修改以满足新的功能。换句话说，这个框架没有做到管道和过滤功能两者的彻底解耦。](<weread://bestbookmark?bookId=35808614&chapterUid=43&rangeStart=3874&rangeEnd=4046>)
> ⏱ 2021-06-27 23:14:34 ^35808614-43-3874-4046


> 📌 [为了实现管道和过滤功能两者的解耦，Netfilter用了表这个概念。表就是Netfilter的过滤中心，其核心功能是过滤方式的分类（表），以及每种过滤方式中过滤规则的组织（链）](<weread://bestbookmark?bookId=35808614&chapterUid=43&rangeStart=4059&rangeEnd=4147>)
> ⏱ 2021-06-27 23:14:38 ^35808614-43-4059-4147


> 📌 [把管道和过滤功能解耦之后，所有对数据包的处理都变成了对表的配置。而管道上的5个切口，仅仅变成了流量的出入口，负责把流量发送到过滤中心，并把处理之后的流量沿着管道继续传送下去。](<weread://bestbookmark?bookId=35808614&chapterUid=43&rangeStart=4406&rangeEnd=4493>)
> ⏱ 2021-06-27 23:15:42 ^35808614-43-4406-4493


> 📌 [Netfilter把表中的规则组织成链。表中有针对每个管道切口的默认链，也有我们自己加入的自定义链。默认链是数据的入口，默认链可以通过跳转到自定义链来完成一些复杂的功能。这里允许增加自定义链的好处是显然的。为了完成一个复杂的过滤功能，比如实现Kubernetes集群节点的反向代理，我们可以使用自定义链来使我们的规则模块化。](<weread://bestbookmark?bookId=35808614&chapterUid=43&rangeStart=4506&rangeEnd=4668>)
> ⏱ 2021-06-27 23:24:32 ^35808614-43-4506-4668

#### 6.5 总结

> 📌 [服务本质上是负载均衡。](<weread://bestbookmark?bookId=35808614&chapterUid=44&rangeStart=535&rangeEnd=546>)
> ⏱ 2021-06-27 23:25:22 ^35808614-44-535-546


> 📌 [服务负载均衡的实现采用了与服务网格类似的边车模式，而不是LVS类型的独占模式。](<weread://bestbookmark?bookId=35808614&chapterUid=44&rangeStart=578&rangeEnd=617>)
> ⏱ 2021-06-27 23:25:27 ^35808614-44-578-617


> 📌 [kube-proxy本质上是一个集群控制器](<weread://bestbookmark?bookId=35808614&chapterUid=44&rangeStart=649&rangeEnd=670>)
> ⏱ 2021-06-27 23:25:47 ^35808614-44-649-670

### 第7章 监控与弹性能力

> 📌 [云服务的能力可以通过Cloud Provider、CRD Controller、Operator等方式从Kubernetes的标准接口向业务层透出。开发者可以基于Kubernetes来构建自己的云原生应用与平台，Kubernetes成了构建平台的平台。](<weread://bestbookmark?bookId=35808614&chapterUid=45&rangeStart=532&rangeEnd=658>)
> ⏱ 2021-06-27 23:26:28 ^35808614-45-532-658

#### 7.1 阿里云容器服务Kubernetes的监控总览

> 📌 [SLS（日志服务）、ARMS（应用实时监控服务）、AHAS（应用高可用服务）和Cloud Monitor（云监控）。](<weread://bestbookmark?bookId=35808614&chapterUid=46&rangeStart=671&rangeEnd=729>)
> ⏱ 2021-06-27 23:26:51 ^35808614-46-671-729


> 📌 [SLS可以采集三种不同类型的日志。
   ● API Server等核心组件的日志。
   ● Service Mesh和Ingress等接入层的日志。
   ● 应用的标准日志。](<weread://bestbookmark?bookId=35808614&chapterUid=46&rangeStart=1014&rangeEnd=1182>)
> ⏱ 2021-06-27 23:37:32 ^35808614-46-1014-1182


> 📌 [AHAS是架构感知监控，](<weread://bestbookmark?bookId=35808614&chapterUid=46&rangeStart=1980&rangeEnd=1992>)
> ⏱ 2021-06-27 23:40:52 ^35808614-46-1980-1992


> 📌 [AHAS使用网络流量和走向数据，构造并展现出集群的拓扑结构，为业务提供了更高层次的问题诊断方式。](<weread://bestbookmark?bookId=35808614&chapterUid=46&rangeStart=2087&rangeEnd=2135>)
> ⏱ 2021-06-27 23:41:17 ^35808614-46-2087-2135


> 📌 [在Kubernetes社区中，heapster/metrics-server是内置的监控方案，而且Dashboard、HPA等核心组件会依赖于这些内置监控能力提供的性能数据。](<weread://bestbookmark?bookId=35808614&chapterUid=46&rangeStart=2579&rangeEnd=2666>)
> ⏱ 2021-06-27 23:41:51 ^35808614-46-2579-2666


> 📌 [针对节点的诊断能力，阿里云容器服务增强了NPD的覆盖场景，支持了FD文件句柄的监测、NTP时间同步的校验、出入网能力的校验等，并开源了Eventer，支持收集离线Kubernetes的事件数据并发送给SLS、Kafka以及钉钉，实现ChatOps](<weread://bestbookmark?bookId=35808614&chapterUid=46&rangeStart=2816&rangeEnd=2939>)
> ⏱ 2021-06-27 23:42:34 ^35808614-46-2816-2939


> 📌 [Prometheus是Kubernetes生态中三方监控的事实标准，因此阿里云容器服务提供了其安装包供开发者一键集成](<weread://bestbookmark?bookId=35808614&chapterUid=46&rangeStart=3000&rangeEnd=3058>)
> ⏱ 2021-06-27 23:43:11 ^35808614-46-3000-3058

#### 7.2 阿里云容器服务Kubernetes的弹性总览

> 📌 [调度层弹性组件与资源层弹性组件](<weread://bestbookmark?bookId=35808614&chapterUid=47&rangeStart=501&rangeEnd=516>)
> ⏱ 2021-06-27 23:43:47 ^35808614-47-501-516


> 📌 [调度层弹性组件是指所有的弹性动作都是和Pod相关的，与具体的资源情况无关。](<weread://bestbookmark?bookId=35808614&chapterUid=47&rangeStart=870&rangeEnd=907>)
> ⏱ 2021-06-27 23:46:38 ^35808614-47-870-907


> 📌 [HPA是Pod水平伸缩的组件，除了社区支持的Resource Metrics和Custom Metrics，阿里云容器服务Kubernetes还提供了external-metrics-adapter，支持云服务的指标作为弹性伸缩的判断条件，目前已经支持多个产品不同维度的监控指标](<weread://bestbookmark?bookId=35808614&chapterUid=47&rangeStart=952&rangeEnd=1091>)
> ⏱ 2021-06-27 23:46:51 ^35808614-47-952-1091


> 📌 [Virtual kubelet autoscaler是阿里云容器服务Kubernetes开源的组件，和Cluster Autoscaler的原理类似，当Pod由于资源问题无法调度时，弹出的不是节点，而是将Pod绑定到虚拟节点上，并通过ECI的方式启动Pod。](<weread://bestbookmark?bookId=35808614&chapterUid=47&rangeStart=1802&rangeEnd=1931>)
> ⏱ 2021-06-27 23:47:26 ^35808614-47-1802-1931

### 第8章 镜像下载自动化

> 📌 [从顺序上来说，私有镜像自动拉取会首先通过阿里云ACR credential helper组件，再经过Kubernetes集群的API Server和Kubelet组件，最后到Docker容器运行时。但是本章的叙述会从后往前，从最基本的Docker镜像拉取说起。](<weread://bestbookmark?bookId=35808614&chapterUid=49&rangeStart=665&rangeEnd=795>)
> ⏱ 2021-06-27 23:51:48 ^35808614-49-665-795

#### 8.2 理解OAuth 2.0协议

> 📌 [协议OAuth是为了解决上述问题设计的一种标准方案，我们的讨论针对2.0版。与把用户名和密码直接给第三方应用不同，此协议采用了一种间接的方式来达到同样的目的。](<weread://bestbookmark?bookId=35808614&chapterUid=51&rangeStart=461&rangeEnd=540>)
> ⏱ 2021-06-27 23:52:51 ^35808614-51-461-540


> 📌 [简单来说，这个协议其实就做了两件事情：在用户授权的情况下，第三方应用获取Token所表示的临时访问权限，然后第三方应用使用这个Token去获取资源。](<weread://bestbookmark?bookId=35808614&chapterUid=51&rangeStart=920&rangeEnd=994>)
> ⏱ 2021-06-27 23:53:41 ^35808614-51-920-994

#### 8.3 Docker扮演的角色

> 📌 [镜像一般会包括两部分内容：一是manifests文件，这个文件定义了镜像的元数据；二是镜像层，是实际的镜像分层文件](<weread://bestbookmark?bookId=35808614&chapterUid=52&rangeStart=2415&rangeEnd=2472>)
> ⏱ 2021-06-28 00:00:01 ^35808614-52-2415-2472

#### 8.4 Kubernetes实现的私有镜像自动拉取

> 📌 [这个功能的核心，是把docker.json内容编码，并以Secret的方式作为Pod定义的一部分传给Kubelet。](<weread://bestbookmark?bookId=35808614&chapterUid=53&rangeStart=684&rangeEnd=742>)
> ⏱ 2021-06-28 00:00:56 ^35808614-53-684-742


> 📌 [Kubernetes通过变更准入控制（Mutating Admission Control）进一步优化了上面的基本功能](<weread://bestbookmark?bookId=35808614&chapterUid=53&rangeStart=1555&rangeEnd=1614>)
> ⏱ 2021-06-28 00:07:23 ^35808614-53-1555-1614

#### 8.5 阿里云实现的ACR credential helper

> 📌 [这个控制器可以让同时使用阿里云Kubernetes集群和容器镜像服务产品的用户，在不用配置自己用户名和密码的情况下，自动使用私有仓库中的容器镜像。](<weread://bestbookmark?bookId=35808614&chapterUid=54&rangeStart=535&rangeEnd=608>)
> ⏱ 2021-06-28 00:07:37 ^35808614-54-535-608


> 📌 [具体来说，控制器会监听acr-configuration这个ConfigMap的变化，其主要关心acr-registry和watch-namespace这两个配置。](<weread://bestbookmark?bookId=35808614&chapterUid=54&rangeStart=621&rangeEnd=716>)
> ⏱ 2021-06-28 00:07:51 ^35808614-54-621-716

#### 9.2 采集方案介绍

> 📌 [Kubernetes的每个节点都会运行一个Logtail容器，该容器可采集宿主机以及该宿主机上容器的日志，包括标准输出和日志文件。](<weread://bestbookmark?bookId=35808614&chapterUid=58&rangeStart=574&rangeEnd=639>)
> ⏱ 2021-06-28 00:12:57 ^35808614-58-574-639


> 📌 [Logtail以集群Daemonset的方式编排，这保证了每个节点都有一个Logtail容器在运行。](<weread://bestbookmark?bookId=35808614&chapterUid=58&rangeStart=890&rangeEnd=940>)
> ⏱ 2021-06-28 00:13:51 ^35808614-58-890-940


> 📌 [Kubernetes内部会注册自定义资源CRD AliyunLogConfig，并部署Alibaba Log Controller控制器。所以，此方案支持用户通过CRD方式或日志服务控制台两种方式对采集配置进行管理。](<weread://bestbookmark?bookId=35808614&chapterUid=58&rangeStart=1022&rangeEnd=1130>)
> ⏱ 2021-06-28 00:19:17 ^35808614-58-1022-1130

#### 9.3 核心技术介绍

> 📌 [日志服务为Kubernetes新增了一个CRD扩展，名为AliyunLogConfig。同时开发了alibaba-log-controller用于监听AliyunLogConfig事件。](<weread://bestbookmark?bookId=35808614&chapterUid=59&rangeStart=1042&rangeEnd=1135>)
> ⏱ 2021-06-28 00:21:16 ^35808614-59-1042-1135

### 第10章 集群与存储系统

> 📌 [为了能够屏蔽底层不同存储厂商存储实现的细节，Kubernetes引入了Persistent Volume Claim（PVC）、Persistent Volume（PV）、Storage Class（SC）等API原语（Primitive），以及抽象出来一套标准的可以与Kubernetes交互的接口（FlexVolume、SI），将具体的存储实现与Kubernetes自身解耦。](<weread://bestbookmark?bookId=35808614&chapterUid=61&rangeStart=481&rangeEnd=671>)
> ⏱ 2021-06-28 00:28:42 ^35808614-61-481-671

#### 10.1 从应用的状态谈起

> 📌 [在Kubernetes集群中的应用大致可分为无状态应用和有状态应用这两种类型。这两种应用对存储的需求不同。](<weread://bestbookmark?bookId=35808614&chapterUid=62&rangeStart=457&rangeEnd=510>)
> ⏱ 2021-06-28 00:35:18 ^35808614-62-457-510


> 📌 [无状态的应用](<weread://bestbookmark?bookId=35808614&chapterUid=62&rangeStart=599&rangeEnd=619>)
> ⏱ 2021-06-28 00:44:38 ^35808614-62-599-619


> 📌 [Kubernetes使用ReplicaSet来保证应用Pod实例的在线数量。如果应用的某个实例由于某种原因崩溃了（如Pod所在的宿主机出故障了），ReplicaSet会立刻用相同模板创建并启动一个新实例来替代它。](<weread://bestbookmark?bookId=35808614&chapterUid=62&rangeStart=619&rangeEnd=725>)
> ⏱ 2021-06-28 00:42:08 ^35808614-62-619-725


> 📌 [由于是无状态的应用，新实例与旧实例一模一样，所以新实例能做到对旧实例的无损替代。此外，Kubernetes通过负载均衡Service的方式，对外提供一个稳定的访问接口，实现应用的高可用。](<weread://bestbookmark?bookId=35808614&chapterUid=62&rangeStart=738&rangeEnd=831>)
> ⏱ 2021-06-28 00:44:29 ^35808614-62-738-831


> 📌 [有状态的应用](<weread://bestbookmark?bookId=35808614&chapterUid=62&rangeStart=920&rangeEnd=940>)
> ⏱ 2021-06-28 00:44:42 ^35808614-62-920-940


> 📌 [对于有状态的应用，Kubernetes引入了StatefulSet。StatefulSet配合PVC和PV，可以将应用的状态存储到远端。这样的应用Pod在遇到宿主机等的故障迁移后，通过复用之前的远端存储，可实现应用带状态的迁移。](<weread://bestbookmark?bookId=35808614&chapterUid=62&rangeStart=940&rangeEnd=1054>)
> ⏱ 2021-06-28 00:44:50 ^35808614-62-940-1054


> 📌 [而Stateful Set是通过保持其管理的每个Pod的名字的有序性和不变性的方式，建立了Pod名字与该Pod使用的存储（通过PVC来描述）的一一对应关系，从而保证了同名的Pod发布或迁移过程中始终可以使用“同一份”远程存储。](<weread://bestbookmark?bookId=35808614&chapterUid=62&rangeStart=1067&rangeEnd=1180>)
> ⏱ 2021-06-28 00:45:02 ^35808614-62-1067-1180

#### 10.2 基本单元：Pod Volume

> 📌 [Kubernetes中的最小调度单位是Pod，可以认为一个Pod是一个具体的微服务实例，它一般会包含多个容器。这些容器共享根容器Pause的网络命名空间，并可共享在Pod中声明的所有Volume。](<weread://bestbookmark?bookId=35808614&chapterUid=63&rangeStart=464&rangeEnd=562>)
> ⏱ 2021-06-28 00:49:40 ^35808614-63-464-562


> 📌 [Pod Volume是对Docker Volume的一种更高层次的抽象，属于Pod对象的一部分，面向的是应用实例Pod，而不是容器粒度](<weread://bestbookmark?bookId=35808614&chapterUid=63&rangeStart=575&rangeEnd=642>)
> ⏱ 2021-06-28 00:49:50 ^35808614-63-575-642


> 📌 [本地存储：Emptydir、Hostpath等，是主要使用Pod运行的节点上的本地存储。](<weread://bestbookmark?bookId=35808614&chapterUid=63&rangeStart=707&rangeEnd=751>)
> ⏱ 2021-06-28 00:50:29 ^35808614-63-707-751


> 📌 [In-tree（内置）：awsElasticBlockStore、gcePersistentDisk/nfs等。存储插件的实现代码是放在Kubernetes代码仓库中的。
   ● Out-of-tree（外置）：FlexVolume、CSI等网络存储Inline Volume Plugin，存储插件单独实现，特别是，CSI是Volume扩展机制的核心发展方向。](<weread://bestbookmark?bookId=35808614&chapterUid=63&rangeStart=809&rangeEnd=1017>)
> ⏱ 2021-06-28 00:50:36 ^35808614-63-809-1017

#### 10.3 核心设计：PVC与PV体系

> 📌 [在Kubernetes中通过引入PVC和PV资源对象的设计，来解耦Pod和Pod使用的存储的生命周期管理，而PVC和PV资源对象由一组单独的Kubernetes Controller来管理](<weread://bestbookmark?bookId=35808614&chapterUid=64&rangeStart=462&rangeEnd=556>)
> ⏱ 2021-06-28 00:58:14 ^35808614-64-462-556


> 📌 [这样的设计可以给以下常见的场景带来良好的扩展性：
   ● 宿主机故障数据迁移（如StatefulSet管理的Pod带远程Volume迁移）。
   ● 多Pod共享同一个数据Volume（如共享NFS文件系统）。
   ● Volume Snapshot和在线扩容Size等功能的扩展。](<weread://bestbookmark?bookId=35808614&chapterUid=64&rangeStart=557&rangeEnd=779>)
> ⏱ 2021-06-28 00:58:23 ^35808614-64-557-779


> 📌 [简单来说是为了简化用户使用存储的过程，区分存储使用方与存储服务提供方的职责。用户只需通过PVC声明自己需要的存储Size、AccessMode（单Node独占还是多Node共享？只读还是读写访问？）等业务真正关心的需求，而不用关心存储系统的实现细节，PV和其对应的后端复杂信息完全可以交由Kubernetes Cluster或Administrator统一维护和管控。](<weread://bestbookmark?bookId=35808614&chapterUid=64&rangeStart=849&rangeEnd=1033>)
> ⏱ 2021-06-28 01:01:09 ^35808614-64-849-1033


> 📌 [预先声明PV的静态方式：所需存储类型、大小等预先定义和分配好，一般来说相应的存储是预先分配好的，这种使用方式不够灵活](<weread://bestbookmark?bookId=35808614&chapterUid=64&rangeStart=1102&rangeEnd=1160>)
> ⏱ 2021-06-28 01:04:54 ^35808614-64-1102-1160

#### 10.4 与特定存储系统解耦

> 📌 [简单来说，我们对存储系统的核心需求有两个：申请存储空间并将其最终挂载到应用容器中。对用户来说，只需要创建资源对象（PVC）。而真正替我们实现这两个核心需求的，是集群中的存储相关控制器。存储相关控制器会“观察”到资源字段的变化，并触发相应的动作来完成存储申请和挂载等操作。](<weread://bestbookmark?bookId=35808614&chapterUid=65&rangeStart=681&rangeEnd=816>)
> ⏱ 2021-06-28 01:07:04 ^35808614-65-681-816


> 📌 [（1）用户通过API Server创建包含PVC的Pod对象。
   （2）调度器把这个Pod分配给某个节点。
   （3）Kubelet开始等待Volume Manager准备好存储设备。
   （4）PV Controller调用相应Volume Plugin申请存储并创建PV与PVC绑定。
   （5）Attach-Detach Controller或者Kubelet的Volume Manager通过Volume Plugin将存储设备挂载到节点上。
   （6）Volume Manager等待存储设备挂载完成后，将Volume挂载到Pod可访问的目录下。
   （7）Kubelet启动Pod并将存储挂载到相应的容器中。](<weread://bestbookmark?bookId=35808614&chapterUid=65&rangeStart=1109&rangeEnd=1480>)
> ⏱ 2021-06-28 10:56:18 ^35808614-65-1109-1480


> 📌 [总的来说就是通过PV Controller监控PV、PVC、SC等资源对象，然后调用相应的存储插件去申请存储空间，并通过Attach-Detach Controlle或Kubelet Volume Manager将相应存储空间挂载到指定节点上，然后Pod在启动的过程中将其挂载到容器可访问的目录上。](<weread://bestbookmark?bookId=35808614&chapterUid=65&rangeStart=1493&rangeEnd=1642>)
> ⏱ 2021-06-28 11:09:16 ^35808614-65-1493-1642


> 📌 [随着支持Kubernetes的云厂商的不断增加，会对Kubernetes本身的维护和发展造成难以控制的影响。因此从Kubernetes 1.8开始，Kubernetes Storage SIG停止接受in-tree Volume Plugin，并建议所有存储提供商使用out-of-tree Volume Plugin。目前有两种推荐的实现方式：FlexVolume和容器存储接口CSI。](<weread://bestbookmark?bookId=35808614&chapterUid=65&rangeStart=1841&rangeEnd=2035>)
> ⏱ 2021-06-28 11:20:59 ^35808614-65-1841-2035


> 📌 [FlexVolume把Kubelet对它的调用转化为对可执行程序命令行的调用，其基本思路就是把自己实现的卷插件程序放到指定的路径，供Kubelet创建Pod过程中的特定阶段调用，这样通过二进制命令行形式扩展存储插件能够提供的功能非常有限，部署也很不方便。](<weread://bestbookmark?bookId=35808614&chapterUid=65&rangeStart=2166&rangeEnd=2293>)
> ⏱ 2021-06-28 11:23:03 ^35808614-65-2166-2293


> 📌 [CSI通过规定一组标准的网络Client调用接口（gRPC接口），让存储提供商去提供网络服务端的调用实现，这样存储系统就完全是外置的服务进程，甚至可以“跑”在容器中，](<weread://bestbookmark?bookId=35808614&chapterUid=65&rangeStart=2307&rangeEnd=2390>)
> ⏱ 2021-06-28 11:23:58 ^35808614-65-2307-2390

#### 10.5 Kubernetes CSI管控组件容器化部署

> 📌 [通过CSI接口，Kubernetes和Storage Provider变得泾渭分明，存储系统的功能开发从Kubernetes中彻底剥离了出来，并且可以将存储插件以容器化的方式部署，可借助Kubernetes的能力大大提升存储插件的易用性和稳定性。](<weread://bestbookmark?bookId=35808614&chapterUid=66&rangeStart=472&rangeEnd=595>)
> ⏱ 2021-06-28 11:24:19 ^35808614-66-472-595


> 📌 [部署方式是官方推荐的方式，与特定存储相关的组件（Third Storage Vendor Container）完全可以由普通的容器化应用通过Kubernetes来部署，Kubernetes与存储系统的交互也通过社区实现的通用组件（external-provisioner、csi-attacher、node-driver-registrar等）实现了标准化，存储提供方只用实现图中绿色的部分就可以将一个具体的存储系统对接到Kubernetes中供容器化的应用使用。](<weread://bestbookmark?bookId=35808614&chapterUid=66&rangeStart=615&rangeEnd=847>)
> ⏱ 2021-06-28 11:30:43 ^35808614-66-615-847

#### 10.7 总结

> 📌 [Kubernetes通过PVC和PV体系来简化容器化的应用使用存储的方式，同时通过CSI来解耦存储系统和Kubernetes的交互流程并使其标准化](<weread://bestbookmark?bookId=35808614&chapterUid=68&rangeStart=451&rangeEnd=524>)
> ⏱ 2021-06-28 11:56:09 ^35808614-68-451-524

### 第11章 流量路由Ingress

> 📌 [Ingress是Kubernetes集群对外暴露服务的核心方式之一，另外一个方式是云产品负载均衡。](<weread://bestbookmark?bookId=35808614&chapterUid=69&rangeStart=460&rangeEnd=509>)
> ⏱ 2021-06-28 11:56:18 ^35808614-69-460-509

#### 11.1 基本原理

> 📌 [Kubernetes集群有四种类型的服务，分别是ClusterIP、NodePort、LoadBalancer以及ExternalName。](<weread://bestbookmark?bookId=35808614&chapterUid=70&rangeStart=548&rangeEnd=618>)
> ⏱ 2021-06-28 11:57:42 ^35808614-70-548-618


> 📌 [ClusterIP类型的服务只能在集群内访问，而NodePort和LoadBalancer两种类型的服务都可以从集群外部访问。这三种服务有一个共同特点，就是理论上只能通过四层协议来访问。LoadBalancer类型的服务虽然也可以配置对应负载均衡的HTTP/HTTPS属性，但也只提供了简单的代理，无法应对复杂的七层的策略路由场景。](<weread://bestbookmark?bookId=35808614&chapterUid=70&rangeStart=631&rangeEnd=797>)
> ⏱ 2021-06-28 11:58:10 ^35808614-70-631-797


> 📌 [Ingress的存在，正是为了解决以上问题。Ingress的职责是将不同URL的请求转发给不同的服务，以实现复杂路由策略。典型的Ingress组件，是基于Nginx七层代理实现的Nginx Ingress Controller。如图11-1所示，这是一个典型的七层路由的例子。](<weread://bestbookmark?bookId=35808614&chapterUid=70&rangeStart=810&rangeEnd=948>)
> ⏱ 2021-06-28 12:02:10 ^35808614-70-810-948


> 📌 [11.1.4 全局配置和局部配置
   有些场景下，我们需要对Ingress做更复杂的配置，例如让访问日志打印出响应时长以统计Web性能，或将URL重定向到根路径。
   对于常规的Nginx来说，我们只需要修改nginx.conf文件即可。然而对Kubernetes来说，因为Nginx Ingress Controller封装了Nginx，所以我们不能直接修改Nginx的配置。
   正确的做法是，通过在Ingress的编排文件中添加Annotation的方式配置局部参数，或者通过修改nginx-configuration这个ConfigMap的方式来配置全局参数。](<weread://bestbookmark?bookId=35808614&chapterUid=70&rangeStart=3381&rangeEnd=3778>)
> ⏱ 2021-06-28 12:14:38 ^35808614-70-3381-3778


> 📌 [以阿里云的Ingress组件为例，Ingress可以分为三个部分，分别是入口SLB（由nginx-ingress-lb这个Service创建）、控制器以及Nginx代理](<weread://bestbookmark?bookId=35808614&chapterUid=70&rangeStart=3969&rangeEnd=4053>)
> ⏱ 2021-06-28 12:16:09 ^35808614-70-3969-4053

### 第12章 升级设计与实现

> 📌 [在这一章中，我们会对集群升级及其相关的知识进行完整的介绍，包括升级预检、原地升级与替换升级，以及集群升级“三部曲”。](<weread://bestbookmark?bookId=35808614&chapterUid=75&rangeStart=685&rangeEnd=743>)
> ⏱ 2021-06-28 12:33:52 ^35808614-75-685-743

#### 12.1 升级预检

> 📌 [升级难度主要源自两点：一是集群经过长时间的运行，积累了复杂的运行时状态；二是集群已经被进行了各种个性化配置。这两点都会带来升级流程中难以处理的情况，从而导致升级失败。](<weread://bestbookmark?bookId=35808614&chapterUid=76&rangeStart=520&rangeEnd=603>)
> ⏱ 2021-06-28 12:34:48 ^35808614-76-520-603


> 📌 [具体的资源检查项主要有剩余可运行Pod数量、磁盘剩余容量、可用句柄数、进程数，以及可用内存。](<weread://bestbookmark?bookId=35808614&chapterUid=76&rangeStart=2977&rangeEnd=3023>)
> ⏱ 2021-06-28 13:34:31 ^35808614-76-2977-3023


> 📌 [对于剩余的可运行Pod数量，我们需要确保集群至少可以创建一个新Pod，用于运行升级CRD Controller的组件，且被升级的节点至少可以运行一个Pod用于节点升级；对于系统磁盘剩余容量，至少要有1GB的剩余空间用于存储升级临时文件；对于可用句柄数和进程数，要求有10%余量可用；对于内存，至少需要200MB用于升级。](<weread://bestbookmark?bookId=35808614&chapterUid=76&rangeStart=3036&rangeEnd=3196>)
> ⏱ 2021-06-28 13:34:34 ^35808614-76-3036-3196


> 📌 [目前容器服务Kubernetes在升级集群的过程中，除了对管控面板和节点进行升级之外，也会升级集群中的kube-proxy和CoreDNS系统组件。所以在升级之前，我们也需要对kube-proxy和CoreDNS的相关配置进行检查，防止升级后发生错误。](<weread://bestbookmark?bookId=35808614&chapterUid=76&rangeStart=3239&rangeEnd=3365>)
> ⏱ 2021-06-28 13:35:56 ^35808614-76-3239-3365

#### 12.2 原地升级与替代升级

> 📌 [原地升级的优点在于，通过原地替换的方式对节点进行升级，保证了节点上的Pod不会因为集群升级而重建，确保了业务的连贯性。该种升级方式不对底层ECS进行修改和替换，保证了依赖特定节点调度的业务可以正常运行，也对ECS的包年、包月客户更加友好。](<weread://bestbookmark?bookId=35808614&chapterUid=77&rangeStart=1099&rangeEnd=1218>)
> ⏱ 2021-06-28 13:45:17 ^35808614-77-1099-1218


> 📌 [替代升级又称轮转升级。替代升级会逐个将旧版本的节点从集群中移除，并用全新的新版本节点来替换，从而完成整个Kubernetes集群的升级工作。](<weread://bestbookmark?bookId=35808614&chapterUid=77&rangeStart=1474&rangeEnd=1544>)
> ⏱ 2021-06-28 13:48:01 ^35808614-77-1474-1544


> 📌 [替代升级的优点在于，通过将旧版本的节点替换为新版本的节点从而完成集群升级。这个替换的过程相较于原地升级更为“原子化”，也不存在那么复杂的中间状态，所以也不需要在升级之前进行太多的前置检查。](<weread://bestbookmark?bookId=35808614&chapterUid=77&rangeStart=1909&rangeEnd=2003>)
> ⏱ 2021-06-28 13:49:01 ^35808614-77-1909-2003


> 📌 [替代升级的缺点在于，将集群内的节点全部进行替换和重置，所有节点都会经历排水的过程，这就会使集群内的Pod大量迁移重建。在对Pod重建容忍度比较低的业务中可能会引发故障。另一个缺点为节点经历重置后，储存在节点本地磁盘上的数据都会丢失。最后就是这种升级方式可能会带来宿主机IP地址变化等问题，对包年、包月用户也不够友好。](<weread://bestbookmark?bookId=35808614&chapterUid=77&rangeStart=2016&rangeEnd=2174>)
> ⏱ 2021-06-28 13:48:54 ^35808614-77-2016-2174

#### 12.3 升级三部曲

> 📌 [整体升级过程如图12-5所示，可以划分为如下三个步骤。
   （1）滚动升级Master节点。
   （2）分批升级Worker节点。
   （3）升级核心系统组件。](<weread://bestbookmark?bookId=35808614&chapterUid=78&rangeStart=1049&rangeEnd=1159>)
> ⏱ 2021-06-28 13:50:22 ^35808614-78-1049-1159


> 📌 [Master上运行的主要是kube-apiserver、kube-scheduler和kube-controller-manager三大管控组件。升级Master主要就是对这三大组件的升级。](<weread://bestbookmark?bookId=35808614&chapterUid=78&rangeStart=1693&rangeEnd=1801>)
> ⏱ 2021-06-28 13:51:19 ^35808614-78-1693-1801


> 📌 [在专有版集群中，Master三大组件是依靠静态Pod机制运行的，所以升级过程中会依次在所有Master节点上进行如下操作。
   （1）备份节点上的相关配置，主要包括系统组件的Yaml文件。
   （2）修改节点的上配置文件，以适应新版本的Kubernetes。
   （3）升级节点上的kubeadm（升级static Pod的工具）。
   （4）使用kubeadm将static Pod升级到目标版本。
   （5）升级节点上的GPU相关配置（如果有的话）。
   （6）根据备份信息对全新的static Pod进行个性化配置。](<weread://bestbookmark?bookId=35808614&chapterUid=78&rangeStart=1801&rangeEnd=2122>)
> ⏱ 2021-06-28 13:52:04 ^35808614-78-1801-2122


> 📌 [节点的版本是通过节点上的Kubelet进行上报的，也就是说Kubelet的版本号决定了节点的版本号。](<weread://bestbookmark?bookId=35808614&chapterUid=78&rangeStart=2363&rangeEnd=2413>)
> ⏱ 2021-06-28 13:52:23 ^35808614-78-2363-2413


> 📌 [（1）备份节点上的相关配置，包括Kubelet的配置文件等。
   （2）将节点上的CNI升级到与目标版本相匹配的版本。
   （3）将节点上的Kubectl升级到目标版本。
   （4）将节点上的Kubelet升级到目标版本。
   （5）根据节点的信息和Kubelet的目标版本对其进行个性化配置。](<weread://bestbookmark?bookId=35808614&chapterUid=78&rangeStart=2477&rangeEnd=2664>)
> ⏱ 2021-06-28 13:52:39 ^35808614-78-2477-2664


> 📌 [为了控制节点的升级节奏，更好地控制原地升级带来的风险，我们自主研发了用于控制升级任务的CRD。这个CRD的开源版本就是OpenKruise中的BroadcastJob。通过使用该CRD的能力，用户可以对升级过程执行以下精细化的操作。](<weread://bestbookmark?bookId=35808614&chapterUid=78&rangeStart=2677&rangeEnd=2793>)
> ⏱ 2021-06-28 14:18:17 ^35808614-78-2677-2793


> 📌 [慢启动：再开始启动升级后，第一批次先对一个节点进行升级，后面每批次升级的节点数按2的幂指数规律增长，直到达到设定的批次最大值（默认为10%）。](<weread://bestbookmark?bookId=35808614&chapterUid=78&rangeStart=3114&rangeEnd=3185>)
> ⏱ 2021-06-28 19:43:39 ^35808614-78-3114-3185


> 📌 [成功升级Master与Worker之后，我们会对集群中的核心组件进行升级。目前跟随Kubernetes一起进行升级的核心组件主要为kube-proxy和CoreDNS。](<weread://bestbookmark?bookId=35808614&chapterUid=78&rangeStart=3295&rangeEnd=3379>)
> ⏱ 2021-06-28 19:44:37 ^35808614-78-3295-3379


> 📌 [Kubernetes社区为CoreDNS的版本与Kubernetes版本设定了一个对应矩阵](<weread://bestbookmark?bookId=35808614&chapterUid=78&rangeStart=3574&rangeEnd=3619>)
> ⏱ 2021-06-28 23:14:36 ^35808614-78-3574-3619

#### 13.1 问题介绍

> 📌 [当集群节点进入NotReady状态的时候，我们需要做的第一件事情，是检查运行在节点上的Kubelet是否正常。在这个问题出现的时候，使用systemctl命令查看Kubelet状态（Kubelet是Systemd管理的一个daemon）发现它是正常运行的。](<weread://bestbookmark?bookId=35808614&chapterUid=81&rangeStart=1548&rangeEnd=1676>)
> ⏱ 2021-06-28 23:20:04 ^35808614-81-1548-1676


> 📌 [PLEG指的是Pod lifecycle event generator，PLEG是Kubelet用来检查运行时的健康检查机制](<weread://bestbookmark?bookId=35808614&chapterUid=81&rangeStart=2166&rangeEnd=2229>)
> ⏱ 2021-06-28 23:20:37 ^35808614-81-2166-2229


> 📌 [PLEG尝试以一种“中断”的形式，来实现对容器运行时的健康检查](<weread://bestbookmark?bookId=35808614&chapterUid=81&rangeStart=2303&rangeEnd=2334>)
> ⏱ 2021-06-28 23:22:24 ^35808614-81-2303-2334

#### 13.2 Docker栈

> 📌 [Docker作为阿里云Kubernetes集群使用的容器运行时，在1.11版之后，被拆分成了多个组件以适应OCI标准。拆分之后，其包括docker daemon、containerd、containerd-shim和runC。组件containerd负责集群节点上容器的生命周期管理，并向上为docker daemon提供gRPC接口，](<weread://bestbookmark?bookId=35808614&chapterUid=82&rangeStart=564&rangeEnd=732>)
> ⏱ 2021-06-28 23:24:20 ^35808614-82-564-732

#### 13.3 什么是D-Bus

> 📌 [容器运行时的runC命令，是libcontainer的一个简单的封装。这个工具可以用来管理单个容器，比如创建容器和删除容器。](<weread://bestbookmark?bookId=35808614&chapterUid=83&rangeStart=558&rangeEnd=620>)
> ⏱ 2021-06-28 23:29:44 ^35808614-83-558-620


> 📌 [在Linux中，D-Bus是一种进程间进行通信的机制。](<weread://bestbookmark?bookId=35808614&chapterUid=83&rangeStart=1005&rangeEnd=1032>)
> ⏱ 2021-06-28 23:29:32 ^35808614-83-1005-1032


> 📌 [所以我们倾向于认为，是dbus某些相关的数据结构（比如name）的耗尽引起了这个问题。](<weread://bestbookmark?bookId=35808614&chapterUid=83&rangeStart=1498&rangeEnd=1541>)
> ⏱ 2021-07-07 11:13:13 ^35808614-83-1498-1541


> 📌 [D-Bus机制的实现，依赖于一个叫作dbus daemon的组件。如果真的是dbus相关数据结构耗尽，那么重启这个daemon应该可以解决这个问](<weread://bestbookmark?bookId=35808614&chapterUid=83&rangeStart=1783&rangeEnd=1855>)
> ⏱ 2021-06-28 23:30:22 ^35808614-83-1783-1855

#### 13.4 Systemd是硬骨头

> 📌 [Systemd是相当复杂的一个组件，尤其是对没有做过相关开发工作的人来说。排查Systemd的问题我们用到了四个方法：使用（调试级别）日志、core dump、代码分析，以及live debugging](<weread://bestbookmark?bookId=35808614&chapterUid=84&rangeStart=460&rangeEnd=561>)
> ⏱ 2021-06-28 23:31:02 ^35808614-84-460-561


> 📌 [可以看到，在正常系统里，有大量unit创建、删除的消息，但是在有问题的系统里，这个bus上完全没有任何消息](<weread://bestbookmark?bookId=35808614&chapterUid=84&rangeStart=1640&rangeEnd=1693>)
> ⏱ 2021-07-07 11:13:50 ^35808614-84-1640-1693


> 📌 [分析问题发生前后的系统日志，runC在重复地运行一个测试（test），如图13-15所示，这个测试非常频繁，但是当问题发生的时候，这个测试就停止了。所以直觉告诉我们，这个问题可能和这个测试有很大的关系。](<weread://bestbookmark?bookId=35808614&chapterUid=84&rangeStart=2118&rangeEnd=2219>)
> ⏱ 2021-07-07 11:13:58 ^35808614-84-2118-2219


> 📌 [这个报错背后的道理是，systemd使用了一个变量cookie，来追踪自己处理的dbus message。每次在加封一个新的message的时候，systemd会先给cookie的值加1，然后再把这个值复制给这个新的message。](<weread://bestbookmark?bookId=35808614&chapterUid=84&rangeStart=3771&rangeEnd=3887>)
> ⏱ 2021-07-07 11:14:32 ^35808614-84-3771-3887

#### 13.5 问题的解决

> 📌 [原因之一，是Systemd使用了同一个cookie变量来兼容dbus1和dbus2。对于dbus1来说，cookie是32位的，这个值在经过Systemd在三五个月中频繁创建和删除unit之后，是肯定会溢出的；而dbus2的cookie是64位的，可能到了“时间的尽头”它也不会溢出。](<weread://bestbookmark?bookId=35808614&chapterUid=85&rangeStart=471&rangeEnd=613>)
> ⏱ 2021-07-07 11:15:24 ^35808614-85-471-613


> 📌 [另外一个原因是，我们并不能简单地让cookie折返来解决溢出问题。因为这有可能导致Systemd使用同一个cookie来加封不同的消息，这样的结果将是灾难性的。](<weread://bestbookmark?bookId=35808614&chapterUid=85&rangeStart=626&rangeEnd=706>)
> ⏱ 2021-07-07 11:15:33 ^35808614-85-626-706

#### 14.2 节点状态机

> 📌 [Kubernetes集群中，与节点就绪状态有关的组件主要有四个，分别是集群的核心数据库Etcd、集群的入口API Server、节点控制器（Node Controller），以及驻守在集群节点上，直接管理节点的Kubelet，](<weread://bestbookmark?bookId=35808614&chapterUid=89&rangeStart=489&rangeEnd=602>)
> ⏱ 2021-06-29 13:27:06 ^35808614-89-489-602


> 📌 [NodeStatus判断节点就绪状况的一个主要依据就是PLEG。](<weread://bestbookmark?bookId=35808614&chapterUid=89&rangeStart=861&rangeEnd=893>)
> ⏱ 2021-06-29 13:30:31 ^35808614-89-861-893


> 📌 [PLEG是Pod Lifecycle Events Generator的缩写，它的执行逻辑，基本上是定期检查节点上Pod的运行情况，](<weread://bestbookmark?bookId=35808614&chapterUid=89&rangeStart=906&rangeEnd=972>)
> ⏱ 2021-06-29 13:31:09 ^35808614-89-906-972

#### 14.5 无响应的Terwayd

> 📌 [本质上来说，Terway和Terwayd是客户端和服务器的关系，这跟Flannel和Flanneld之间的关系是一样的。Terway按照Kubelet的定义，实现了CNI接口的插件，](<weread://bestbookmark?bookId=35808614&chapterUid=92&rangeStart=497&rangeEnd=588>)
> ⏱ 2021-06-29 13:42:12 ^35808614-92-497-588


> 📌 [这个时候我们可以使用“时间大法”，即假设最早进入等待状态的线程，有很大概率是持有锁的线程。经过调用栈和代码分析，我们发现下面这个是等待时间最长（1595分钟），并且拿了锁的线程，而这个锁会阻碍所有创建或移除Pod网络的线程。](<weread://bestbookmark?bookId=35808614&chapterUid=92&rangeStart=1992&rangeEnd=2104>)
> ⏱ 2021-06-30 08:10:32 ^35808614-92-1992-2104

#### 14.6 原因

> 📌 [第一，Terwayd使用了netlink这个库来管理节点上的虚拟网卡、IP地址及路由等资源，且netlink实现了类似于iproute2的功能；第二，netlink使用socket直接和内核通信；第三，以上线程在recvfrom系统调用上等待。](<weread://bestbookmark?bookId=35808614&chapterUid=93&rangeStart=476&rangeEnd=598>)
> ⏱ 2021-06-30 08:11:02 ^35808614-93-476-598

#### 14.8 总结

> 📌 [在节点就绪状态这种场景下，Kubelet实际上实现了节点的“心跳”机制。Kubelet会定期把节点相关的各种状态同步到集群管控中，这些状态包括内存、PID、磁盘，当然也包括本章中关注的就绪状态等。Kubelet在监控或者管理集群节点的过程中，使用了各种插件来直接操作节点资源，包括网络、磁盘，甚至容器运行时等插件，这些插件的状况，会直接影响Kubelet甚至节点的状态。](<weread://bestbookmark?bookId=35808614&chapterUid=95&rangeStart=451&rangeEnd=636>)
> ⏱ 2021-06-30 08:12:08 ^35808614-95-451-636

### 第15章 命名空间回收机制失效

> 📌 [常见的有网络连接失败、服务器“宕机”、性能不达标、请求响应慢等。](<weread://bestbookmark?bookId=35808614&chapterUid=96&rangeStart=488&rangeEnd=520>)
> ⏱ 2021-06-30 08:12:19 ^35808614-96-488-520

#### 15.1 问题背景介绍

> 📌 [命名空间是Kubernetes集群资源的“收纳”机制，我们可以把相关的资源“收纳”到同一个命名空间里，以避免不相关资源之间不必要的影响。](<weread://bestbookmark?bookId=35808614&chapterUid=97&rangeStart=486&rangeEnd=554>)
> ⏱ 2021-06-30 08:12:37 ^35808614-97-486-554

#### 15.5 节点与Pod的通信

> 📌 [在阿里云Kubernetes集群环境里，API Server使用的是主机网络，即ECS的网络，而Metrics Server使用的是Pod网络。这两者之间的通信，依赖于VPC路由表的转发](<weread://bestbookmark?bookId=35808614&chapterUid=101&rangeStart=516&rangeEnd=609>)
> ⏱ 2021-06-30 08:22:31 ^35808614-101-516-609


> 📌 [检查集群VPC路由表，发现指向Metrics Server所在节点的路由表项缺失，所以API Server和Metrics Server之间的通信出了问题。](<weread://bestbookmark?bookId=35808614&chapterUid=101&rangeStart=790&rangeEnd=868>)
> ⏱ 2021-06-30 08:24:44 ^35808614-101-790-868


> 📌 [为了维持集群VPC路由表项的正确性，阿里云在Cloud Controller Manager内部实现了Route Controller。这个Controller在时刻监听着集群节点状态，以及VPC路由表状态。当发现路由表项缺失的时候，它会自动把缺失的路由表项填写回去。](<weread://bestbookmark?bookId=35808614&chapterUid=101&rangeStart=881&rangeEnd=1015>)
> ⏱ 2021-06-30 08:24:54 ^35808614-101-881-1015


> 📌 [Route Controller在使用集群VPC ID去查找VPC实例的时候，没有办法获取到这个实例的信息。](<weread://bestbookmark?bookId=35808614&chapterUid=101&rangeStart=1336&rangeEnd=1390>)
> ⏱ 2021-06-30 08:25:07 ^35808614-101-1336-1390

#### 15.7 问题回顾

> 📌 [是API Server及其扩展Metrics Server、Namespace Controller、Route Controller，以及VPC路由表和RAM角色授权](<weread://bestbookmark?bookId=35808614&chapterUid=103&rangeStart=486&rangeEnd=570>)
> ⏱ 2021-06-30 08:30:00 ^35808614-103-486-570

#### 16.1 安全组扮演的角色

> 📌 [专有集群和托管集群。这两种形态的最大差别，就是用户对Master的管理权限](<weread://bestbookmark?bookId=35808614&chapterUid=106&rangeStart=473&rangeEnd=510>)
> ⏱ 2021-06-30 08:31:11 ^35808614-106-473-510


> 📌 [专有集群使用资源编排（ROS）模板搭建集群的主框架。其中专有网络是整个集群运行的局域网，云服务器构成集群的节点，安全组构成集群节点的出入防火墙。](<weread://bestbookmark?bookId=35808614&chapterUid=106&rangeStart=577&rangeEnd=649>)
> ⏱ 2021-06-30 08:33:25 ^35808614-106-577-649


> 📌 [另外，集群使用弹性伸缩实现动态扩缩容功能，NAT网关作为集群的网络出口，SLB和EIP实现集群API Server的入口。](<weread://bestbookmark?bookId=35808614&chapterUid=106&rangeStart=662&rangeEnd=723>)
> ⏱ 2021-06-30 08:34:05 ^35808614-106-662-723


> 📌 [与专有集群不同的是，托管集群的Master系统组件以Pod的形式运行在管控集群里。](<weread://bestbookmark?bookId=35808614&chapterUid=106&rangeStart=821&rangeEnd=862>)
> ⏱ 2021-06-30 08:34:24 ^35808614-106-821-862

#### 16.2 安全组与集群网络

> 📌 [云服务器没有太多特殊的地方，只是简单地连接在VPC局域网内的ECS上，而容器组Pod连接在基于Veth网口对、虚拟网桥、VPC路由表所搭建的和VPC相互独立的虚拟三层网络上。](<weread://bestbookmark?bookId=35808614&chapterUid=107&rangeStart=633&rangeEnd=720>)
> ⏱ 2021-06-30 08:36:30 ^35808614-107-633-720


> 📌 [Pod跨节点与其他节点或Pod通信，这种场景下，如果源地址和目的地址都是Pod，则需要安全组入规则放行](<weread://bestbookmark?bookId=35808614&chapterUid=107&rangeStart=1467&rangeEnd=1518>)
> ⏱ 2021-06-30 08:38:45 ^35808614-107-1467-1518


> 📌 [但是经过总结后发现，与安全组有关的通信，从根本上说只有两种情况：一种是Pod之间跨节点通信，另一种是节点或Pod与外网互访。这里的外网可以是公网，也可以是与集群互联互通的IDC或者其他VPC。](<weread://bestbookmark?bookId=35808614&chapterUid=107&rangeStart=1808&rangeEnd=1904>)
> ⏱ 2021-06-30 08:39:29 ^35808614-107-1808-1904

#### 16.3 怎么管理安全组规则

> 📌 [上一节详细分析了安全组在ACK集群通信的时候会涉及的场景，最后的结论是，配置ACK集群的安全组，只需考虑两种情况，一种是Pod之间跨节点通信，一种是集群和外网互访。](<weread://bestbookmark?bookId=35808614&chapterUid=108&rangeStart=458&rangeEnd=540>)
> ⏱ 2021-06-30 08:39:53 ^35808614-108-458-540


> 📌 [ACK集群在创建的时候，默认添加了Pod网段放行入规则，与此同时，保持出规则对所有地址全开放。这使得Pod之间互访没有问题，同时Pod或节点可以随意访问集群以外的网络。](<weread://bestbookmark?bookId=35808614&chapterUid=108&rangeStart=553&rangeEnd=637>)
> ⏱ 2021-06-30 08:43:42 ^35808614-108-553-637


> 📌 [而在默认规则的基础上对集群安全组的配置管理，其实就是在不影响集群功能的情况下，收紧Pod或节点访问外网的能力，和放松集群以外网络对集群的访问限制。](<weread://bestbookmark?bookId=35808614&chapterUid=108&rangeStart=650&rangeEnd=723>)
> ⏱ 2021-06-30 08:44:19 ^35808614-108-650-723


> 📌 [（1）不能限制出方向Pod网段。（2）不能限制集群访问阿里云云服务的内网地址段100.64.0.0/10。（3）不能限制集群访问一部分阿里云云服务的公网地址。](<weread://bestbookmark?bookId=35808614&chapterUid=108&rangeStart=1003&rangeEnd=1108>)
> ⏱ 2021-06-30 08:45:09 ^35808614-108-1003-1108


> 📌 [对于IDC与集群互访这种场景，假设IDC和集群VPC之间已经通过底层的网络产品打通，IDC内部机器和集群节点或者Pod之间，可以通过地址找到对方。那么在这种情况下，只需要在确保出方向规则放行IDC机器网段的情况下，对入规则配置放行IDC机器地址段即可。](<weread://bestbookmark?bookId=35808614&chapterUid=108&rangeStart=1648&rangeEnd=1774>)
> ⏱ 2021-06-30 08:46:05 ^35808614-108-1648-1774


> 📌 [如果把节点加入到多个安全组里，那么这些安全组会依据优先级，从高到低依次匹配规则，这会给配置管理增加复杂度。而把节点分配给多个安全组管理，则会出现脑裂（partition）问题，需要通过安全组之间授权或者增加规则的方式，确保集群节点之间互通。](<weread://bestbookmark?bookId=35808614&chapterUid=108&rangeStart=1970&rangeEnd=2090>)
> ⏱ 2021-06-30 08:46:55 ^35808614-108-1970-2090

#### 16.4 典型问题与解决方案

> 📌 [托管集群默认把节点ECS和管控ENI（弹性网卡）放在同一个安全组里，根据安全组的特性，这保证了ENI和ECS的网卡之间在VPC网络平面上的互通。如果把节点从集群默认安全组里移除并纳入其他安全组的管理中，就会导致集群管控ENI和节点ECS之间无法通信。](<weread://bestbookmark?bookId=35808614&chapterUid=109&rangeStart=671&rangeEnd=796>)
> ⏱ 2021-06-30 09:03:56 ^35808614-109-671-796


> 📌 [这个问题导致的现象比较常见的有，使用kubectl exec命令无法进入Pod终端做管理，使用kubectl logs命令无法查看Pod日志等。其中kubectl exec命令所返回的报错比较清楚，即从API Server连接对应节点10250端口超时，这个端口的监听者就是Kubelet。](<weread://bestbookmark?bookId=35808614&chapterUid=109&rangeStart=809&rangeEnd=954>)
> ⏱ 2021-06-30 09:05:38 ^35808614-109-809-954


> 📌 [此问题的解决方案有三种：一种是将集群节点重新加入集群创建的安全组，另一种是让节点所在的安全组和集群创建的安全组之间互相授权，最后一种是在两个安全组里使用规则让节点ECS和管控ENI的地址段互相放行。](<weread://bestbookmark?bookId=35808614&chapterUid=109&rangeStart=1139&rangeEnd=1238>)
> ⏱ 2021-06-30 09:07:24 ^35808614-109-1139-1238

#### 16.5 总结

> 📌 [通过分析可以看到ACK产品安全组配置管理的三个重点，分别是集群的外网访问控制、集群容器组之间跨节点访问，以及集群使用多个安全组管理。与这三个重点对应的，就是三类常见的问题。](<weread://bestbookmark?bookId=35808614&chapterUid=110&rangeStart=537&rangeEnd=623>)
> ⏱ 2021-06-30 09:15:00 ^35808614-110-537-623

### 第17章 网格应用存活状态异常

> 📌 [Istio is the future（网格就是未来）！基本上，如果对云原生技术趋势有所判断的话，我们肯定会得出这个结论。判断背后的逻辑其实比较简单，当Kubernetes成为容器化应用调度编排领域事实上的标准之后，其扮演的角色将会迅速成为集群的操作系统，像Linux一样无处不在。随着Kubernetes集群所承载的微服务化应用的复杂化，服务治理将被提出更高的要求。Kubernetes本身实现的服务模型虽然比较易用，但在应对复杂场景方面，显然是能力不足的。特别是在链路追踪、熔断等方面。而传统的微服务框架（如Spring Cloud和Dubbo）虽然相对比较成熟，但服务网格把服务治理和应用本身解耦，确确实实给此领域带来了更优秀的思路。Istio作为服务网格的典型实现，某种程度上已经成为网络技术事实上的标准。在本章中我们将分享一个Istio的案例，并借此和大家讨论一下网格技术背后的逻辑，以及阿里云服务网格（ASM）的基本原理。](<weread://bestbookmark?bookId=35808614&chapterUid=111&rangeStart=459&rangeEnd=928>)
> ⏱ 2021-06-30 09:16:35 ^35808614-111-459-928

#### 17.1 在线一半的微服务

> 📌 [这里的Ready列，给出的是每个Pod内部容器的readiness，即就绪状态。每个集群节点上的Kubelet会根据容器本身readiness规则的定义，分别以tcp、http或exec的方式，来确认对应容器的readiness情况。](<weread://bestbookmark?bookId=35808614&chapterUid=112&rangeStart=817&rangeEnd=934>)
> ⏱ 2021-06-30 09:23:38 ^35808614-112-817-934


> 📌 [具体一点，Kubelet作为运行在每个节点上的进程，以tcp/http的方式（从节点网络命名空间到Pod网络命名空间）访问容器定义的接口，或者在容器的命名空间里执行exec定义的命令，来确定容器是否就绪](<weread://bestbookmark?bookId=35808614&chapterUid=112&rangeStart=948&rangeEnd=1049>)
> ⏱ 2021-06-30 09:24:14 ^35808614-112-948-1049


> 📌 [使用kubectl工具拉取第一个details pod的编排模板，可以看到这个Pod里的两个容器只有一个定义了readiness probe。对于未定义readiness probe的容器，Kubelet认为，只要容器里的进程开始运行，容器就进入就绪状态了。所以1/2个就绪Pod意味着，有定义了readiness probe的容器没有通过Kubelet的测试。](<weread://bestbookmark?bookId=35808614&chapterUid=112&rangeStart=1196&rangeEnd=1552>)
> ⏱ 2021-06-30 09:25:00 ^35808614-112-1196-1552

#### 17.2 认识服务网格

> 📌 [虽然每个Pod本质上至少有两个容器，一个是占位符容器pause，另一个是真正的工作容器，但是我们在使用kubectl命令获取Pod列表的时候，Ready列是不包括pause容器的。](<weread://bestbookmark?bookId=35808614&chapterUid=113&rangeStart=495&rangeEnd=585>)
> ⏱ 2021-06-30 09:26:04 ^35808614-113-495-585


> 📌 [当我们让集群中的每一个Pod都“随身”携带一个反向代理的时候，Pod和反向代理就变成了服务网格](<weread://bestbookmark?bookId=35808614&chapterUid=113&rangeStart=966&rangeEnd=1013>)
> ⏱ 2021-06-30 09:26:53 ^35808614-113-966-1013


> 📌 [sidecar模式其实是“自带通信员”模式。有趣的是，在我们把sidecar和Pod绑定在一起的时候，sidecar在出流量转发时扮演着反向代理的角色，而在入流量接收的时候，可以做一些超过反向代理职责的一些事情。](<weread://bestbookmark?bookId=35808614&chapterUid=113&rangeStart=1272&rangeEnd=1378>)
> ⏱ 2021-06-30 09:27:16 ^35808614-113-1272-1378


> 📌 [Istio在Kubernetes基础上实现了服务网格，Isito使用的sidecar容器就是17.1节提到的没有就绪的容器。所以这个问题其实就是，服务网格内部所有的sidecar容器都没有就绪。](<weread://bestbookmark?bookId=35808614&chapterUid=113&rangeStart=1391&rangeEnd=1488>)
> ⏱ 2021-06-30 09:27:31 ^35808614-113-1391-1488

#### 17.3 代理与代理的生命周期管理

> 📌 [在服务网格里，一个Pod内部除了本身处理业务的容器之外，还有istio-proxy这个sidecar容器。正常情况下，istio-proxy会启动两个进程，pilot-agent和Envoy。](<weread://bestbookmark?bookId=35808614&chapterUid=114&rangeStart=793&rangeEnd=889>)
> ⏱ 2021-06-30 09:31:00 ^35808614-114-793-889


> 📌 [Envoy是实际上负责流量管理等功能的代理，从业务容器出、入的数据流，都必须经过Envoy；而pilot-agent负责维护Envoy的静态配置，并且管理Envoy的生命周期。](<weread://bestbookmark?bookId=35808614&chapterUid=114&rangeStart=911&rangeEnd=999>)
> ⏱ 2021-06-30 09:31:28 ^35808614-114-911-999


> 📌 [进入容器之后，我们使用netstat命令查看监听，我们会发现，监听readiness probe端口15020的，其实是pilot-agent进程。](<weread://bestbookmark?bookId=35808614&chapterUid=114&rangeStart=1706&rangeEnd=1780>)
> ⏱ 2021-06-30 09:37:34 ^35808614-114-1706-1780

#### 17.4 就绪检查的实现

> 📌 [实际上pilot-agent就绪检查接口的实现正是如此，如图17-5所示。这个接口在收到请求之后，会去调用代理Envoy的server_info接口。调用所使用的IP地址是localhost。这非常好理解，因为这是同一个Pod内部进程通信。使用的端口是Envoy的proxyAdminPort，即15000。](<weread://bestbookmark?bookId=35808614&chapterUid=115&rangeStart=605&rangeEnd=759>)
> ⏱ 2021-06-30 10:33:19 ^35808614-115-605-759


> 📌 [实际上是Envoy从控制面Pilot获取动态配置失败。](<weread://bestbookmark?bookId=35808614&chapterUid=115&rangeStart=1605&rangeEnd=1632>)
> ⏱ 2021-06-30 10:33:55 ^35808614-115-1605-1632

#### 17.5 控制面和数据面

> 📌 [。控制面和数据面模式，可以说无处不在](<weread://bestbookmark?bookId=35808614&chapterUid=116&rangeStart=504&rangeEnd=522>)
> ⏱ 2021-06-30 10:34:11 ^35808614-116-504-522


> 📌 [这里的DHCP服务器就是控制面，而每个动态获取IP的电脑就是数据面。](<weread://bestbookmark?bookId=35808614&chapterUid=116&rangeStart=630&rangeEnd=664>)
> ⏱ 2021-06-30 10:34:27 ^35808614-116-630-664


> 📌 [Istio的控制面Pilot使用gRPC协议对外暴露接口istio-pilot.istio-system:15010](<weread://bestbookmark?bookId=35808614&chapterUid=116&rangeStart=1109&rangeEnd=1167>)
> ⏱ 2021-06-30 10:38:26 ^35808614-116-1109-1167

#### 17.6 简单的原因

> 📌 [但是客户删除、重建了kube-dns服务，且没有指定服务IP地址，这实际上导致集群DNS的地址改变了，这也是所有的sidecar都无法访问Pilot的原因。](<weread://bestbookmark?bookId=35808614&chapterUid=117&rangeStart=796&rangeEnd=874>)
> ⏱ 2021-06-30 10:44:26 ^35808614-117-796-874

#### 17.7 阿里云服务网格（ASM）介绍

> 📌 [阿里云服务网格（Alibaba Cloud Service Mesh，简称ASM）提供了一个全托管式的服务网格平台，极大地减轻了开发与运维人员的工作负担。](<weread://bestbookmark?bookId=35808614&chapterUid=118&rangeStart=529&rangeEnd=606>)
> ⏱ 2021-06-30 10:45:01 ^35808614-118-529-606

### 第18章 网格自签名根证书过期

> 📌 [用户的某一个Kubernetes集群节点重启之后，无法成功创建Istio虚拟服务和应用Pod。诊断过程较为曲折，有一定参考价值。](<weread://bestbookmark?bookId=35808614&chapterUid=120&rangeStart=490&rangeEnd=554>)
> ⏱ 2021-06-30 10:50:09 ^35808614-120-490-554

#### 18.1 连续重启的Citadel

> 📌 [Citadel是Istio的证书分发中心。证书即某个实体的身份证明，可以直接代表实体本身参与信息交流活动。Citadel作为证书分发中心，负责服务网格中每个服务身份证书的创建任务，以保障服务之间安全交流。](<weread://bestbookmark?bookId=35808614&chapterUid=121&rangeStart=461&rangeEnd=563>)
> ⏱ 2021-06-30 10:52:39 ^35808614-121-461-563


> 📌 [我们观察到的第一个现象是，Citadel再也无法启动了。这直接导致集群无法创建新的虚拟服务和Pod实例。观察Citadel，发现其连续重启，并输出以下报错信息。](<weread://bestbookmark?bookId=35808614&chapterUid=121&rangeStart=584&rangeEnd=664>)
> ⏱ 2021-06-30 10:54:19 ^35808614-121-584-664

#### 18.2 一般意义上的证书验证

> 📌 [证书的签发关系，会把证书连接成一棵证书签发关系树，如图18-1所示。顶部是根证书，一般由可信第三方持有，根证书都是自签名的，即其不需要其他机构来对其身份提供证明。其他层级的CA证书，都是由上一层的CA证书签发的。最底层的证书，是给具体应用使用的证书。
   验证这棵“树”上的证书，分两种情况。
   ● 根证书验证。因为根证书既是签发者，又是被签发者，所以根证书验证只需要提供根证书本身，一般都能验证成功。
   ● 其他证书验证。需要提供证书本身，以及其上层的所有CA证书，包括根证书。](<weread://bestbookmark?bookId=35808614&chapterUid=122&rangeStart=459&rangeEnd=765>)
> ⏱ 2021-06-30 10:58:34 ^35808614-122-459-765

#### 18.4 大神定理

> 📌 [判断这是CA证书过期问题。使用Istio官方提供的证书验证脚本root-transition.sh，很快证实了他的判断。](<weread://bestbookmark?bookId=35808614&chapterUid=124&rangeStart=584&rangeEnd=644>)
> ⏱ 2021-06-30 10:58:54 ^35808614-124-584-644

#### 18.5 Citadel证书体系

> 📌 [问题解决了，这里总结一下Citadel证书体系。大多数用户使用Isito的时候，都会选择使用自签名的根证书。如图18-2所示，自签名根证书、证书，以及证书使用者sidecar三者之间有三种关系。
   ● 根证书和证书之间的签发关系。这种关系，保证了信任的传递性质。
   ● 证书和sidecar之间的持有和被持有关系。从某种意义上说，这是在Pod/sidecar和证书之间画上了等号。
   ● 根证书和sidecar之间的信任关系。与前两种关系一起考虑，sidecar信任根证书签发的所有证书。](<weread://bestbookmark?bookId=35808614&chapterUid=125&rangeStart=460&rangeEnd=788>)
> ⏱ 2021-06-30 11:00:12 ^35808614-125-460-788


> 📌 [三条即可保证，在互相通信的时候，Pod/sidecar之间可以成功完成TLS双向认证。](<weread://bestbookmark?bookId=35808614&chapterUid=125&rangeStart=1033&rangeEnd=1076>)
> ⏱ 2021-06-30 11:00:08 ^35808614-125-1033-1076

#### 18.6 经验

> 📌 [Every single bit matters](<weread://bestbookmark?bookId=35808614&chapterUid=126&rangeStart=612&rangeEnd=636>)
> ⏱ 2021-06-30 11:02:06 ^35808614-126-612-636

#### 18.7 总结

> 📌 [在Istio比较早期的版本中，自签名CA证书有效期只有一年时间，如果使用老版本Istio超过一年，就会遇到这个问题。当证书过期之后，我们创建新的虚拟服务或者Pod，都会因为CA证书过期而失败。而这时如果要重启Citadel，它会读取过期证书并验证其有效性，就会出现以上Cidatel不能启动的问题。](<weread://bestbookmark?bookId=35808614&chapterUid=127&rangeStart=451&rangeEnd=600>)
> ⏱ 2021-06-30 11:05:41 ^35808614-127-451-600


> 📌 [这个CA证书在Kubernetes集群中是以istio-ca-secret命名的Secret，我们可以使用openssl解码证书来查看有效期。这个问题比较简单的处理方法，就是删除这个Secret，并重启Citadel，这时Citadel会转而采用新建和验证自签名CA证书的逻辑并刷新CA证书。我们也可以参考官方网站页面extending self-signed certificate lifetime中的方式进行处理。](<weread://bestbookmark?bookId=35808614&chapterUid=127&rangeStart=613&rangeEnd=823>)
> ⏱ 2021-06-30 11:05:36 ^35808614-127-613-823


# 读书笔记
## 2.2 控制器的产生与演进
### 划线评论
> 📌 假设Shared Informer和冰箱入口通过HTTP协议通信的，那么HTTP分块编码（chunked transfer encoding）就是实现List Watcher的一个好的选择。 ^18800063-7rmUO2KRt
    💭 todo
    ⏱ 2021-06-27 11:53:01
## 3.3 集群网络搭建
### 划线评论
> 📌 CIDR ^18800063-7rmW88Bms
    💭 todo
    ⏱ 2021-06-27 12:13:14
## 3.4 通信原理
### 划线评论
> 📌 二层局域网内部设备 ^18800063-7rn44mWsr
    💭 todo
    ⏱ 2021-06-27 14:14:28
### 划线评论
> 📌 Flanneld依据命令行--ip-masq选项做的配置 ^18800063-7rn4bS0ub
    💭 todo
    ⏱ 2021-06-27 14:16:19
## 5.1 “关在笼子里”的程序
### 划线评论
> 📌 依赖系统里的库文件。 ^18800063-7rn5ExQB0
    💭 todo
    ⏱ 2021-06-27 14:38:38
## 5.2 得其门而入
### 划线评论
> 📌 最后，客户端需要验证上面这张API Server的证书，因而KubeConfig文件里包含了其签发者，即集群CA证书。对比集群CA证书和客户端CA证书，发现两张证书完全一样，这符合我们的预期。 ^18800063-7rn6mrcQc
    💭 Todo
    ⏱ 2021-06-27 14:49:27
## 7.1 阿里云容器服务Kubernetes的监控总览
### 划线评论
> 📌 针对节点的诊断能力，阿里云容器服务增强了NPD的覆盖场景，支持了FD文件句柄的监测、NTP时间同步的校验、出入网能力的校验等，并开源了Eventer，支持收集离线Kubernetes的事件数据并发送给SLS、Kafka以及钉钉，实现ChatOps。 ^18800063-7rnFiV1KQ
    💭 todo
    ⏱ 2021-06-27 23:43:00
## 7.3 总结
### 划线评论
> 📌  ^18800063-7rnFPSrtV
    💭 Todo
    ⏱ 2021-06-27 23:51:07
## 13.1 问题介绍
### 划线评论
> 📌 PLEG ^18800063-7rpal8BrM
    💭 Todo
    ⏱ 2021-06-28 23:23:33
## 14.3 就绪三分钟
### 划线评论
> 📌 relist是检查的主函数。 ^18800063-7rq4bDokT
    💭 Todo
    ⏱ 2021-06-29 13:36:16

# 本书评论
## 书评 No.1
7小时49分，第一次读GTS同事写的K8S书，行文流畅，适合使用阿里云ACK和ASM的用户阅读。理论篇的Netfilter过滤器模型，控制器的冰箱模型比较生动。实践篇比较精彩，特别是node notready的几个详细排查案例，kube-dns未配置istio解析而导致sidecar异常的案例。期待第二版，可以更好。 ^18800063-7rrrrB5KB
⏱ 2021-06-30 11:18:03
