# panna-arts-database 视觉资产核验报告（2026-12-13）

> 背景：本树随提交 `927f2296` 全量并入 `wiki/04-人文艺术/panna-arts-database/`（源库 `panna-arts/panna-arts-database`，源提交 `ca257c6`，GitHub 库已归档为只读）。
> 起因是复核 [并入说明.md](../../wiki/04-人文艺术/panna-arts-database/并入说明.md) 记下的「153 张图仅 12 张附授权侧车」缺口，逐件核验后发现真实问题不是授权留证，而是**素材名实不符**。

## 一、结论摘要

| 指标 | 实测值 | 依据 |
|---|---:|---|
| 资产文件 | 155 | `assets/images/` 下 153 jpg + 2 svg |
| 唯一图像内容 | 94 | MD5 按字节去重（153 jpg） |
| 冗余副本 | 59 | 与同目录另一文件字节完全相同 |
| 重复内容组 | 32 | 见第三节 |
| 名实不符的文件 | 84 | 每组至多 1 个文件名对得上真实藏品；26 组一个都对不上 |
| **其中被正文引用的** | **0** | 84 个错名文件全部是未被引用的孤立资产 |
| 被正文使用的图像 | 19 | `![...]()` 嵌入或文件名被提及 |
| 未被任何文档引用 | 136 | 占资产的 87.7% |
| 来源可核验 | 142 | 139 个由 `scripts/download_*.py` 解析出 Met 对象号 / Wikimedia `File:` 名，另 3 个文件名内嵌对象号 |
| 无来源记录 | 3 | 见 4.2 |
| 授权侧车 | 12 | 10 个对应现存文件，2 个孤立 |

整体判断：**已渲染页面基本可信**——19 个被使用文件中没有一个是重复组产物，10 个 `11-Thematic-*` 有逐件 Commons 侧车。真正的缺陷集中在两处：4 张被嵌入图的图注与藏品记录不符（4.1 三张 + 4.2 一张），以及 84 个错名 + 59 个冗余的未使用素材池（第三节）——后者不影响现有正文，但只要有人按文件名取图就会拿到错画。前一处已于同日按修复选项 C 全部改注，见第七节。

## 二、核验方法

1. 内容指纹：`hashlib.md5` 对 `assets/images/*.jpg` 取字节摘要分组，不依赖文件名。
2. 来源解析：提取 `scripts/download_artworks.py`、`_p2.py`、`_p3.py` 中的 `(object_id, filename, artist, title)` 元组，以及 `scripts/download_images.py`、`scripts/download_thematic.py` 中的 Wikimedia `File:` 名 → 本地名映射。160 条脚本映射只落在 89 个唯一 Met 对象号上，其中 43 个对象号被复用给多个文件名、31 个跨艺术家。
3. 逐件比对：对 32 个重复组的对象号调用 Met 公共藏品 API `collectionapi.metmuseum.org/public/collection/v1/objects/{id}` 取 `artistDisplayName` / `title` / `isPublicDomain`，与文件名及正文图注比对（调用时间 2026-12-13）。

## 三、重复内容组与真实藏品对照

每组内所有文件是同一张缩略图的字节副本；「真实藏品」为 Met API 返回记录。「名实相符」按艺术家姓氏是否出现在文件名判定——**艺术家对得上也不代表作品对得上**（例：`VanGogh-Almond.jpg` 属梵高，实际作品是《阿尔勒女人》而非《杏仁》）。

