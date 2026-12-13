# TODO

> 跨会话待办清单 · 更新于 2026-12-13。完成一项勾掉一项；含命令的条目可直接复制执行。

## P0 · 推送与在途导入收尾

- [x] **推送尚未上行的本地提交**（2026-12-13 已推送 4 个：`e93b340f` README 统计重建、`7469dc4c` 侧边栏重建、`303fe19c` 减脂 06 索引补全、`1b075ba3` fat-looser-database 并入；`7a9d4898..e93b340f main -> main`）
- [ ] **thanatopedia-database / dude-database 并入收尾**（并行会话进行中，工作区已有 `wiki/03-生命科学/死亡/thanatopedia-database/`、`wiki/04-人文艺术/dude-database/` 等未提交内容）；收尾后若产生新提交需要再次推送
- [ ] **thanatopedia-database / dude-database 并入收尾**（并行会话进行中，工作区已有 `wiki/03-生命科学/死亡/thanatopedia-database/`、`wiki/04-人文艺术/dude-database/` 等未提交内容）

## P1 · 全局生成物统一重建

- [ ] 所有并入落定后，统一重建并提交全局生成物（勿手改）：
  ```bash
  python3 maintaining/Tools/tools/content_index_builder.py
  python3 maintaining/Tools/scripts/generate_sidebar_flat.py
  python3 maintaining/Tools/scripts/readme-stats.py --write
  ```
  > 当前 `reference/data/content_index.json` 有一版未提交的重建（生成于 brain 并入后、其余导入尚在途时），最终需在全部导入完成后重新生成再提交。

## P2 · 复核

- [ ] 确认 `skills/INDEX.md` 同时包含「脑科学模块（brain-database）」与「健康管理模块（fat-looser-database）」两段（HEAD 已含，抽查即可）
- [ ] 确认 CI 豁免清单（`ci_check_links.py` / `ci_lint_metadata.py`）只覆盖原样导入的独立库；**brain-database 内容已按 wiki schema 转换，不应加入豁免**
- [ ] 抽查 brain 导入卡片：临床三卡（ADHD / 阿尔茨海默 / PTSD）免责声明与危机资源链接、学习路径卡片链接可用
- [ ] 合并后运行定义完成（DoD）校验：
  ```bash
  git -c core.quotepath=false diff --name-only --diff-filter=ACM HEAD -- '*.md' > changed_files.txt
  python3 maintaining/Tools/scripts/ci_lint_metadata.py
  python3 maintaining/Tools/scripts/ci_check_links.py
  rm changed_files.txt
  ```

## 环境

- [ ] macOS 曾对 `~/Documents` 返回 EPERM（本会话中断过一次）：如再出现，到「系统设置 → 隐私与安全性 → 完全磁盘访问」重新授权终端 / Qoder。
- [x] GitHub 直连被单点阻断（DNS 解析的 `20.205.243.166:443` 超时，`api.github.com` 正常）：已用 `git -c http.curloptResolve=github.com:443:140.82.112.3 push origin main` 绕行成功（限速约 5KB/s）。后续推送若再超时，可复用该命令或开 VPN。

## 已完成（存档）

- [x] brain-database 全量并入（提交 `7a9d4898`，154 个文件）并已推送
- [x] brain-database 源仓库加迁移说明、远端归档、本地改名 `closed-brain-database`
- [x] 推送 4 个在途提交至远端（`7a9d4898..e93b340f`）
