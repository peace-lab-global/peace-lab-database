---
doc_type: weread-highlights-reviews
bookId: "27112449"
title: Flink入门与实战
reviewCount: 0
noteCount: 24
author: 徐葳
cover: https://cdn.weread.qq.com/weread/cover/32/YueWen_27112449/t6_YueWen_27112449.jpg
readingStatus: "2"
progress: 18%
readingTime: 0小时47分钟
readingDate: 1970-01-01
isbn: 9787115516787
lastReadDate: 2021-07-15

---
# 元数据
> [!abstract] Flink入门与实战
> - ![ Flink入门与实战|200](https://cdn.weread.qq.com/weread/cover/32/YueWen_27112449/t6_YueWen_27112449.jpg)
> - 书名： Flink入门与实战
> - 作者： 徐葳
> - 简介： 本书旨在帮助读者从零开始快速掌握Flink的基本原理与核心功能。本书首先介绍了Flink的基本原理和安装部署，并对Flink中的一些核心API进行了详细分析。然后配套对应的案例分析，分别使用Java代码和Scala代码实现案例。最后通过两个项目演示了Flink在实际工作中的一些应用场景，帮助读者快速掌握Flink开发。学习本书需要大家具备一些大数据的基础知识，比如Hadoop、Kafka、Redis、Elasticsearch等框架的基本安装和使用。本书也适合对大数据实时计算感兴趣的读者阅读。学习本书需要大家具备一些大数据的基础知识，例如Hadoop、Kafka、Redis、Elasticsearch等框架的基本安装和使用。本书也适合对大数据实时计算感兴趣的爱好者阅读。
> - 出版时间： 2019-10-01 00:00:00
> - ISBN： 9787115516787
> - 分类： 计算机-编程设计
> - 出版社： 人民邮电出版社
> - PC地址：https://weread.qq.com/web/reader/9a7328e0719db4019a750ab

# 高亮划线
## 前言

> 📌 [大数据计算引擎的发展经历了几个过程，从第1代的MapReduce，到第2代基于有向无环图的Tez，第3代基于内存计算的Spark，再到第4代的Flink。](<weread://bestbookmark?bookId=27112449&chapterUid=4&rangeStart=410&rangeEnd=487>)
> ⏱ 2021-07-15 16:34:18 ^27112449-4-410-487


> 📌 [Flink主要包括DataStream API、DataSet API、Table API、SQL、Graph API和FlinkML等](<weread://bestbookmark?bookId=27112449&chapterUid=4&rangeStart=569&rangeEnd=637>)
> ⏱ 2021-07-15 16:34:36 ^27112449-4-569-637


> 📌 [现在Flink也有自己的生态圈，涉及离线数据处理、实时数据处理、SQL操作、图计算和机器学习库等](<weread://bestbookmark?bookId=27112449&chapterUid=4&rangeStart=638&rangeEnd=686>)
> ⏱ 2021-07-15 16:34:51 ^27112449-4-638-686

### 1.1 Flink原理分析

> 📌 [•  分布式：Flink程序可以运行在多台机器上。
   •  高性能：处理性能比较高。
   •  高可用：由于Flink程序本身是稳定的，因此它支持高可用性（High Availability，HA）。
   •  准确：Flink可以保证数据处理的准确性。](<weread://bestbookmark?bookId=27112449&chapterUid=11&rangeStart=613&rangeEnd=794>)
> ⏱ 2021-07-15 16:36:45 ^27112449-11-613-794


> 📌 [容错：Flink提供有状态的计算，可以记录数据的处理状态，当数据处理失败的时候，能够无缝地从失败中恢复，并保持Exactly-once。](<weread://bestbookmark?bookId=27112449&chapterUid=11&rangeStart=1040&rangeEnd=1108>)
> ⏱ 2021-07-15 16:40:24 ^27112449-11-1040-1108


> 📌 [高吞吐表示单位时间内可以处理的数据量很大，低延迟表示数据产生以后可以在很短的时间内对其进行处理](<weread://bestbookmark?bookId=27112449&chapterUid=11&rangeStart=1456&rangeEnd=1503>)
> ⏱ 2021-07-15 16:39:58 ^27112449-11-1456-1503

### 1.2 Flink架构分析

> 📌 [Flink架构可以分为4层，包括Deploy层、Core层、API层和Library层](<weread://bestbookmark?bookId=27112449&chapterUid=12&rangeStart=397&rangeEnd=440>)
> ⏱ 2021-07-15 16:40:57 ^27112449-12-397-440

### 1.3 Flink基本组件

> 📌 [在Hadoop中实现一个MapReduce需要两个阶段——Map和Reduce，而在Storm中实现一个Topology则需要Spout和Bolt组件](<weread://bestbookmark?bookId=27112449&chapterUid=13&rangeStart=421&rangeEnd=496>)
> ⏱ 2021-07-15 16:43:32 ^27112449-13-421-496


> 📌 [Flink中提供了3个组件，包括DataSource、Transformation和DataSink。](<weread://bestbookmark?bookId=27112449&chapterUid=13&rangeStart=553&rangeEnd=604>)
> ⏱ 2021-07-15 16:44:16 ^27112449-13-553-604


> 📌 [Flink Job=DataSource+Transformation+DataSink](<weread://bestbookmark?bookId=27112449&chapterUid=13&rangeStart=1004&rangeEnd=1048>)
> ⏱ 2021-07-15 16:47:50 ^27112449-13-1004-1048

### 1.4 Flink流处理（Streaming）与批处理（Batch）

> 📌 [Spark Streaming采用了一种Micro-Batch架构，即把输入的数据流切分成细粒度的Batch，并为每一个Batch数据提交一个批处理的Spark任务，所以Spark Streaming本质上还是基于Spark批处理系统对流式数据进行处理，和Storm等完全流式的数据处理方式完全不同。](<weread://bestbookmark?bookId=27112449&chapterUid=14&rangeStart=574&rangeEnd=724>)
> ⏱ 2021-07-15 16:48:16 ^27112449-14-574-724


> 📌 [在执行引擎层级，流处理系统与批处理系统最大的不同在于节点间的数据传输方式。](<weread://bestbookmark?bookId=27112449&chapterUid=14&rangeStart=781&rangeEnd=818>)
> ⏱ 2021-07-15 16:48:37 ^27112449-14-781-818


> 📌 [对于一个流处理系统，其节点间数据传输的标准模型是，在处理完成一条数据后，将其序列化到缓存中，并立刻通过网络传输到下一个节点，由下一个节点继续处理](<weread://bestbookmark?bookId=27112449&chapterUid=14&rangeStart=850&rangeEnd=922>)
> ⏱ 2021-07-15 16:51:39 ^27112449-14-850-922


> 📌 [而对于一个批处理系统，其节点间数据传输的标准模型是，在处理完成一条数据后，将其序列化到缓存中，当缓存写满时，就持久化到本地硬盘上；在所有数据都被处理完成后，才开始将其通过网络传输到下一个节点。](<weread://bestbookmark?bookId=27112449&chapterUid=14&rangeStart=923&rangeEnd=1019>)
> ⏱ 2021-07-15 16:53:30 ^27112449-14-923-1019


> 📌 [对应的是流处理系统对低延迟和批处理系统对高吞吐的要求](<weread://bestbookmark?bookId=27112449&chapterUid=14&rangeStart=1293&rangeEnd=1319>)
> ⏱ 2021-07-15 16:55:53 ^27112449-14-1293-1319


> 📌 [Flink以固定的缓存块为单位进行网络数据传输，用户可以通过设置缓存块超时值指定缓存块的传输时机。如果缓存块的超时值为0，则Flink的数据传输方式类似于前面所提到的流处理系统的标准模型，此时系统可以获得最低的处理延迟；如果缓存块的超时值为无限大，则Flink的数据传输方式类似于前面所提到的批处理系统的标准模型，此时系统可以获得最高的吞吐量。](<weread://bestbookmark?bookId=27112449&chapterUid=14&rangeStart=1382&rangeEnd=1554>)
> ⏱ 2021-07-15 16:56:28 ^27112449-14-1382-1554


> 📌 [缓存块的超时值也可以设置为0到无限大之间的任意值，缓存块的超时阈值越小，Flink流处理执行引擎的数据处理延迟就越低，但吞吐量也会降低，反之亦然。通过调整缓存块的超时阈值，用户可根据需求灵活地权衡系统延迟和吞吐量。](<weread://bestbookmark?bookId=27112449&chapterUid=14&rangeStart=1578&rangeEnd=1685>)
> ⏱ 2021-07-15 16:57:07 ^27112449-14-1578-1685

### 1.5 Flink典型应用场景分析

> 📌 [Flink主要应用于流式数据分析场景，目前涉及如下领域。](<weread://bestbookmark?bookId=27112449&chapterUid=15&rangeStart=401&rangeEnd=429>)
> ⏱ 2021-07-15 16:58:00 ^27112449-15-401-429

### 1.6 流式计算框架对比

> 📌 [。
   •  容错机制：Storm和Trident可以通过ACK机制实现数据的容错机制，而Spark Streaming和Flink可以通过CheckPoint机制实现容错机制。](<weread://bestbookmark?bookId=27112449&chapterUid=16&rangeStart=1142&rangeEnd=1242>)
> ⏱ 2021-07-15 17:26:28 ^27112449-16-1142-1242

### 2.1 Flink开发环境分析

> 📌 [开发Flink程序时，可以使用Java或者Scala语言，个人建议使用Scala，因为使用Scala实现函数式编程会比较简洁。](<weread://bestbookmark?bookId=27112449&chapterUid=19&rangeStart=575&rangeEnd=638>)
> ⏱ 2021-07-15 17:30:14 ^27112449-19-575-638


> 📌 [在开发Flink程序的时候，建议使用Maven管理依赖。](<weread://bestbookmark?bookId=27112449&chapterUid=19&rangeStart=692&rangeEnd=720>)
> ⏱ 2021-07-15 17:30:19 ^27112449-19-692-720


> 📌 [在IDEA等开发工具中运行代码的时候，需要把依赖配置中的scope属性注释掉。在编译打JAR包的时候，需要开启scope属性，这样最终的JAR包就不会把这些依赖包也包含进去，因为集群中本身是有Flink的相关依赖的。](<weread://bestbookmark?bookId=27112449&chapterUid=19&rangeStart=2741&rangeEnd=2849>)
> ⏱ 2021-07-15 17:33:34 ^27112449-19-2741-2849

### 2.2 Flink程序开发步骤

> 📌 [开发Flink程序有固定的流程。
   （1）获得一个执行环境。
   （2）加载/创建初始化数据。
   （3）指定操作数据的Transaction算子。
   （4）指定计算好的数据的存放位置。
   （5）调用execute()触发执行程序。](<weread://bestbookmark?bookId=27112449&chapterUid=20&rangeStart=399&rangeEnd=623>)
> ⏱ 2021-07-15 17:34:22 ^27112449-20-399-623


> 📌 [延迟计算的好处：你可以开发复杂的程序，Flink会将这个复杂的程序转成一个Plan，并将Plan作为一个整体单元执行！](<weread://bestbookmark?bookId=27112449&chapterUid=20&rangeStart=771&rangeEnd=830>)
> ⏱ 2021-07-15 17:34:33 ^27112449-20-771-830


# 读书笔记

# 本书评论
