# AGENTS.md — Fat Looser Database

## What This Repository Is

A **pure Markdown knowledge base** for a weight-loss app called "Fat Looser." No source code, no build system, no tests — only structured content files. The repository is the content backend that an app or AI agent consumes at runtime.

All content is written in **Chinese (Simplified)**. Technical terms are annotated with English originals in parentheses on first occurrence (e.g., 基础代谢率（Basal Metabolic Rate, BMR）).

## Repository Layout

```
01-生理/       # Module 1: Human physiology & metabolism
02-心理/       # Module 2: Weight-loss psychology & behavior change
03-医学/          # Module 3: Medical interventions & assessment
04-运动/          # Module 4: Exercise & fitness methods
05-药物/       # Module 5: Pharmacological treatments & supplements
06-营养/        # Module 6: Dietary nutrition & meal planning
附录/            # Glossary + references
.gitignore           # Ignores .DS_Store, editor temp files
```

### Directory Conventions

- **Top-level modules** are prefixed with a two-digit number (`01-` through `06-`) followed by a short Chinese name (e.g., `01-生理/`).
- Each module contains a `README.md` index plus numbered content files with Chinese names: `01-主题.md`, `02-主题.md`, etc.
- **Sub-modules** live as named subdirectories inside their parent module (e.g., `04-运动/呼吸减肥/`, `02-心理/正念冥想/`). Sub-modules have their own `README.md` and numbered file series.

## Content File Structure

Every content file follows this skeleton:

```markdown
# Title in Chinese

> One-line blockquote summary of the document.

---

## 一、Section Title    # Chinese numbering for top-level sections: 一、二、三...
### 1.1 Subsection      # Arabic numbering for sub-sections

[Content with tables, code blocks for formulas, blockquotes for key insights]

---

> **导航**
> - [{相关文档名}](./{NN}-{slug}.md) | [{相关文档名}](./{NN}-{slug}.md)
> - [返回模块首页](README.md)
```

Key structural patterns:
- **First line**: H1 title in Chinese
- **Second line**: Blockquote (`>`) serving as a one-paragraph abstract
- **`---`** separator after the abstract, before main content
- **Section numbering**: Top-level sections use Chinese ordinals (一、二、三…); sub-sections use `1.1`, `1.2`, etc.
- **Tables**: Heavy use of pipe-style Markdown tables for structured data (nutritional info, comparisons, exercise parameters, etc.)
- **Code blocks**: Used for chemical formulas, metabolic pathways, and calculation examples — not for code
- **Blockquotes**: Used for key takeaways, warnings, and clinical caveats
- **Cross-references**: Relative-path Markdown links between modules and to the glossary
- **Navigation footer (内容文件)**: Multi-line `> **导航**` format (see 模板.md §1.1). The single-line `> **相关链接**：...` format is reserved for **module/sub-module README files** only.

## README.md Conventions

Module READMEs serve as navigational indexes. They contain:
1. `# XX - 模块中文名` (H1 title with module number prefix)
2. `>` blockquote one-line description
3. `---` separator
4. 模块概述 (module overview paragraph)
5. 文档目录 (table of contents with 3-column table: 序号 | 文档 | 核心内容)
6. 学习建议 (study suggestions, numbered list)
7. `---` separator
8. Navigation footer: `> **相关链接**：[返回首页] | [上一模块] | [下一模块]`

Sub-module READMEs follow a similar pattern but add:
- 学习路径 section with role-based tables (减脂实践者 vs 减肥教练)
- Key data summary table and FAQ section (where applicable)

The root `README.md` is the master index with a full table of every file across all modules.

## Content Quality Standards

- **Evidence-based**: All claims cite research (author, year) inline. Full references live in `附录/参考文献.md`.
- **Medical disclaimer**: Present in the root README; content is educational, not clinical advice.
- **Practical orientation**: Each file includes actionable recommendations, not just theory.
- **Consistent structure per file**: Overview → Core content → Practical advice → Precautions/notes → References.

## Templates

All document type templates (content files, module README, sub-module README, root README, glossary entries, reference entries) are documented with fill-in-the-blank examples in **`模板.md`**. Always consult that file before creating new content.

## Working With This Repository

### Adding a New Content File

1. Determine the target module directory (`01-` through `06-`).
2. Use the next available number in the sequence (e.g., `07-新主题.md`).
3. Follow the content file structure above (H1, blockquote abstract, `---`, numbered sections).
4. Update the module's `README.md` table to include the new file.
5. Update the root `README.md` master table.
6. Add relevant terms to `附录/术语表.md` if new technical vocabulary is introduced.
7. Add sources to `附录/参考文献.md` if new citations are introduced.

### Adding a New Sub-module

1. Create a Chinese-named directory inside the parent module.
2. Add a `README.md` with module overview, document index table, and learning paths.
3. Add numbered content files inside.
4. Add a subsection in the parent module's `README.md` linking to the new sub-module.
5. Update the root `README.md` if appropriate.

### Editing Existing Content

- Preserve the numbering scheme and section structure.
- Keep Chinese ordinal numbering (一、二、三…) for top-level sections.
- Maintain English annotations for technical terms on first use in each file.
- When adding data, prefer Markdown tables over prose.
- Verify cross-references still resolve after any file rename or move.

## Git Commit Convention

Commits follow this pattern:

```
Fat Looser - DB ： [Chinese description of changes]
```

Note the full-width colon `：` (Chinese punctuation) and space before the description.

## Things to Watch Out For

- **No code exists here.** Do not look for `package.json`, Makefiles, CI configs, or test suites — there are none.
- **Language**: All content is in Simplified Chinese. When adding content, match the existing Chinese tone and style. Keep English annotations for technical terms.
- **Full-width vs half-width punctuation**: Chinese text uses full-width punctuation (`，` `。` `：` `；`). Tables and code blocks use half-width. Mixing these up is a common error.
- **File naming**: Always prefixed with a two-digit number, followed by a concise Chinese name (e.g., `03-减重手术.md`). Never use spaces in filenames. Only the root `README.md`, `AGENTS.md` and each module's `README.md` keep English names.
- **Cross-module links**: When linking between modules, count the `../` levels carefully. Sub-modules are two levels deep from root (e.g., `04-运动/呼吸减肥/` links to `../../01-生理/01-人体代谢.md`).
