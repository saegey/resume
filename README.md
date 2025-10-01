# Resume

Beautiful one-page PDF resume built with LaTeX and SF Pro fonts.

## Quick Start

```bash
# Install LaTeX (first time only)
make install

# Edit your resume
vim resume.md

# Build PDF
make

# View
open resume.pdf
```

## Files

- `resume.md` — Source content (edit this!)
- `parser.py` — Markdown → LaTeX parser
- `resume.cls` — LaTeX document class (styling and layout)
- `resume.tex` — Auto-generated (don't edit)
- `Makefile` — Build automation

## Output

- `resume.pdf` — Two-column professional layout

## Customization

### Content
Edit `resume.md` and run `make`

### Styling
Edit `resume.cls` to adjust:
- Fonts, sizes, spacing
- Column widths (currently 30/70 split)
- Colors and formatting
- Section styles

### Skills
Edit the Skills section in `parser.py` (line ~150)

## Requirements

- Python 3
- XeLaTeX: `brew install basictex`
- LaTeX packages: `make install`
- SF Pro fonts (included with macOS)

## Clean

```bash
make clean
```

## Troubleshooting

**LaTeX not found:**
```bash
make install
# Then add to PATH: export PATH="/Library/TeX/texbin:$PATH"
```

**Missing packages:**
```bash
sudo tlmgr install <package-name>
```

**Font not working:**
- Verify SF Pro installed: `fc-list | grep "SF Pro"`
- macOS includes SF Pro by default
