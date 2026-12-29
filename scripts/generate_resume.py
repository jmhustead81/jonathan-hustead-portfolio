"""Generate Jonathan Hustead resume PDF from current portfolio content."""

from pathlib import Path

from reportlab.lib.colors import Color, HexColor
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    Frame,
    PageTemplate,
    BaseDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    KeepTogether,
    HRFlowable,
)

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public" / "docs" / "Resume_Jonathan_Hustead_Staff_Software_Engineer.pdf"

INK = HexColor("#152729")
MUTED = HexColor("#5c6570")
ACCENT = HexColor("#075951")
RULE = HexColor("#d5dbe3")
LIGHT = HexColor("#f4f6f8")


def styles():
    return {
        "name": ParagraphStyle(
            "name",
            fontName="Helvetica-Bold",
            fontSize=22,
            leading=26,
            textColor=INK,
            spaceAfter=2,
        ),
        "title": ParagraphStyle(
            "title",
            fontName="Helvetica",
            fontSize=11,
            leading=14,
            textColor=ACCENT,
            spaceAfter=4,
        ),
        "contact": ParagraphStyle(
            "contact",
            fontName="Helvetica",
            fontSize=9.6,
            leading=13.5,
            textColor=MUTED,
            spaceAfter=10,
        ),
        "h2": ParagraphStyle(
            "h2",
            fontName="Helvetica-Bold",
            fontSize=10,
            leading=13,
            textColor=INK,
            spaceBefore=8,
            spaceAfter=4,
        ),
        "body": ParagraphStyle(
            "body",
            fontName="Helvetica",
            fontSize=9.6,
            leading=13.5,
            textColor=INK,
            spaceAfter=6,
        ),
        "role": ParagraphStyle(
            "role",
            fontName="Helvetica-Bold",
            fontSize=10,
            leading=13,
            textColor=INK,
        ),
        "meta": ParagraphStyle(
            "meta",
            fontName="Helvetica",
            fontSize=9.6,
            leading=13.5,
            textColor=MUTED,
            spaceAfter=3,
        ),
        "bullet": ParagraphStyle(
            "bullet",
            fontName="Helvetica",
            fontSize=9.6,
            leading=13.5,
            textColor=INK,
            leftIndent=10,
            firstLineIndent=-10,
            spaceAfter=2,
        ),
        "small": ParagraphStyle(
            "small",
            fontName="Helvetica",
            fontSize=9,
            leading=12,
            textColor=INK,
        ),
        "smallBold": ParagraphStyle(
            "smallBold",
            fontName="Helvetica-Bold",
            fontSize=9,
            leading=12,
            textColor=INK,
        ),
        "mutedSmall": ParagraphStyle(
            "mutedSmall",
            fontName="Helvetica",
            fontSize=8,
            leading=10,
            textColor=MUTED,
        ),
    }


def p(text: str, style):
    return Paragraph(text.replace("&", "&amp;"), style)


def section(title: str, s) -> list:
    return [
        p(title.upper(), s["h2"]),
        HRFlowable(width="100%", thickness=1, color=RULE, spaceBefore=0, spaceAfter=6),
    ]


def job(role, company, location, dates, bullets, s) -> KeepTogether:
    bits = [
        Table(
            [[p(role, s["role"]), p(dates, s["meta"])]],
            colWidths=[5.1 * inch, 2.13 * inch],
        ),
        p(f"{company} | {location}", s["meta"]),
    ]
    bits[0].setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("ALIGN", (1, 0), (1, 0), "RIGHT"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
            ]
        )
    )
    for b in bullets:
        bits.append(p(f"- {b}", s["bullet"]))
    bits.append(Spacer(1, 10))
    return KeepTogether(bits)


