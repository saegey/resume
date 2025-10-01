#!/usr/bin/env python3
"""
Generic parser: resume.json → resume.tex
"""

import json
from pathlib import Path


def escape_latex(text):
    """Escape special characters for LaTeX"""
    if not text:
        return ""
    text = str(text)
    text = text.replace('\\', '\\textbackslash{}')
    text = text.replace('&', '\\&')
    text = text.replace('%', '\\%')
    text = text.replace('$', '\\$')
    text = text.replace('#', '\\#')
    text = text.replace('_', '\\_')
    text = text.replace('{', '\\{')
    text = text.replace('}', '\\}')
    text = text.replace('~', '\\textasciitilde{}')
    text = text.replace('^', '\\textasciicircum{}')
    text = text.replace('`', "'")
    return text


def generate_latex(data):
    """Generate resume.tex from JSON data"""

    output = '''\\documentclass{resume}

% Auto-generated from resume.json by parser.py
% Edit resume.json, then run: make

\\begin{document}

'''

    # Header
    name = escape_latex(data['name'])
    contact = data['contact']
    email = escape_latex(contact['email'])
    phone = escape_latex(contact.get('phone', ''))
    location = escape_latex(contact['location'])
    website = escape_latex(contact.get('website', ''))
    github = escape_latex(contact.get('github', ''))

    # Build contact line
    contact_parts = [email]
    if phone:
        contact_parts.append(phone)
    if website:
        contact_parts.append(website)
    if github:
        contact_parts.append(github)
    contact_line = ' | '.join(contact_parts)

    output += f'\\name{{{name}}}\n\n'
    output += f'\\contact{{{contact_line}}}\n\n'

    # Summary
    if 'summary' in data and data['summary']:
        summary = escape_latex(data['summary'])
        output += '\\section*{Summary}\n'
        output += f'{summary}\n\n'

    # Skills
    if 'skills' in data and data['skills']:
        output += '\\section*{Skills}\n'
        output += '\\begin{itemize}\n'
        for skill in data['skills']:
            skill_escaped = escape_latex(skill)
            output += f'  \\item {skill_escaped}\n'
        output += '\\end{itemize}\n\n'

    # Experience
    if 'experience' in data and data['experience']:
        output += '\\section*{Experience}\n\n'

        for job in data['experience']:
            company = escape_latex(job.get('company', ''))
            role = escape_latex(job.get('role', ''))
            dates = escape_latex(job.get('dates', ''))
            location = escape_latex(job.get('location', ''))

            output += f'\\job{{{company}}}{{{role}}}{{{dates}}}{{{location}}}\n'

            if 'bullets' in job and job['bullets']:
                output += '\\begin{itemize}\n'
                for bullet in job['bullets']:
                    bullet_escaped = escape_latex(bullet)
                    output += f'  \\item {bullet_escaped}\n'
                output += '\\end{itemize}\n'

            output += '\\vspace{6pt}\n\n'

    # Education
    if 'education' in data and data['education']:
        output += '\\section*{Education}\n'
        for edu in data['education']:
            institution = escape_latex(edu.get('institution', ''))
            degree = escape_latex(edu.get('degree', ''))
            dates = escape_latex(edu.get('dates', ''))

            output += f'\\subsection*{{{institution} — {degree}}}\n'
            output += f'\\textit{{{dates}}}\n\n'

    output += '\\end{document}\n'

    return output


def main():
    # Load JSON
    data = json.loads(Path('resume.json').read_text())

    # Generate LaTeX
    latex_content = generate_latex(data)
    Path('resume.tex').write_text(latex_content)

    print("✓ Generated resume.tex from resume.json")


if __name__ == '__main__':
    main()