| # | Met 对象号 | 真实艺术家 | 真实作品 | 文件数 | 本地文件名 | 名实相符 |
|---:|---|---|---|---:|---|---|
| 1 | [438816](https://www.metmuseum.org/art/collection/search/438816) | Théodore Rousseau | The Forest in Winter at Sunset | 7 | Degas-Waiting.jpg、Kandinsky-Circle.jpg、Kandinsky-Study.jpg、Klimt-Portrait.jpg、Morisot-Mother.jpg、Rousseau-Forest-in-Winter.jpg、Signac-Nantes.jpg | Rousseau-Forest-in-Winter.jpg |
| 2 | [437261](https://www.metmuseum.org/art/collection/search/437261) | Joachim Patinir | The Penitence of Saint Jerome | 6 | Degas-Place-de-la-Concorde.jpg、Gauguin-Tahiti.jpg、Kandinsky-Composition-VII.jpg、Klee-Garden.jpg、Redon-Flower.jpg、Sisley-Flood.jpg | **无** |
| 3 | [437422](https://www.metmuseum.org/art/collection/search/437422) | Guido Reni | Charity | 5 | Caravaggio-Boy-Peeling.jpg、Caravaggio-Judith.jpg、Cassatt-Child.jpg、Kokoschka-Portrait.jpg、Michelangelo-Crucifix.jpg | **无** |
| 4 | [436176](https://www.metmuseum.org/art/collection/search/436176) | Eugène Delacroix | Christ Asleep during the Tempest | 4 | Eakins-Symphony.jpg、Rembrandt-Ancient.jpg、Rembrandt-Man-in-Oriental.jpg、Rembrandt-Self-Portrait.jpg | **无** |
| 5 | [438821](https://www.metmuseum.org/art/collection/search/438821) | Paul Gauguin | Ia Orana Maria (Hail Mary) | 4 | Gauguin-Yellow-Christ.jpg、Malevich-Suprematist.jpg、Pissarro-Beach.jpg、Pissarro-London.jpg | Gauguin-Yellow-Christ.jpg |
| 6 | [437508](https://www.metmuseum.org/art/collection/search/437508) | Salvator Rosa | Self-Portrait | 4 | Klee-Son.jpg、Morisot-Garden.jpg、Redon-Eyes.jpg、Rosa-Self-Portrait.jpg | Rosa-Self-Portrait.jpg |
| 7 | [435621](https://www.metmuseum.org/art/collection/search/435621) | Jules Bastien-Lepage | Joan of Arc | 3 | Corot-Landscape.jpg、Manet-Balcony.jpg、Manet-Railway.jpg | **无** |
| 8 | [435711](https://www.metmuseum.org/art/collection/search/435711) | Léon Bonnat | An Egyptian Peasant Woman and Her Child | 3 | Degas-Ballet-Dancers.jpg、Manet-Dejeune-sur-l-Herbe.jpg、Schiele-Self.jpg | **无** |
| 9 | [435997](https://www.metmuseum.org/art/collection/search/435997) | Pierre-Auguste Cot | The Storm | 3 | Degas-The-Train.jpg、Fragonard-The-Swing.jpg、Schiele-Nude.jpg | **无** |
| 10 | [436658](https://www.metmuseum.org/art/collection/search/436658) | Hans Holbein the Younger | Hermann von Wedigh III (died 1560) | 3 | Durer-Engraving.jpg、Dürer-Portrait.jpg、Holbein-Hermann-von-Wedigh.jpg | **无** |
| 11 | [237451](https://www.metmuseum.org/art/collection/search/237451) | Villeroy | Dwarf (one of a pair) | 3 | Gainsborough-Duchess.jpg、Renoir-Bathers.jpg、Renoir-Dance.jpg | **无** |
| 12 | [437173](https://www.metmuseum.org/art/collection/search/437173) | Bartolomé Estebán Murillo | Don Andrés de Andrade y la Cal | 3 | Klimt-Gold.jpg、Murillo-Andres-de-Andrade.jpg、Weyden-Mary.jpg | Murillo-Andres-de-Andrade.jpg |
| 13 | [626692](https://www.metmuseum.org/art/collection/search/626692) | Charles Le Brun | The Jabach Family | 3 | Monet-Haystacks.jpg、Monet-Series.jpg、Monet-Water-Lilies-1906.jpg | **无** |
| 14 | [200668](https://www.metmuseum.org/art/collection/search/200668) | Jean Antoine Houdon | Sabine Houdon (1787–1836) | 3 | Monet-Japanese-Bridge.jpg、Monet-The-Storm.jpg、Pissarro-Canal.jpg | **无** |
| 15 | [451725](https://www.metmuseum.org/art/collection/search/451725) | Habiballah of Sava | "The Concourse of the Birds", Folio 11r from a | 3 | Renoir-Ball-at-Moulin-Galette.jpg、Renoir-Bathers-1887.jpg、Signac-Collioure.jpg | **无** |
| 16 | [435848](https://www.metmuseum.org/art/collection/search/435848) | Fra Carnevale (Bartolomeo di Giovanni Corradini) | The Birth of the Virgin | 2 | Angelico-Annunciation.jpg、Raphael-Study.jpg | **无** |
| 17 | [436099](https://www.metmuseum.org/art/collection/search/436099) | Gerard David | The Nativity with Donors and Saints Jerome and | 2 | Botticelli-History.jpg、Botticelli-Teaching.jpg | **无** |
| 18 | [435882](https://www.metmuseum.org/art/collection/search/435882) | Paul Cézanne | Still Life with Apples and a Pot of Primroses | 2 | Cezanne-Still-Life-Apples.jpg、Daumier-Don Quixote.jpg | **无** |
| 19 | [317877](https://www.metmuseum.org/art/collection/search/317877) | Northern Highlands artist | Processional Cross | 2 | Egyptian-King.jpg、Egyptian-Sculpture.jpg | **无** |
| 20 | [436102](https://www.metmuseum.org/art/collection/search/436102) | Gerard David | Virgin and Child with Four Angels | 2 | Goya-Dog.jpg、Goya-Family-of-Charles-IV.jpg | **无** |
| 21 | [544864](https://www.metmuseum.org/art/collection/search/544864) | — | Statuette of a hippo goddess, probably Taweret | 2 | Greek-Sculpture-Fighter.jpg、Rembrandt-Portrait.jpg | **无** |
| 22 | [590874](https://www.metmuseum.org/art/collection/search/590874) | — | Tomb Chapel of Raemkai | 2 | Greek-Venus.jpg、Roman-Sculpture-Bust.jpg | **无** |
| 23 | [206965](https://www.metmuseum.org/art/collection/search/206965) | Ferdinand Berthoud | Longcase astronomical regulator | 2 | Homer-Gulf-Stream.jpg、Homer-Whisper-of-Winds.jpg | **无** |
| 24 | [448280](https://www.metmuseum.org/art/collection/search/448280) | Abu'l Qasim Firdausi | "Bizhan Slaughters the Wild Boars of Irman", F | 2 | Matisse-Odalisque.jpg、Mondrian-Tableau.jpg | **无** |
| 25 | [39901](https://www.metmuseum.org/art/collection/search/39901) | Han Gan | Night-Shining White | 2 | Renoir-Dancing-at-Le-Moulin.jpg、Seurat-Study.jpg | **无** |
| 26 | [437202](https://www.metmuseum.org/art/collection/search/437202) | North Netherlandish (Bruges) Painter | Christ Bearing the Cross | 2 | Renoir-Umbrella-1872.jpg、Renoir-Umbrella.jpg | **无** |
| 27 | [205107](https://www.metmuseum.org/art/collection/search/205107) | Jean-Baptiste Stouf | The Composer André-Ernest-Modeste Grétry (1741 | 2 | Sargent-Carnation.jpg、Sargent-Madame-X.jpg | **无** |
| 28 | [824771](https://www.metmuseum.org/art/collection/search/824771) | Elisabeth Louise Vigée Le Brun | Marie Antoinette in a Park | 2 | Seurat-A-Sunday-on-La-Grande-Jatte.jpg、Sisley-Morning.jpg | **无** |
| 29 | [192770](https://www.metmuseum.org/art/collection/search/192770) | Agostino d'Antonio di Duccio | Saint Bridget of Sweden Receiving the Rule of  | 2 | Turner-Dido.jpg、Turner-Shipwreck.jpg | **无** |
| 30 | [436529](https://www.metmuseum.org/art/collection/search/436529) | Vincent van Gogh | L'Arlésienne: Madame Joseph-Michel Ginoux (Mar | 2 | VanGogh-Almond.jpg、VanGogh-Arlesienne.jpg | VanGogh-Almond.jpg、VanGogh-Arlesienne.jpg |
| 31 | [437980](https://www.metmuseum.org/art/collection/search/437980) | Vincent van Gogh | Cypresses | 2 | VanGogh-Cypresses.jpg、Velazquez-Portrait.jpg | VanGogh-Cypresses.jpg |
| 32 | [437880](https://www.metmuseum.org/art/collection/search/437880) | Johannes Vermeer | Young Woman with a Lute | 2 | VanGogh-Self-Portrait-1889.jpg、Young-Woman-with-a-Lute.jpg | **无** |

合计 32 组、91 个文件，其中 **84 个** 文件名标注的艺术家/作品与图像内容不符，全部未被正文引用。

## 四、影响正文的两类问题

### 4.1 图注与藏品记录不符（3 张被嵌入的 Met 图）

| 本地文件 | 所在正文 | 正文图注 | Met 实际记录 |
|---|---|---|---|
| `00-Foundation-met-anatomy-339130.jpg` | `01-FineArts/02-Sculpture/核心技法.md:102` | 人体骨骼与肌肉结构参考 | 339130 = Leonardo da Vinci，*Allegory on the Fidelity of the Lizard*（纸本寓意图，非解剖研究） |
| `02-Design-met-color-544864.jpg` | `02-Design/01-VisualCommunication/设计基础理论.md:171` | 色彩与光线研究 | 544864 = *Statuette of a hippo goddess, probably Taweret*（埃及河马神小雕像） |
| `04-Theatre-met-stage-205155.jpg` | `04-TheatreFilmTV/01-Drama/核心技法与创作训练.md:100` | 舞台设计与形体空间 | 205155 = Niccolò Michetti，*Bookcase (one of a pair)*（书柜） |

三者的 `isPublicDomain` 均为 `True`，**授权无风险**，风险在正文论断与配图不对应——按图讲「色彩与光线」「舞台空间」会误导读者。修法是把图注改成实际藏品说明，或替换为真正对应主题的公共领域素材。

### 4.2 无来源记录且疑为示意图（3 张被嵌入）

- `01-Painting-abstract-starry-landscape.jpg` —— 用于 `01-FineArts/01-Painting/核心技法.md` 讲梵高《星夜》的旋转笔触与厚涂肌理。库内无脚本映射、无侧车，文件名含 `abstract`，无法确认是梵高原作还是后制/生成的同类风格图。**若为后者，正文把它当《星夜》技法范例引用属误导**，应人工确认后改图注或换图。
- `00-Foundation-leonardo-anatomy.jpg` —— 图注称达·芬奇人体肩部解剖研究，公共领域。达·芬奇解剖稿本身确为公有领域，但库内无 URL 留证，未逐件核实。
- `01-FineArts-sculpture-muscles.jpg` —— 图注称古典解剖学肌肉示意图，公共领域，无 URL 留证。

其余被嵌入的 `03-Music-dance-notation.jpg`、`02-Design-color-wheel-rgb.svg`、`02-Design-gamut-comparison.svg` 可由 `scripts/download_images.py` 反查 Wikimedia `File:` 名，来源可复现，仅缺侧车文件。

## 五、授权侧车状态

- 现存 12 个 `*.license.md` 全部属 `11-Thematic-*`，逐件记录 Commons File URL、CC 版本、收录时间与「若受限不得在正文引用」约束，格式可直接作为补写模板。
- 2 个孤立侧车：`11-Thematic-malevich-suprematism.jpg.license.md`、`11-Thematic-nagarjuna-with-mahasiddhas.jpg.license.md`。源库 `11-ThematicCollections/01-MadhyamakaYogacaraArt/作品索引.md` 记这两张「因 429 限流失败」，图像从未入库，侧车只保留外链证据，不构成风险。
- 结论：授权层面的实质敞口只有 4.2 的 3 张（无 URL 留证），远小于并入说明原先按「141 张缺侧车」计的数字——多数缺侧车者根本没进正文。

## 六、修复选项

| 选项 | 做法 | 代价 | 影响面 |
|---|---|---|---|
| A 只标注（已做） | 本报告入库，并修正并入说明的缺口表述 | 无 | 缺陷仍在但已知、可查 |
| B 剪冗余 | 删除 59 个字节重复文件 + 未被引用的错名文件 | 需逐个确认无引用；136 个未引用者可直接处理 | 减约 8 MB 与最多 136 个文件，零正文影响 |
| C 修正文（**已落地**） | 改 4.1 三条图注为实际藏品说明；4.2 三张确认来源或换图 | 4 处正文编辑 | 见 §七 |
| D 重下素材 | 以正确作品名重建 `download_artworks*.py` 的对象号映射并重跑，补写侧车 | 100+ 次 API 调用与人工校名 | 若要当正式课程素材使用才值得 |

建议顺序：~~C（修 4 处正文）~~ → B（剪未引用素材）→ D 视需要。

## 七、C 已落地的 4 处正文修改

图注一律改为 Met API 实际记录 + 一句话说明「为何仍可作参考」+ 保留原「待补充」指引，未删任何配图（配图仍在原处，只是不再声称是别的作品）。四张均经 Met 公共藏品记录与**逐张目视核对**双重验证。

| 文件:行 | 原图注 | 现图注要点 |
|---|---|---|
| `01-FineArts/02-Sculpture/核心技法.md:102` | 人体骨骼与肌肉结构参考 | Leonardo da Vinci 纸本画稿 *Allegory on the Fidelity of the Lizard*（339130，Drawings and Prints），圆形构图配镜面手写字，非解剖图 |
| `02-Design/01-VisualCommunication/设计基础理论.md:171` | 色彩与光线研究 | *Statuette of a hippo goddess, probably Taweret*（544864，Egyptian Art），可作埃及彩釉（faience）铜绿呈色实物参考 |
| `04-TheatreFilmTV/01-Drama/核心技法与创作训练.md:100` | 舞台设计与形体空间 | Niccolò Michetti「Bookcase (one of a pair)」约 1715，胡桃木与杨木，门帘后配（205155，European Sculpture and Decorative Arts），帘幕框定内部空间可作「幕前/幕后」构图参考 |
| `01-FineArts/01-Painting/核心技法.md:79` | 星夜：后印象派旋转笔触与色彩对比范例 / 厚涂肌理技法示范 | 改为「星夜主题的平面几何示意图」，明写非梵高原作、画面无厚涂肌理，并指向 MoMA 开放图像看原作质感 |

4.2 另两张（`00-Foundation-leonardo-anatomy.jpg`、`01-FineArts-sculpture-muscles.jpg`）内容本身与图注不冲突，仅缺 URL 留证，**本轮未改**，属 D 或补侧车时一并处理。

---

*方法可复现：`assets/images` 取 MD5 + `scripts/download_artworks*.py` 元组解析 + Met 公共藏品 API 逐件核对。相关记录：[并入说明.md](../../wiki/04-人文艺术/panna-arts-database/并入说明.md)、[assets/视觉资源指南.md](../../wiki/04-人文艺术/panna-arts-database/assets/视觉资源指南.md)*
