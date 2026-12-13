# 参考文献与引用规范（Citation Style Guide）

> 版本：v1.0（2026-07-29）｜适用范围：全库所有内容文档  
> 制定依据：`docs/improvement-plan-2026-07.md` P0-2；对标 Grove Music Online 的学术引用标准

---

## 一、总则

1. **理论 / 历史 / 教学法类文档**（category 为 `theory` / `history` / `pedagogy` / `foundation` / `clinical`）：**必须**包含"## 参考文献"章节，且 ≥ 3 条。
2. **人物 / 厂牌 / 机构档案**（`person` / `label` / `institution` 等）：**建议**包含"## 参考文献"或"## 延伸阅读"章节，新建档案自 2026-08 起强制。
3. **歌单 / 索引类**（`playlist` / `index`）：豁免。
4. 引用格式：西文文献用 **Chicago（注释—书目制，17th ed.）**；中文文献用 **GB/T 7714—2015**。两类可在同一参考文献列表中混排（中文在前，西文在后，各自按作者排序）。

## 二、格式示例

### 西文（Chicago 书目格式）

```
专著：
Rosen, Charles. The Classical Style: Haydn, Mozart, Beethoven. Expanded ed. New York: W. W. Norton, 1997.

期刊论文：
Huron, David. "Tone and Voice: A Derivation of the Rules of Voice-Leading from Perceptual Principles." Music Perception 19, no. 1 (2001): 1–64.

工具书条目：
Powers, Harold S., et al. "Mode." In Grove Music Online. Oxford University Press, 2001. https://doi.org/10.1093/gmo/9781561592630.article.43718.
```

### 中文（GB/T 7714—2015）

```
专著：
杨荫浏. 中国古代音乐史稿[M]. 北京: 人民音乐出版社, 1981.

期刊论文：
黄翔鹏. 中国传统音调的数理逻辑关系问题[J]. 中国音乐学, 1986(3): 4-21.

学位论文：
（作者. 题名[D]. 城市: 学校, 年份.）
```

### 音像与网络资源

```
录音：
Gould, Glenn. Bach: The Goldberg Variations. Recorded 1981. Sony Classical SMK 52619, 1992, CD.

网络资源（须注明访问日期）：
"Berklee College of Music Course Catalog." Berklee College of Music. Accessed July 29, 2026. https://www.berklee.edu/courses.
```

## 三、文档内标注方式

- 正文中一般性知识**不加脚注**（本库定位为教学资源而非学术论文）。
- 直接引语、有争议的观点、具体数据（年份/统计）应在句末以 `（来源：作者，年份）` 简注，并在参考文献列表给出完整条目。
- 参考文献章节置于文档**末尾、交叉引用之前**：

```markdown
## 参考文献

1. 杨荫浏. 中国古代音乐史稿[M]. 北京: 人民音乐出版社, 1981.
2. Rosen, Charles. The Classical Style. New York: W. W. Norton, 1997.

## 交叉引用

→ [相关文档](./related-doc.md)
```

## 四、来源质量要求

| 优先级 | 来源类型 | 示例 |
|:---:|:---|:---|
| 首选 | 学术专著、同行评审期刊、权威工具书 | Grove Music Online、《中国音乐词典》 |
| 可用 | 院校教材、官方机构出版物、权威乐谱版本 | Berklee 教材、Henle 净版 |
| 谨慎 | 高质量媒体、艺术家官方资料 | 需交叉验证 |
| 禁用 | 匿名网帖、内容农场、无法溯源的转载 | — |

## 五、与校验工具的衔接

- `scripts/validate.py` 对第一条中列出的 category 检查"## 参考文献"章节存在性：**过渡期（至 2026-10）为 WARNING，之后升级为 ERROR**。
- 存量回补优先级：00 → 03 → 01 → 04 学科理论类 → 其余模块。