def build():
    s = styles()
    doc = BaseDocTemplate(
        str(OUT),
        pagesize=letter,
        leftMargin=0.55 * inch,
        rightMargin=0.55 * inch,
        topMargin=0.45 * inch,
        bottomMargin=0.45 * inch,
        title="Jonathan Hustead - Staff Software Engineer",
        author="Jonathan Hustead",
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame])])

    summary = (
        "Staff Software Engineer with over 20 years in web development. I lead front-end architecture "
        "at SS&C Advent, where product teams share UI components across financial applications. "
        "Previously, I built page templates and styles for hundreds of sports storefronts at Fanatics."
    )

    experience = [
        (
            "Staff Software Engineer",
            "SS&C Advent",
            "Jacksonville, FL",
            "Aug 2018 - Present",
            [
                "Lead UI architecture for enterprise products, working with design and engineering to define shared templates and patterns teams can reuse.",
                "Build production front-end layouts in .NET and .NET Core with MVC, AngularJS, jQuery, and Kendo UI.",
                "Test workflows with stakeholders using interactive prototypes before connecting to live APIs.",
                "Develop shared components in Razor Class Libraries for .NET 10 applications and introduce micro-frontends into existing products.",
            ],
        ),
        (
            "Web Marketing Manager",
            "Optimum Healthcare IT",
            "Jacksonville, FL",
            "Jun 2016 - Jun 2018",
            [
                "Designed and developed corporate websites with the creative director.",
                "Built and maintained custom WordPress applications with PHP, jQuery, HTML5, and CSS3.",
            ],
        ),
        (
            "Senior UI Engineer",
            "Clearsense, LLC",
            "Jacksonville, FL",
            "Jun 2015 - Jun 2016",
            [
                "Helped establish the first UI framework for healthcare applications at Clearsense.",
                "Built interactive prototypes in AngularJS and ASP.NET MVC for executive reviews.",
            ],
        ),
        (
            "Lead Front-End Developer",
            "Fanatics, Inc.",
            "Jacksonville, FL",
            "May 2010 - Jun 2015",
            [
                "Worked with IT, design, SEO, and marketing to define front-end layouts and the technical requirements behind them.",
                "Built prototype pages and style systems that kept branding consistent across hundreds of high-traffic sports storefronts.",
            ],
        ),
    ]

    technical = [
        ".NET 10",
        "Razor Class Libraries",
        "ASP.NET MVC",
        "Alpine.js",
        "htmx",
        "AngularJS",
        "jQuery",
        "Tailwind CSS",
        "Bootstrap",
        "Kendo UI",
        "Python",
        "PHP",
        "WordPress",
        "Coveo Search",
    ]
    expertise = [
        "UI/UX Architecture",
        "Design systems",
        "Micro-Frontends",
        "Rapid prototyping",
        "Web accessibility",
        "E-commerce Systems",
        "Analytics & SEO",
        "Usability Testing",
    ]

    story = []
    story.append(p("JONATHAN HUSTEAD", s["name"]))
    story.append(p("Staff Software Engineer", s["title"]))
    story.append(
        p(
            "Jacksonville, FL  |  <link href='https://jonathanhustead.com/'>jonathanhustead.com</link>  |  <link href='https://linkedin.com/in/jmhustead'>linkedin.com/in/jmhustead</link>  |  <link href='https://github.com/jmhustead81'>github.com/jmhustead81</link>",
            s["contact"],
        )
    )

    story.extend(section("Professional Summary", s))
    story.append(p(summary, s["body"]))

    story.extend(section("Professional Experience", s))
    for item in experience:
        story.append(job(*item, s))

    # Skills + education side by side
    tech_text = "  |  ".join(technical)
    expertise_text = "  |  ".join(expertise)

    left = [
        p("TECHNICAL SKILLS", s["smallBold"]),
        Spacer(1, 3),
        HRFlowable(width="100%", thickness=1, color=RULE, spaceBefore=0, spaceAfter=5),
        p(tech_text, s["small"]),
        Spacer(1, 8),
        p("CORE EXPERTISE", s["smallBold"]),
        Spacer(1, 3),
        HRFlowable(width="100%", thickness=1, color=RULE, spaceBefore=0, spaceAfter=5),
        p(expertise_text, s["small"]),
    ]
    right = [
        p("EDUCATION", s["smallBold"]),
        Spacer(1, 3),
        HRFlowable(width="100%", thickness=1, color=RULE, spaceBefore=0, spaceAfter=5),
        p("Master of Science", s["smallBold"]),
        p("Management Information Systems", s["small"]),
        p("University of Central Florida", s["mutedSmall"]),
        p("2007", s["mutedSmall"]),
        Spacer(1, 6),
        p("Bachelor of Science", s["smallBold"]),
        p("Information Technology", s["small"]),
        p("University of Central Florida", s["mutedSmall"]),
        p("2005", s["mutedSmall"]),
    ]

    grid = Table([[left, right]], colWidths=[5.0 * inch, 2.23 * inch])
    grid.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (0, 0), 12),
                ("RIGHTPADDING", (1, 0), (1, 0), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
            ]
        )
    )
    story.append(Spacer(1, 2))
    story.append(grid)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.build(story)
    print(f"Wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    build()
