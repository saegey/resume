\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{resume}[2025 Custom Resume Class]

\LoadClass[11pt,letterpaper]{article}

% Packages
\RequirePackage[margin=0.75in]{geometry}
\RequirePackage{fontspec}
\RequirePackage{xcolor}
\RequirePackage{enumitem}
\RequirePackage{titlesec}
\RequirePackage[hidelinks]{hyperref}

% Fonts - SF Pro
\setmainfont{SF Pro Text}
\newfontfamily\headingfont{SF Pro Display}

% Colors
\definecolor{textcolor}{HTML}{000000}
\color{textcolor}

% Remove page numbers
\pagestyle{empty}

% Spacing
\setlength{\parindent}{0pt}
\setlength{\parskip}{0pt}

% Section formatting
\titleformat{\section}
  {\Large\headingfont\fontseries{sb}\selectfont}
  {}{0em}{}[\vspace{2pt}\titlerule\vspace{6pt}]
\titlespacing*{\section}{0pt}{12pt}{0pt}

\titleformat{\subsection}
  {\large\headingfont\fontseries{sb}\selectfont}
  {}{0em}{}
\titlespacing*{\subsection}{0pt}{8pt}{2pt}

% List formatting
\setlist[itemize]{
  leftmargin=*,
  labelsep=0.5em,
  itemsep=3pt,
  parsep=0pt,
  topsep=4pt
}

% Custom commands
\newcommand{\name}[1]{%
  {\Huge\headingfont\fontseries{sb}\selectfont #1}
  \vspace{4pt}
}

\newcommand{\contact}[1]{%
  #1
  \vspace{10pt}
}

\newcommand{\job}[4]{%
  \subsection*{#1 — #2}
  \textit{#3} \hfill \textit{#4}
  \vspace{2pt}
}
