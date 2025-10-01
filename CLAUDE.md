# CLAUDE.md

## Goal
Transform `resume.json` into a beautiful, one-page PDF resume using LaTeX.

## Requirements
- Source: `resume.json` (structured data)
- Font: SF Pro Display for headings, SF Pro Text for body
- Layout: Single-column, clean and professional
- Output: `resume.pdf`

## Deliverables
1. `resume.json` — Source content (edit this)
2. `resume.cls` — LaTeX document class (styling)
3. `parser.py` — Generic JSON → LaTeX converter
4. `resume.tex` — Auto-generated (don't edit)
5. `Makefile` — Single command build
6. `resume.pdf` — Final output

## Style Guide
- **Font:** SF Pro Display (headings), SF Pro Text (body, 11pt)
- **Layout:** Single-column, full-width
- **Order:** Name → Contact → Summary → Skills → Experience → Education
- **Spacing:** Tight, professional
- **Colors:** Black text on white (ATS-safe)
- **Margins:** 0.75in all around

## JSON Structure
```json
{
  "name": "Your Name",
  "contact": {
    "email": "email@example.com",
    "phone": "555-1234",
    "location": "City, State",
    "role": "Job Title"
  },
  "summary": "Brief professional summary...",
  "skills": [
    "Skill 1",
    "Skill 2"
  ],
  "experience": [
    {
      "company": "Company Name",
      "role": "Job Title",
      "dates": "Jan 2020 – Present",
      "location": "City, State",
      "bullets": [
        "Achievement or responsibility 1",
        "Achievement or responsibility 2"
      ]
    }
  ],
  "education": [
    {
      "institution": "University Name",
      "degree": "Degree Name",
      "dates": "2015 – 2019"
    }
  ]
}
```

## Build Workflow
```bash
make          # Parse resume.json → generate resume.tex → compile to PDF
make clean    # Remove generated files
```

## Implementation Notes

### resume.cls
- SF Pro Display for headings via `\headingfont`
- SF Pro Text for body text
- Single-column layout (no paracol)
- Custom `\job{}` command for experience entries
- Tight spacing with enumitem
- Section rules with titlesec

### parser.py
- **Generic**: Works with any resume.json following the structure
- Loads JSON, escapes LaTeX special characters
- Generates sections dynamically based on JSON keys
- Handles missing fields gracefully
- No hardcoded resume content

### Key Improvements
- ✅ Generic parser (works for any resume)
- ✅ JSON structure (easy to edit, validate)
- ✅ Single-column layout
- ✅ SF Pro Display for headings
- ✅ Skills below Summary
- ✅ Clean, maintainable code

## Requirements
- XeLaTeX (for system fonts)
- Python 3
- SF Pro fonts (included with macOS)

Install: `brew install basictex` then `sudo /Library/TeX/texbin/tlmgr install fontspec geometry enumitem titlesec`

## Validation
- [ ] One page at 11pt
- [ ] SF Pro Display for all headings
- [ ] SF Pro Text for body
- [ ] Single-column layout
- [ ] Skills section below Summary
- [ ] No hardcoded content in parser
