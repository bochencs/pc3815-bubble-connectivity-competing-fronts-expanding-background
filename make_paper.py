"""Create manuscript with a vector ReportLab figure and LaTeX equations."""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
import csv, statistics, re, os, sys, subprocess,math,shutil,pypandoc
from pypdf import PdfReader
here=Path(__file__).resolve().parent
os.chdir(here)
tmp=here/'tmp/pdfs'
out=here/'output/pdf'
for d in (tmp,out):d.mkdir(parents=True,exist_ok=True)
ink='#153443'
teal='#027365'
rust='#b94f23'
slate='#446386'
paper='#f0f5f6'
def figure():
    c=canvas.Canvas('wrapping.pdf',pagesize=(480,226),invariant=1)
    c.setTitle('First winding in two thermal windows')
    def label(x,y,msg,size=9,tone=ink,align='left',font='Helvetica'):
        c.setFont(font,size);c.setFillColor(HexColor(tone))
        {'left':c.drawString,'center':c.drawCentredString,'right':c.drawRightString}[align](x,y,msg)
    def line(x,y,a,b,tone,lw=.6):
        c.setLineWidth(lw);c.setStrokeColor(HexColor(tone));c.line(x,y,a,b)
    def Y(f):return 40+145*(f-.65)/.08
    def X(index):return 77+index*109
    def dot(x,y,tone):
        c.setFillColor(HexColor(tone));c.circle(x,y,3.1,stroke=0,fill=1)
    label(5,210,'False fraction at the first wrapping clock',12,ink,font='Helvetica-Bold')
    for j,(v,color) in enumerate([(0,teal),(.22,rust),(.65,slate)]):
        x=300+j*58;dot(x,213,color);label(x+7,210,f'd = {v:g}',9,color)
    for i in range(9):
        f=.65+i*.01
        if i%2==0:
            line(35,Y(f),463,Y(f),'#cdd9de')
            label(28,Y(f)-3,f'{f:.2f}',9,ink,'right')
    c.setDash([3,2]);line(35,Y(.71),463,Y(.71),'#5c7175',1);c.setDash([])
    label(459,Y(.71)+4,'0.71',8,'#5c7175','right')
    for j,L in enumerate([8,12,16,24]):
        x=X(j);label(x,23,str(L),10,ink,'center')
        rows=list(csv.DictReader(open(f'winding-{L}.csv')))
        for k,col in enumerate((teal,rust,slate)):
            a=x+(k-1)*17
            vals=sorted(float(t['void']) for t in rows[k::3])
            assert len(vals)==256
            lo,hi=map(Y,(vals[102],vals[153]))
            line(a,lo,a,hi,col,1.2)
            for b in (lo,hi):line(a-3.5,b,a+3.5,b,col,1.2)
            dot(a,Y(statistics.median(vals)),col)
    label(240,4,'Comoving side length',10,ink,'center')
    c.showPage();c.save()
figure()
for name in ('PROOF','CORRECTION','NUMERICS'):
    s=Path(name+'.md').read_text()
    if name=='PROOF':
        s=s[s.index('## 1. '):]
        s=s.replace('## 1. The result for PC-3815','## 1. Model and results')
        s=s.replace('We specify a thermal front model and solve the [question](problem.json) in it.','We study the growth of connected regions and the ultimate phase composition in a thermal front model.')
    s=re.sub(r'\[([^]\n]+)\]\((?!https?://)[^)]+\)',r'\1',s)
    s=s.replace('’',"'").replace('–','--')
    s=re.sub(r'(?m)^\\(?:\[|\])$', '$$',s)
    # The tables are set directly in TeX at natural width.
    def table(m):
        x=[r.strip().strip('|').split('|') for r in m[0].splitlines()]
        n=len(x[0])
        def row(y):return ' & '.join(z.strip() for z in y)+r' \\'
        return '\n\n'+r'\begin{center}\small\begin{tabular}{'+'r'*n+r'}\toprule'+'\n'+row(x[0])+'\n'+r'\midrule'+'\n'+'\n'.join(row(y) for y in x[2:])+'\n'+r'\bottomrule\end{tabular}\end{center}'+'\n\n'
    s=re.sub(r'(?m)(?:^\|.*\|\n)+',table,s)
    t=subprocess.run([pypandoc.get_pandoc_path(),'-f','markdown+tex_math_dollars+raw_tex-smart','-t','latex','--wrap=none'],input=s,text=True,check=True,capture_output=True).stdout
    t=t.replace(r'\subsection{',r'\mainhead{').replace(r'\subsubsection{',r'\subsec{')
    t=re.sub(r'\\phantomsection\\label\{[^}]+\}',r'',t)
    t=re.sub(r'(\\tag\{[^}]+\})\s*\\end\{split\}',r'\\end{split}\1',t)
    t=t.replace(r'\begin{split}',r'\begin{aligned}').replace(r'\end{split}',r'\end{aligned}')
    if name=='NUMERICS':
        t=t.replace('At side 24',r'''\clearpage\begin{figure}[!ht]\centering
\includegraphics[width=.94\linewidth]{wrapping.pdf}
\caption{Each point is a sample median over 256 trials. The bars give the simultaneous order-statistic intervals described in the text. The dashed line is the static prescription.}\end{figure}
At side 24''')
    Path(name+'.tex').write_text(t)
