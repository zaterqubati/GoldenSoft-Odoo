"""SYSTEM_DOCUMENTATION/*.md -> one HTML (RTL, Arabic) -> PDF with Chrome. Pictures are made smaller
for the PDF only (the folder keeps the full pictures)."""
import glob, os, re, subprocess, sys
from PIL import Image

DOC = sys.argv[1]
WORK = sys.argv[2]
os.makedirs(os.path.join(WORK, "images"), exist_ok=True)
for f in glob.glob(os.path.join(DOC, "images", "*")):
    out = os.path.join(WORK, "images", os.path.splitext(os.path.basename(f))[0] + ".jpg")
    if os.path.exists(out):
        continue
    im = Image.open(f).convert("RGB")
    if im.width > 1000:
        im = im.resize((1000, int(im.height * 1000 / im.width)))
    im.save(out, "JPEG", quality=50, optimize=True)
parts = []
for md in sorted(glob.glob(os.path.join(DOC, "[0-1][0-9]-*.md"))):
    t = open(md).read()
    t = re.sub(r"<!--detail-->.*?<!--/detail-->", "\n*جدول الحقول التفصيلي لهذه الشاشة في ملف Markdown للفصل.*\n", t, flags=re.S)
    if os.path.basename(md).startswith("08-"):
        t = re.sub(r"(\n#### [^\n]+\n)(.*?)(?=\n#### |\n## |\Z)", lambda mm: mm.group(1) + "\n".join(l for l in mm.group(2).split("\n") if not l.startswith("|")), t, flags=re.S)
    t = re.sub(r"\(images/([^)]+)\.(png|jpg)\)", r"(images/\1.jpg)", t)
    # links between chapters become links inside the one document
    t = re.sub(r"\]\([0-9]{2}-[A-Za-z-]+\.md#", "](#", t)
    lines, prev = [], ""
    for line in t.split("\n"):
        is_item = re.match(r"^\s*(- |\* |\d+\. )", line)
        prev_item = re.match(r"^\s*(- |\* |\d+\. )", prev) or prev.startswith("  ")
        if is_item and prev.strip() and not prev_item and not prev.startswith("|"):
            lines.append("")
        lines.append(line)
        prev = line
    parts.append("\n".join(lines))
open(os.path.join(WORK, "all.md"), "w").write("\n\n<div class='pb'></div>\n\n".join(parts))
css = """
@page { size: A4; margin: 14mm 12mm 16mm 12mm; @bottom-center { content: counter(page); } }
html { direction: rtl; }
body { max-width: none !important; margin: 0 !important; padding: 0 !important; font-family: 'Noto Naskh Arabic', 'Noto Sans Arabic', 'DejaVu Sans', sans-serif; font-size: 10.5pt; line-height: 1.55; color: #1b1b1b; }
h1 { font-size: 20pt; color: #0f1c33; border-bottom: 3px solid #f5b82e; padding-bottom: 4px; page-break-before: always; }
h1:first-of-type { page-break-before: avoid; }
h2 { font-size: 15pt; color: #16294a; margin-top: 18px; }
h3 { font-size: 12.5pt; color: #0f1c33; background: #f3f5f9; padding: 4px 8px; border-right: 4px solid #f5b82e; page-break-after: avoid; }
h4 { font-size: 11pt; color: #16294a; page-break-after: avoid; }
table { border-collapse: collapse; width: 100%; font-size: 8.6pt; margin: 6px 0 10px; page-break-inside: auto; }
tr { page-break-inside: avoid; }
th, td { border: 1px solid #c9d1de; padding: 3px 5px; vertical-align: top; text-align: right; }
th { background: #16294a; color: #fff; }
tr:nth-child(even) td { background: #f7f9fc; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 8pt; direction: ltr; unicode-bidi: embed; background: #eef1f6; padding: 0 3px; border-radius: 3px; }
img { max-width: 100%; border: 1px solid #c9d1de; margin: 4px 0; page-break-inside: avoid; }
td img { max-width: 260px; }
em { color: #555; }
blockquote { border-right: 4px solid #d62828; background: #fff4f4; margin: 6px 0; padding: 4px 10px; }
.pb { page-break-after: always; }
.cover { text-align: center; padding-top: 70mm; page-break-after: always; }
.cover h1 { border: none; font-size: 30pt; page-break-before: avoid; }
#TOC { page-break-after: always; font-size: 9.5pt; }
#TOC ul { list-style: none; padding-right: 14px; }
#TOC > ul > li > ul > li > ul { display: none; }
"""
open(os.path.join(WORK, "style.css"), "w").write(css)
cover = """<div class='cover'><h1>GOLDEN ERP</h1><h2>التوثيق الشامل للنظام</h2>
<p>Complete System Documentation</p><p>المطاعم · نقاط البيع · المخزون والمشتريات · المحاسبة · الموارد البشرية والرواتب · الصلاحيات · التقارير</p>
<p>31 ديسمبر 2026 — Odoo 20 Community + 26 وحدة GOLDEN ERP</p></div>"""
open(os.path.join(WORK, "cover.html"), "w").write(cover)
subprocess.run(["pandoc", "all.md", "-f", "markdown-yaml_metadata_block-tex_math_dollars-subscript-superscript-implicit_figures", "-t", "html5", "-s", "--toc", "--toc-depth=2",
                "--metadata", "title=GOLDEN ERP — التوثيق الشامل", "--metadata", "lang=ar", "--metadata", "dir=rtl",
                "-c", "style.css", "-B", "cover.html", "-o", "guide.html"], cwd=WORK, check=True)
h = open(os.path.join(WORK, "guide.html")).read()
h = h.replace('<header id="title-block-header">', '<header id="title-block-header" style="display:none">')
h = h.replace('<nav id="TOC" role="doc-toc">', '<nav id="TOC" role="doc-toc"><h2>المحتويات</h2>')
# short ids (long Arabic ids upset some PDF readers)
ids = {}
def short(mm):
    old = mm.group(1)
    if old.startswith("s") and old[1:].isdigit():
        return mm.group(0)
    ids.setdefault(old, f"h{len(ids) + 1}")
    return f'id="{ids[old]}"'
h = re.sub(r'id="([^"]+)"', short, h)
h = re.sub(r'href="#([^"]+)"', lambda mm: f'href="#{ids.get(mm.group(1), mm.group(1))}"', h)
open(os.path.join(WORK, "guide.html"), "w").write(h)
subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                "--virtual-time-budget=60000", f"--print-to-pdf={os.path.join(WORK, 'guide.pdf')}",
                "file://" + os.path.join(WORK, "guide.html")], check=True, timeout=1800)
print("PDF", os.path.getsize(os.path.join(WORK, "guide.pdf")) // 1024, "KB")
