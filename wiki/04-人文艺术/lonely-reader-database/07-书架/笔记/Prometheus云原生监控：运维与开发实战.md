# 《Prometheus云原生监控：运维与开发实战》

**作者**：朱政科
**阅读进度**：28
**笔记统计**：4 条划线 / 0 条想法 / 2 个书签
**链接**：[打开阅读](https://weread.qq.com/book-detail?type=1&v=23d328c072106cb723d1641)

---

## 3.4 第三方专业可视化工具——Grafana

> Grafana[1]是CNCF下可视化面板的Go语言项目，有图表和布局展示，以及功能齐全的度量仪表盘和图形编辑器，主要用于大规模指标数据的可视化展示，是网络架构和应用分析中最流行的时序数据展示工具，目前支持绝大部分时序数据库，支持Graphite、Elasticsearch、InfluxDB、Prometheus、CloudWatch、MySQL和OpenTSDB等数据源

*2023-03-21*

## 3.5 Grafana高级模板

> https://grafana.com/grafana/dashboards是Grafana提供的官方大盘模板网站，在这里可以搜到很多与开源软件监控指标相关的现成的模板，也可以学到企业级定制中间件、系统监控模板的可视化相关方法

*2023-03-21*

## 4.3 Prometheus的4大指标类型

> Prometheus有4大指标类型（Metrics Type），分别是Counter（计数器）、Gauge（仪表盘）、Histogram（直方图）和Summary（摘要）

*2023-03-21*

## 4.3.1 计数器

> PromQL要先执行rate()再执行sum()，不能执行完sum()再执行rate()。

*2023-03-21*