Path('PC3815.tex').write_text(r'''\documentclass[11pt,letterpaper]{article}
\usepackage[T1]{fontenc}
\usepackage[margin=1in,top=0.96in,bottom=0.98in,headheight=15pt]{geometry}
\usepackage{amsmath,amssymb,lmodern,microtype,graphicx,xcolor,booktabs,enumitem,fancyhdr,titlesec}
\usepackage[pdfencoding=auto]{hyperref}
\definecolor{ink}{HTML}{153443}\definecolor{teal}{HTML}{027365}
\hypersetup{colorlinks=true,urlcolor=teal,linkcolor=teal,pdftitle={Bubble connectivity and competing fronts on an expanding background}}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\sffamily\small\color{teal}PC-3815\quad/\quad Cosmology}
\fancyhead[R]{\sffamily\small\color{ink}Bubble connectivity and competing fronts}
\fancyfoot[R]{\sffamily\small\color{teal}\thepage}
\renewcommand{\headrulewidth}{0.35pt}
\newcommand{\mainhead}[1]{\section*{#1}}
\newcommand{\subsec}[1]{\subsection*{#1}}
\titleformat{\section}{\sffamily\bfseries\Large\color{ink}}{}{0pt}{}
\titleformat{\subsection}{\sffamily\bfseries\large\color{teal}}{}{0pt}{}
\titlespacing*{\section}{0pt}{12pt}{5pt}
\titlespacing*{\subsection}{0pt}{10pt}{3pt}
\setlist{leftmargin=1.4em,topsep=3pt,itemsep=2pt,parsep=0pt}
\newcommand{\tightlist}{}
\setlength{\parindent}{0pt}\setlength{\parskip}{5pt}
\emergencystretch=2em\raggedbottom
\clubpenalty=5000\widowpenalty=5000\displaywidowpenalty=5000
\begin{document}
{\sffamily\color{ink}\bfseries\fontsize{22}{25}\selectfont Bubble connectivity and competing fronts\\on an expanding background\par}
\vspace{5pt}
{\small\sffamily\color{teal}PC-3815\qquad First-order phase transitions\hfill 20 December 2026\par}
\vspace{5pt}
{\small\textbf{Abstract.}\enspace For a thermal transition in flat expanding space, we derive two finite tests which bracket the infinite-volume connectivity time. Examples with common temperature-dependent rates and different expansion histories give disjoint rigorous intervals for the false-vacuum fraction at onset. A conditional Poisson construction retains spatial correlations when multiple phases nucleate and are subsequently replaced by competing fronts. For two generations moving at different speeds, we compute the exact long-time decay coefficient for the fraction outside the terminal phases. Its first correction changes from cubic to quadratic order as the secondary rate overtakes the primary rate. We also report first-wrapping measurements from 1,024 draws of three paired histories each.\par}
\input{PROOF.tex}
\input{CORRECTION.tex}
\input{NUMERICS.tex}
\end{document}
''')
for _ in range(2):
    cp=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','-output-directory='+str(tmp),'PC3815.tex'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    if cp.returncode:print(cp.stdout[-1700:]);sys.exit(cp.returncode)
src=tmp/'PC3815.pdf'
print('pages',len(PdfReader(src).pages))
shutil.copyfile(src,out/'PC3815.pdf')
