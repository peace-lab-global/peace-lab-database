.PHONY: help lint check-links site-index site-check export validate stats monitor clean

help: ## 显示帮助
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

lint: ## 运行 markdown lint
	markdownlint '**/*.md' --ignore node_modules --ignore .git --ignore .claude --ignore .cleanup-backup --ignore reports

check-links: ## 检查死链
	python3 scripts/check-links.py

site-index: ## 生成侧边栏树与搜索索引清单
	python3 scripts/build-site-index.py

site-check: ## 校验站点索引与插件脚本（CI 用，不自动重写）
	python3 scripts/build-site-index.py --check
	@for f in docs/_media/*.js; do node --check $$f; done

monitor: ## 法律版本监控（生效日/待核验/观察清单）
	python3 scripts/monitor-law-updates.py

export: ## 导出 JSON Schema
	python3 scripts/export-schema.py

validate: ## 校验 frontmatter
	python3 scripts/export-schema.py --validate-only

stats: ## 生成统计信息
	@echo "| 模块 | 文件数 | 容量 |"
	@echo "|------|------:|-----:|"
	@for d in cemeteries corporate-law criminal-investigation cross-border-compliance divorce-affairs drugs elder-law finance-regulation financial-law forensic-medicine gambling information-security labor-law law-cases laws legal-media prostitution sex-crimes telecom-fraud; do \
		count=$$(find "$$d" -type f -name "*.md" 2>/dev/null | wc -l | tr -d ' '); \
		size=$$(du -sh "$$d" 2>/dev/null | cut -f1); \
		echo "| $$d | $$count | $$size |"; \
	done
	@total=$$(find . -type f -name "*.md" -not -path "./.git/*" -not -path "./.claude/*" -not -path "./reports/*" | wc -l | tr -d ' '); \
	totalsize=$$(du -sh . --exclude=.git --exclude=.claude 2>/dev/null | cut -f1); \
	echo "| **总计** | **$$total** | **$$totalsize** |"

clean: ## 清理临时文件
	find . -name ".DS_Store" -delete
	find . -name "*.pyc" -delete
	find . -name "__pycache__" -type d -exec rm -rf {} + 2>/dev/null || true
