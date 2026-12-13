.PHONY: dev build preview check validate install clean

install:
	npm install

dev:
	npm run dev

build:
	npm run build

preview:
	npm run preview

check:
	python3 scripts/quality_check.py

validate:
	node scripts/validate-frontmatter.mjs

lint: check validate

clean:
	rm -rf dist .astro src/content/0* src/content/1*
