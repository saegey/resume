.PHONY: all clean install

# XeLaTeX path
XELATEX := $(shell which xelatex 2>/dev/null || echo /Library/TeX/texbin/xelatex)

all: resume.pdf

resume.pdf: resume.json parser.py resume.cls
	@echo "Building resume..."
	@python3 parser.py
	@$(XELATEX) -interaction=nonstopmode resume.tex > /dev/null 2>&1
	@rm -f resume.aux resume.log resume.out
	@echo "✓ Generated resume.pdf"

clean:
	@rm -f resume.tex resume.pdf *.aux *.log *.out
	@echo "✓ Cleaned generated files"

install:
	@echo "Checking LaTeX installation..."
	@command -v xelatex >/dev/null 2>&1 || (echo "Installing BasicTeX..." && brew install basictex)
	@echo "Installing LaTeX packages..."
	@sudo tlmgr update --self
	@sudo tlmgr install fontspec geometry paracol enumitem titlesec
	@echo "✓ Installation complete"
