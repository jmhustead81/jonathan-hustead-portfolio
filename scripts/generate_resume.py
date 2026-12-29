"""Build a one-page US Letter résumé using the site's local fonts."""
from io import BytesIO
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont as EmbeddedFont
from reportlab.pdfgen.canvas import Canvas

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public/docs/Resume_Jonathan_Hustead_Staff_Software_Engineer.pdf"
LEFT, RIGHT = 40, 572
INK = HexColor("#17262e")
TEAL = HexColor("#075951")
MUTED = HexColor("#435762")
RULE = HexColor("#b4c9c6")


def load_fonts():
    for name, weight in [("Plex", 400), ("PlexSemi", 600), ("Serif", 560)]:
        path = (f"@fontsource/ibm-plex-sans/files/ibm-plex-sans-latin-{weight}-normal.woff2"
                if name != "Serif" else
                "@fontsource-variable/source-serif-4/files/source-serif-4-latin-standard-normal.woff2")
        font = TTFont(ROOT / "node_modules" / path, recalcTimestamp=False)
        if name == "Serif":
            instantiateVariableFont(font, {"wght": weight, "opsz": 36}, inplace=True)
        font.flavor = None
        stream = BytesIO()
        font.save(stream)
        stream.seek(0)
        pdfmetrics.registerFont(EmbeddedFont(name, stream))


def build():
    load_fonts()
    buf = BytesIO()
    c = Canvas(buf, pagesize=letter, invariant=True)
    c.setTitle("Jonathan Hustead | Staff Software Engineer")
    c.setAuthor("Jonathan Hustead")
    c.setSubject("Front-end architecture and web development")
    y = 728

    def text(x, value, size=10.5, font="Plex", color=INK, limit=RIGHT):
        end = x + pdfmetrics.stringWidth(value, font, size)
        if end > limit + .01:
            raise ValueError(f"Line too wide: {value}")
        c.setFillColor(color)
        c.setFont(font, size)
        c.drawString(x, y, value)
        return end

    def line(value, bullet=False):
        nonlocal y
        x = LEFT + (13 if bullet else 0)
        if bullet:
            text(LEFT, "•", 10, "PlexSemi", TEAL)
        for part in simpleSplit(value, "Plex", 10.5, RIGHT - x):
            text(x, part)
            y -= 15
        y -= 2.5

    def section(title):
        nonlocal y
        y -= 14
        end = text(LEFT, title, 14, "PlexSemi", TEAL)
        c.setStrokeColor(RULE)
        c.setLineWidth(.7)
        c.line(end + 12, y + 4, RIGHT, y + 4)
        y -= 22

    def job(role, company, dates, *points):
        nonlocal y
        start = RIGHT - pdfmetrics.stringWidth(dates, "Plex", 10)
        end = text(LEFT, role, 12, "PlexSemi")
        text(end + 9, company, 11, "Plex", TEAL, start - 10)
        text(start, dates, 10, "Plex", MUTED)
        y -= 19
        for point in points:
            line(point, True)
        y -= 8

    def row(label, value):
        nonlocal y
        text(LEFT, label, 10.5, "PlexSemi", INK, 159)
        text(164, value)
        y -= 18

    text(LEFT, "Jonathan Hustead", 34, "Serif")
    y -= 23
    text(LEFT, "Staff Software Engineer", 15, "PlexSemi", TEAL)
    y -= 20
    x = text(LEFT, "Jacksonville, FL", 10, "Plex", MUTED)
    for label, url in [
        ("jonathanhustead.com", "https://jonathanhustead.com/"),
        ("linkedin.com/in/jmhustead", "https://www.linkedin.com/in/jmhustead"),
        ("github.com/jmhustead81", "https://github.com/jmhustead81"),
    ]:
        left = x + 18
        x = text(left, label, 10, "Plex", TEAL)
        c.linkURL(url, (left, y - 3, x, y + 10), relative=0)
    y -= 23
    line("I lead front-end architecture at SS&C Advent, where I build shared components for financial "
         "applications. I’ve spent over 20 years in web development, including five years leading front-end work on "
         "hundreds of sports storefronts at Fanatics.")

    section("Experience")
    job("Staff Software Engineer", "SS&C Advent", "Aug 2018 to Present",
        "Set standards for page layouts and accessible interactions across financial applications. "
        "Work with designers and product teams to decide which patterns to share.",
        "Build .NET 10 components in Razor Class Libraries so teams can reuse controls and share "
        "accessibility fixes across applications.",
        "Prototype workflows with stakeholders before connecting them to live data. Use those reviews "
        "to identify where individual products need different behavior.",
        "Introduce micro-frontends into existing products while maintaining ASP.NET MVC applications "
        "that use AngularJS and Kendo UI.")
    job("Web Marketing Manager", "Optimum Healthcare IT", "Jun 2016 to Jun 2018",
        "Partnered with the creative director on the public website and employee portal. Built and "
        "maintained custom WordPress applications in PHP and JavaScript.")
    job("Senior UI Engineer", "Clearsense", "Jun 2015 to Jun 2016",
        "Helped establish the first UI framework for the company’s healthcare products. Built interactive "
        "prototypes in AngularJS and ASP.NET MVC for executive reviews.")
    job("Lead Front-End Developer", "Fanatics", "May 2010 to Jun 2015",
        "Led front-end development for hundreds of sports storefronts. Built page templates and shared "
        "styles that let each store use its own team colors and branding.",
        "Prototyped store pages with design and marketing to meet brand and SEO requirements.")

    section("Technical skills")
    row("Current stack", ".NET 10, Tailwind CSS, htmx, Alpine.js")
    row("UI architecture", "Razor Class Libraries, ASP.NET MVC, design systems, micro-frontends")
    row("Web development", "JavaScript, HTML, CSS, AngularJS, Kendo UI, jQuery, PHP, WordPress")
    row("Additional skills", "Python, Bootstrap, Coveo Search, usability testing, SEO")
    row("Development tools", "Git, Claude Code, ChatGPT Codex, Google Antigravity")

    section("Education")
    row("M.S., 2007", "Management Information Systems, University of Central Florida")
    row("B.S., 2005", "Information Technology, University of Central Florida")
    if y < 13:
        raise ValueError(f"Content exceeds the printable area: {y}")
    c.showPage()
    c.save()
    OUT.write_bytes(buf.getvalue())


if __name__ == "__main__":
    build()
