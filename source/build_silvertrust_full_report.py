from pathlib import Path
from html import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    KeepTogether,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path("/workspace/scratch/8c1317fb6b15")
PDF_DIR = ROOT / "output" / "pdf"
HTML_DIR = ROOT / "output" / "html"
PDF_PATH = PDF_DIR / "SilverTrust_Dual_Role_Full_Report_Walid_Barakat.pdf"
HTML_PATH = HTML_DIR / "SilverTrust_Dual_Role_Full_Interactive_Report_Walid_Barakat.html"

NAVY = colors.HexColor("#0B2545")
BLUE = colors.HexColor("#1565C0")
MID_BLUE = colors.HexColor("#2E74B5")
PALE_BLUE = colors.HexColor("#EAF3FB")
LIGHT_BLUE = colors.HexColor("#F4F8FC")
INK = colors.HexColor("#172B3A")
MUTED = colors.HexColor("#50667A")
WHITE = colors.white
AMBER = colors.HexColor("#FFF4D6")
AMBER_BORDER = colors.HexColor("#D59B15")


SOURCES = [
    ("Eurostat, Digitalisation in Europe 2026", "https://ec.europa.eu/eurostat/web/interactive-publications/digitalisation-2026"),
    ("OECD, 2025 definition of e-commerce", "https://www.oecd.org/en/publications/the-2025-oecd-definition-of-e-commerce-and-guidelines-for-interpretation_2254f1de-en.html"),
    ("OECD, Local retail, global trends", "https://www.oecd.org/en/publications/local-retail-global-trends_55e2edec-en/full-report/overview_495627bd.html"),
    ("Zalando, enhanced AI assistant", "https://corporate.zalando.com/en/technology/more-personal-and-smarter-zalando-assistant-enhanced-capabilities-inspire-customers"),
    ("Zalando, full-year 2025 results", "https://corporate.zalando.com/en/investor-relations/zalando-full-year-2025-results"),
    ("Shopify, Universal Commerce Protocol", "https://www.shopify.com/news/ai-commerce-at-scale"),
    ("European Commission, consumer conditions data", "https://commission.europa.eu/strategy-and-policy/policies/consumers/consumer-protection-policy/key-consumer-data_en"),
    ("IEA, Energy and AI executive summary", "https://www.iea.org/reports/energy-and-ai/executive-summary"),
    ("European Commission, digitalisation of the energy system", "https://energy.ec.europa.eu/topics/eus-energy-system/digitalisation-energy-system_en"),
    ("European Commission, AI.grids flagship projects", "https://energy.ec.europa.eu/news/flagship-projects-ai-grids-and-data-centre-sustainability-2026-06-04_en"),
    ("CORDIS, TwinEU project", "https://cordis.europa.eu/project/id/101136119"),
    ("European Commission, EU AI Act", "https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai"),
    ("European Commission, GDPR legal framework", "https://commission.europa.eu/law/law-topic/data-protection/legal-framework-eu-data-protection_en"),
]


def register_fonts():
    regular = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    bold = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    italic = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Oblique.ttf"
    pdfmetrics.registerFont(TTFont("DejaVu", regular))
    pdfmetrics.registerFont(TTFont("DejaVu-Bold", bold))
    pdfmetrics.registerFont(TTFont("DejaVu-Italic", italic))


def header_footer(canvas, doc):
    canvas.saveState()
    width, height = A4
    canvas.setFillColor(NAVY)
    canvas.rect(0, height - 13 * mm, width, 13 * mm, fill=1, stroke=0)
    canvas.setFillColor(WHITE)
    canvas.setFont("DejaVu-Bold", 8)
    canvas.drawString(18 * mm, height - 8.4 * mm, "SILVERTRUST | AI CONSULTING AND INTEGRATION")
    canvas.setFont("DejaVu", 8)
    canvas.drawRightString(width - 18 * mm, height - 8.4 * mm, "Dual-role project report")
    canvas.setStrokeColor(colors.HexColor("#BBD7EF"))
    canvas.line(18 * mm, 14 * mm, width - 18 * mm, 14 * mm)
    canvas.setFillColor(MUTED)
    canvas.setFont("DejaVu", 7.5)
    canvas.drawString(18 * mm, 9 * mm, "Prepared by Walid Barakat | 27 August 2026")
    canvas.drawRightString(width - 18 * mm, 9 * mm, f"Page {doc.page}")
    canvas.restoreState()


def styles():
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle(
            "Title", parent=base["Title"], fontName="DejaVu-Bold", fontSize=26,
            leading=31, textColor=NAVY, alignment=TA_LEFT, spaceAfter=8,
        ),
        "subtitle": ParagraphStyle(
            "Subtitle", parent=base["Normal"], fontName="DejaVu", fontSize=11.5,
            leading=16, textColor=MUTED, spaceAfter=12,
        ),
        "h1": ParagraphStyle(
            "H1", parent=base["Heading1"], fontName="DejaVu-Bold", fontSize=17,
            leading=21, textColor=NAVY, spaceBefore=2, spaceAfter=8,
        ),
        "h2": ParagraphStyle(
            "H2", parent=base["Heading2"], fontName="DejaVu-Bold", fontSize=11.5,
            leading=14, textColor=BLUE, spaceBefore=7, spaceAfter=4,
        ),
        "body": ParagraphStyle(
            "Body", parent=base["BodyText"], fontName="DejaVu", fontSize=8.8,
            leading=12.4, textColor=INK, spaceAfter=5,
        ),
        "small": ParagraphStyle(
            "Small", parent=base["BodyText"], fontName="DejaVu", fontSize=7.5,
            leading=10.4, textColor=INK, spaceAfter=3,
        ),
        "tiny": ParagraphStyle(
            "Tiny", parent=base["BodyText"], fontName="DejaVu", fontSize=6.5,
            leading=8.5, textColor=INK,
        ),
        "bullet": ParagraphStyle(
            "Bullet", parent=base["BodyText"], fontName="DejaVu", fontSize=8.4,
            leading=11.5, textColor=INK, leftIndent=11, firstLineIndent=-7,
            bulletIndent=2, spaceAfter=3,
        ),
        "callout": ParagraphStyle(
            "Callout", parent=base["BodyText"], fontName="DejaVu-Bold", fontSize=9,
            leading=12.5, textColor=NAVY, alignment=TA_LEFT,
        ),
        "quote": ParagraphStyle(
            "Quote", parent=base["BodyText"], fontName="DejaVu-Italic", fontSize=9,
            leading=13, textColor=NAVY, leftIndent=8, rightIndent=8, spaceAfter=4,
        ),
        "cover_badge": ParagraphStyle(
            "CoverBadge", parent=base["BodyText"], fontName="DejaVu-Bold", fontSize=10,
            leading=13, textColor=WHITE, alignment=TA_CENTER,
        ),
        "source": ParagraphStyle(
            "Source", parent=base["BodyText"], fontName="DejaVu", fontSize=7,
            leading=9.4, textColor=INK, leftIndent=10, firstLineIndent=-8, spaceAfter=3,
        ),
    }


def P(text, style):
    return Paragraph(text, style)


def bullet(text, s):
    return P("• " + text, s["bullet"])


def badge(text, bg, s):
    table = Table([[P(text, s["cover_badge"])]], colWidths=[75 * mm], rowHeights=[12 * mm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOX", (0, 0), (-1, -1), 0.8, bg),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ]))
    return table


def callout(title, text, s, private=False):
    bg = AMBER if private else PALE_BLUE
    border = AMBER_BORDER if private else MID_BLUE
    cells = [[P(title, s["callout"]), P(text, s["small"])]]
    table = Table(cells, colWidths=[38 * mm, 125 * mm])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("BOX", (0, 0), (-1, -1), 0.8, border),
        ("LINEBEFORE", (0, 0), (0, -1), 4, border),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return table


def section_table(rows, widths, s, header=True):
    formatted = []
    for r_idx, row in enumerate(rows):
        formatted.append([
            P(str(cell), s["small"] if r_idx or not header else s["callout"])
            for cell in row
        ])
    table = Table(formatted, colWidths=widths, repeatRows=1 if header else 0)
    commands = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#BDD0DF")),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]
    if header:
        commands += [("BACKGROUND", (0, 0), (-1, 0), PALE_BLUE), ("TEXTCOLOR", (0, 0), (-1, 0), NAVY)]
        if len(rows) > 1:
            commands += [("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, LIGHT_BLUE])]
    table.setStyle(TableStyle(commands))
    return table


def build_pdf():
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    register_fonts()
    s = styles()
    doc = BaseDocTemplate(
        str(PDF_PATH), pagesize=A4,
        rightMargin=18 * mm, leftMargin=18 * mm,
        topMargin=20 * mm, bottomMargin=18 * mm,
        title="SilverTrust Dual-Role AI Consulting Project Report",
        author="Walid Barakat",
        subject="E-commerce Consultant and Energy Client role preparation",
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="body")
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=header_footer)])
    story = []
    compact = dict(s)
    compact["small"] = s["tiny"]

    story += [Spacer(1, 20 * mm), P("SilverTrust Dual-Role Project", s["title"]),
              P("Sector research, discovery questionnaire, interview scenarios and role-play scripts", s["subtitle"])]
    role_row = Table([
        [badge("E-commerce Consultant (Sheep Role)", BLUE, s), badge("Energy Client (Cat Role)", NAVY, s)]
    ], colWidths=[81.5 * mm, 81.5 * mm])
    role_row.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                                  ("RIGHTPADDING", (0, 0), (-1, -1), 6)]))
    story += [role_row, Spacer(1, 12 * mm)]
    story += [callout("Purpose", "Prepare both sides of the paired consulting exercise: advise an e-commerce client through structured discovery, while presenting a realistic energy-engineering challenge to the partner consultant without revealing the diagnosis too early.", s)]
    story += [Spacer(1, 8 * mm), P("Submission map", s["h1"])]
    map_rows = [
        ["Part", "Contents", "Use"],
        ["1. Sheep Role", "One-page sector research, trends, AI opportunities, case study", "Consultant knowledge base"],
        ["2. Discovery", "Questionnaire, listening scenarios, interview flow", "Client interview"],
        ["3. Cat Role", "Partner-safe company brief and opening script", "Share with course fellow"],
        ["4. Private appendix", "Hidden need, figures, answer bank and challenge scripts", "Personal preparation only"],
        ["5. Sources", "Official and primary references", "Evidence and follow-up reading"],
    ]
    story += [section_table(map_rows, [28 * mm, 82 * mm, 53 * mm], s)]
    story += [Spacer(1, 8 * mm), P("Project schedule", s["h2"])]
    schedule = [
        ["27 and 29 Aug (morning)", "Research and sector framing"],
        ["29 Aug (afternoon)", "Paired interviews"],
        ["1-2 Sep", "Analysis and deliverables"],
        ["5 Sep (afternoon)", "Presentations"],
    ]
    story += [section_table(schedule, [58 * mm, 105 * mm], s, header=False)]
    story += [Spacer(1, 12 * mm), P("Document-use note", s["h2"]),
              P("The formal two-page core appears first. The full Energy Client acting material follows as an appendix. Pages marked CONFIDENTIAL PREPARATION should not be sent to the partner before the interview.", s["body"]), PageBreak()]

    story += [P("Part 1 | E-commerce Sector Research", s["h1"]),
              P("E-commerce Consultant (Sheep Role) | Formal core, page 1 of 2", s["subtitle"])]
    story += [P("Sector picture", s["h2"]),
              P("E-commerce is the sale or purchase of goods or services through computer networks using methods designed to place or receive orders. It now covers direct-to-consumer stores, marketplaces, business-to-business portals, subscriptions, social commerce and omnichannel retail. In the EU, 78% of internet users bought online in 2025, while 24% of enterprises reported e-sales. The opportunity is large, but digital growth does not remove operational friction: 35% of recent online shoppers reported a problem. That makes customer experience, fulfilment reliability, returns and trustworthy data central consulting themes, not side issues.", s["body"])]
    trends = [
        ["Trend", "What it changes", "Consulting opportunity"],
        ["Generative and conversational commerce", "Discovery moves from menus and keywords toward natural-language advice.", "Ground assistants in catalog, policy and availability data; evaluate accuracy, conversion and escalation."],
        ["Personalisation and recommendations", "Customers expect relevant products, content and offers across channels.", "Build consent-aware recommendation systems and test uplift against a control group."],
        ["Predictive operations", "Demand, inventory, pricing and returns decisions increasingly use forecasting.", "Prioritise forecast use cases with measurable waste, stock-out or margin impact."],
        ["Visual and multimodal search", "Images, text and product attributes become one search surface.", "Improve product taxonomy, embeddings, accessibility and relevance evaluation."],
        ["Agentic commerce", "AI agents may discover products and prepare transactions across platforms.", "Design structured product data, permission boundaries and human confirmation for consequential actions."],
        ["Trust, privacy and accessibility", "Automation is judged on transparency, fairness, security and inclusion.", "Embed GDPR, EU AI Act screening, accessibility and audit evidence from the start."],
    ]
    story += [section_table(trends, [38 * mm, 58 * mm, 67 * mm], s)]
    story += [P("What an AI consulting and integration consultant contributes", s["h2"])]
    for text in [
        "Frames the business problem before selecting technology, using a baseline such as conversion, response time, forecast error, return rate or cost per order.",
        "Assesses data readiness across catalog, customer, order, inventory, content and service systems, including ownership and lawful use.",
        "Chooses a bounded pilot with a control or comparison group, clear human oversight, failure handling and stop criteria.",
        "Integrates the solution into existing workflows and measures adoption, value, quality, risk and operating cost after launch.",
    ]:
        story.append(bullet(text, s))
    story += [callout("Case study", "Zalando enhanced its assistant to understand multi-turn, natural-language requests and use customer context. The company later reported that size recommendations avoided more than 8% of size-related returns in 2025. The useful lesson is not to copy a feature. It is to connect AI to reliable product data, a defined customer decision and a measurable operating outcome, while recognising that the result is company-reported and context-specific.", s), PageBreak()]

    story += [P("Part 2 | Discovery Questionnaire and Interview", s["h1"]),
              P("E-commerce Consultant (Sheep Role) and partner-safe Energy Client (Cat Role) | Formal core, page 2 of 2", s["subtitle"])]
    q_rows = [
        ["Theme", "Questions to ask", "Listen for"],
        ["Business outcome", "What triggered this discussion? Which customer or operational result matters most? What is the baseline and target?", "A specific problem, owner, urgency and measurable value."],
        ["Customer journey", "Where do customers abandon, complain or need staff help? Can you walk me through one recent example?", "Evidence across discovery, checkout, delivery, return and service."],
        ["Operations", "Where do teams re-enter data or make repetitive decisions? Which errors create the most cost?", "Manual work, queue time, exceptions and decision rights."],
        ["Data", "Which catalog, customer, order and inventory data exist? Who owns them? How complete and current are they?", "Access, quality, labels, consent, retention and silos."],
        ["Technology", "Which commerce, CRM, service, analytics and integration tools are in use? What cannot be changed?", "APIs, legacy constraints, security and vendor dependencies."],
        ["Risk and governance", "What must always receive human approval? Which errors would be unacceptable?", "Privacy, bias, brand, fraud, accessibility and escalation."],
        ["Pilot", "What narrow workflow could be tested in 6-10 weeks? Which users, products and channels belong in scope?", "Sponsor, users, evaluation sample, control and stop conditions."],
        ["Adoption", "Whose work changes? What training, communication and support will be needed?", "Incentives, resistance, workflow fit and accountable owner."],
    ]
    story += [section_table(q_rows, [27 * mm, 82 * mm, 54 * mm], compact)]
    story += [P("Interview opening and closing", s["h2"]),
              P("Opening: Thank you for meeting with me. I would like to understand the business problem, the current workflow and the evidence before discussing solutions. I will ask about outcomes, users, data, systems and risk, then summarise what I heard and agree the next step.", s["quote"]),
              P("Closing: My working understanding is that the priority is [problem] for [users], currently measured by [baseline]. The main constraints are [constraints]. I will validate the evidence, compare suitable AI and non-AI options, and propose a small pilot with success and stop criteria. What have I misunderstood or missed?", s["quote"])]
    story += [P("Listening scenarios", s["h2"])]
    scenario_rows = [
        ["Client signal", "Consultant response"],
        ["We need a chatbot because competitors have one.", "Ask which customer task is failing, how often, and what better performance would look like."],
        ["Our data is everywhere, but AI can clean it.", "Map the minimum data needed, owners, quality issues and remediation effort before promising a model."],
        ["We want full automation.", "Identify decision consequences, exceptions and points where a person must review or approve."],
        ["We cannot share customer data.", "Explore minimisation, pseudonymisation, access controls, retention and whether a lower-risk dataset can prove value."],
    ]
    story += [section_table(scenario_rows, [62 * mm, 101 * mm], compact)]
    story += [callout("Partner-safe Cat Role brief", "i@work is a Germany-based firm delivering industrial energy-efficiency, electrification, renewable-energy, storage and grid-connection projects. The company is exploring AI and digital transformation but is unsure where to begin. As client, explain the workflow and one recent project when asked. Do not volunteer the preferred solution, hidden diagnosis or internal performance figures before the consultant's questions establish relevance.", s), PageBreak()]

    story += [P("Part 3 | Energy Client Acting Brief", s["h1"]),
              P("Energy Client (Cat Role) | Shareable role-play material", s["subtitle"])]
    story += [P("Client persona", s["h2"]),
              P("You are the Head of Industrial Energy Solutions at i@work. Your firm supports industrial clients with energy-efficiency studies, electrification planning, renewable-energy and battery projects, demand flexibility and grid-connection assessments. You understand engineering delivery and client pressures, but you are not yet convinced that AI is the right answer. You want advice that is practical, evidence-based and compatible with safety, confidentiality and professional accountability.", s["body"])]
    story += [P("Opening script", s["h2"]),
              P("We are considering how AI and digital transformation could improve our energy-project and grid-connection work, but I do not want to start with a fashionable tool and then search for a problem. Our teams receive many different files from industrial clients, and the early assessment phase can be slow and inconsistent. I would like your help identifying where AI could create measurable value, what data and controls we would need, and what a safe first pilot might look like.", s["quote"])]
    story += [P("Recent project scenario", s["h2"]),
              P("Use a food-processing facility as the example. The client is considering process electrification, rooftop solar PV, a battery energy-storage system, increased grid capacity and participation in demand response. Inputs arrive through email and project folders as energy bills, 15-minute load data, equipment lists, production schedules, single-line diagrams, earlier consultant reports, grid-operator correspondence, roof information and spreadsheets. The team must understand the site, reconcile conflicting data, identify missing inputs and prepare an initial opportunity brief for client discussion.", s["body"])]
    facts = [
        ["If asked about", "Partner-safe answer"],
        ["Current workflow", "A project lead gathers files, engineers inspect them, questions return to the client, and findings are assembled in spreadsheets and a presentation or report."],
        ["Where friction appears", "Information arrives in different formats and naming conventions. Important assumptions may sit inside emails or old reports, and several specialists may interpret the same evidence differently."],
        ["Technology landscape", "Email, SharePoint, spreadsheets, PDF and CAD files, metering exports, project folders, grid-operator portals and specialist engineering tools."],
        ["People affected", "Project managers, electrical and energy engineers, data analysts, account leads, client facility teams and external grid operators."],
        ["Non-negotiables", "Qualified engineers approve technical findings and savings claims. Source evidence must be traceable. Client data needs appropriate confidentiality and cybersecurity controls."],
        ["Desired result", "A faster, more consistent first assessment without weakening engineering judgement or client trust."],
    ]
    story += [section_table(facts, [43 * mm, 120 * mm], s)]
    story += [P("How to behave in the interview", s["h2"])]
    for text in [
        "Answer the question asked, then offer one concrete example from the food-processing case.",
        "Separate estimates from audited facts. Say when a number is directional rather than verified.",
        "Reveal operational detail progressively. Good questions earn more specific answers.",
        "Ask the consultant to explain the workflow, evidence, controls and measurement behind any recommendation.",
        "Stay open to AI, standard automation or process change. The aim is the right intervention, not an AI label.",
    ]:
        story.append(bullet(text, s))
    story += [PageBreak()]

    story += [P("Part 4 | Cat Role Interaction Scripts", s["h1"]),
              P("Energy Client (Cat Role) | Interview rehearsal", s["subtitle"])]
    response_rows = [
        ["If the consultant says", "Your response"],
        ["You need a chatbot.", "Which exact workflow would it improve, who would use it, and which metric should change? Our main concern may not be a conversational interface."],
        ["A digital twin will solve this.", "What real-time data and asset models would that require? Which decision would the twin improve in the first pilot?"],
        ["We can automate the assessment end to end.", "Our engineers remain accountable for technical conclusions. Where would human review occur, and how would evidence and uncertainty be shown?"],
        ["Replace the current platform.", "A full replacement may be too disruptive for a first step. Can value be tested within our current systems and a bounded dataset?"],
        ["The model is highly accurate.", "Accurate on which representative test set, against what baseline, and how does it perform on missing or conflicting project data?"],
    ]
    story += [section_table(response_rows, [55 * mm, 108 * mm], s)]
    story += [P("Questions you should ask the consultant", s["h2"])]
    for text in [
        "Which business problem would you prioritise first, and what evidence supports that choice?",
        "Why does this require AI rather than workflow redesign, rules or conventional automation?",
        "What minimum data is needed, and how will quality, permission and provenance be assessed?",
        "How would the solution connect to SharePoint, spreadsheets, metering files and project folders without a large platform replacement?",
        "Which outputs require engineer approval, and how are uncertainty, sources and exceptions displayed?",
        "What would a 6-10 week pilot include and exclude? Who owns it?",
        "Which baseline, quality, time, adoption, risk and cost measures determine success?",
        "What are the main privacy, cybersecurity, regulatory and professional-liability risks?",
        "What would make you stop, redesign or not scale the pilot?",
    ]:
        story.append(bullet(text, s))
    story += [P("Closing script", s["h2"]),
              P("I am looking for a practical first use case, not a large transformation programme. The pilot should preserve engineering judgement, show its evidence, protect client information and prove measurable improvement before we scale. Please summarise the problem you believe we should address, your proposed test and the decisions or data you still need from us.", s["quote"])]
    story += [P("What a strong consultant answer should contain", s["h2"])]
    strong_rows = [
        ["Element", "Evidence of quality"],
        ["Problem framing", "A defined user, workflow, pain point, baseline and business owner."],
        ["Options", "AI compared honestly with process change and conventional automation."],
        ["Architecture", "Minimum viable integration, data lineage, permissions and human review."],
        ["Pilot", "Narrow scope, representative cases, acceptance thresholds and rollback path."],
        ["Value", "Time, quality, rework and adoption measures connected to cost or client value."],
        ["Governance", "Security, privacy, regulatory screening, monitoring and named accountability."],
    ]
    story += [section_table(strong_rows, [42 * mm, 121 * mm], s), PageBreak()]

    story += [P("Part 5 | Confidential Preparation", s["h1"]),
              P("Energy Client (Cat Role) | PRIVATE - do not share before the partner interview", s["subtitle"])]
    story += [callout("CONFIDENTIAL", "This page contains the hidden need, internal estimates and preferred solution hypothesis. It is preparation material, not access-controlled content. Remove it before sharing the PDF with the partner if the exercise requires information to be revealed only through questioning.", s, private=True)]
    story += [P("Hidden need", s["h2"]),
              P("Reduce the time and inconsistency involved in turning fragmented client energy and grid-connection files into an auditable first opportunity brief. The underlying problem is not simply document search. It combines intake, extraction, reconciliation, missing-information detection, provenance and a controlled engineering handoff.", s["body"])]
    story += [P("Directional internal figures", s["h2"])]
    private_rows = [
        ["Measure", "Role-play estimate"],
        ["Assessment volume", "18-25 early assessments per quarter"],
        ["Input volume", "12-30 mixed files per prospect"],
        ["Lead time", "10-15 working days to the first client-ready brief"],
        ["Engineering effort", "About 25-35% spent collecting, cleaning, reconciling and checking inputs"],
        ["Clarification and revision", "Usually 3-4 cycles before the brief is stable"],
    ]
    story += [section_table(private_rows, [54 * mm, 109 * mm], compact)]
    story += [P("Reveal only when the question earns it", s["h2"])]
    reveal_rows = [
        ["Consultant question", "Answer to reveal"],
        ["How often does this happen?", "We handle roughly 18-25 early assessments each quarter, although complexity varies."],
        ["How long does the current process take?", "Typically 10-15 working days to a client-ready first brief."],
        ["Where is effort lost?", "A directional estimate is 25-35% of engineering effort on collecting, cleaning, reconciling and checking inputs."],
        ["How much rework occurs?", "We often go through three or four clarification or revision cycles."],
        ["What cannot be automated?", "A qualified engineer must approve technical findings, assumptions and savings claims."],
        ["What would success look like?", "A shorter lead time and fewer clarification cycles, with equal or better evidence quality and no unacceptable security or technical errors."],
    ]
    story += [section_table(reveal_rows, [55 * mm, 108 * mm], compact)]
    story += [P("Private solution hypothesis", s["h2"]),
              P("A likely first pilot is an AI-assisted intake and triage workflow: classify uploaded files, extract agreed fields, flag missing or conflicting evidence, link each statement to its source, and draft a structured first brief for engineer review. This is a hypothesis to test after discovery, not a solution to announce at the start.", s["body"])]
    story += [P("Pilot guardrails", s["h2"])]
    for text in [
        "Use a bounded set of historical projects with client data appropriately authorised, minimised or anonymised.",
        "Do not allow autonomous technical recommendations, grid applications or client-facing savings claims.",
        "Require source citations and engineer approval for every material conclusion.",
        "Measure time, completeness, factual accuracy, unsupported statements, rework, user adoption and operating cost.",
        "Stop or redesign if critical evidence is missed, provenance is unreliable, security requirements are not met, or users spend more time checking than they save.",
    ]:
        story.append(bullet(text, s))
    story += [PageBreak()]

    story += [P("Part 6 | Evidence and References", s["h1"]),
              P("Official and primary sources used for sector framing", s["subtitle"])]
    story += [P("Evidence note", s["h2"]),
              P("This report uses current official statistics and primary organisational sources where possible. Company case-study results are identified as company-reported and should not be treated as universally transferable. The i@work scenario and its internal figures are learning assumptions created for the course role-play, not audited claims about company performance.", s["body"])]
    for idx, (name, url) in enumerate(SOURCES, 1):
        story.append(P(f'{idx}. <link href="{url}" color="#1565C0">{escape(name)}</link><br/><font size="6">{escape(url)}</font>', s["source"]))
    story += [Spacer(1, 8 * mm), callout("Practical principle", "Start with a costly or risky decision, establish the baseline, compare AI with simpler alternatives, test a narrow workflow, and scale only when value and control are demonstrated together.", s)]
    doc.build(story)


def source_list_html():
    return "\n".join(
        f'<li><a href="{escape(url)}" target="_blank" rel="noopener noreferrer">{escape(name)}</a></li>'
        for name, url in SOURCES
    )


def build_html():
    HTML_DIR.mkdir(parents=True, exist_ok=True)
    html = r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="SilverTrust dual-role AI consulting project report">
<title>SilverTrust Dual-Role Interactive Report</title>
<style>
:root{--navy:#0B2545;--blue:#1565C0;--mid:#2E74B5;--pale:#EAF3FB;--light:#F4F8FC;--ink:#172B3A;--muted:#50667A;--white:#fff;--amber:#FFF4D6;--amber-border:#D59B15;--shadow:0 12px 34px rgba(11,37,69,.12)}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;font-family:Inter,Segoe UI,Arial,sans-serif;color:var(--ink);background:linear-gradient(180deg,#eaf3fb 0,#f8fbfe 430px,#f4f8fc 100%);line-height:1.55}
a{color:var(--blue)}a:focus-visible,button:focus-visible,input:focus-visible,summary:focus-visible{outline:3px solid #77b9f2;outline-offset:3px}
.progress{height:5px;background:var(--blue);position:fixed;top:0;left:0;width:0;z-index:100;transition:width .1s linear}
header{background:radial-gradient(circle at 90% 10%,#2e74b5 0,transparent 36%),linear-gradient(135deg,var(--navy),#123f70);color:white;padding:56px 24px 46px}
.wrap{max-width:1180px;margin:auto}.eyebrow{text-transform:uppercase;letter-spacing:.14em;font-weight:800;font-size:.76rem;color:#bcdcff}.hero h1{font-size:clamp(2rem,5vw,4.2rem);line-height:1.04;margin:.35rem 0 1rem;max-width:900px}.hero p{max-width:770px;color:#dbeeff;font-size:1.08rem}.role-row{display:flex;gap:12px;flex-wrap:wrap;margin-top:24px}.badge{display:inline-flex;align-items:center;border:1px solid rgba(255,255,255,.35);background:rgba(255,255,255,.12);padding:10px 14px;border-radius:999px;font-weight:750;backdrop-filter:blur(6px)}
.toolbar{position:sticky;top:5px;z-index:90;background:rgba(255,255,255,.94);backdrop-filter:blur(12px);border-bottom:1px solid #c9dceb;box-shadow:0 6px 18px rgba(11,37,69,.08)}.tools{display:flex;align-items:center;gap:8px;flex-wrap:wrap;padding:10px 24px}.tools button,.tools a.btn{border:0;text-decoration:none;border-radius:9px;padding:9px 12px;font:inherit;font-weight:700;cursor:pointer;background:var(--pale);color:var(--navy)}.tools button:hover,.tools a.btn:hover{background:#cfe6f8}.tools button.active{background:var(--blue);color:white}.tools input{margin-left:auto;min-width:210px;border:1px solid #aac8df;border-radius:9px;padding:9px 12px;font:inherit}
.layout{max-width:1180px;margin:28px auto 70px;padding:0 24px;display:grid;grid-template-columns:250px 1fr;gap:26px}.side{position:sticky;top:78px;align-self:start;background:white;border:1px solid #d8e6f1;border-radius:14px;padding:16px;box-shadow:var(--shadow)}.side strong{display:block;color:var(--navy);margin-bottom:8px}.side a{display:block;text-decoration:none;color:var(--muted);padding:7px 8px;border-radius:7px}.side a:hover{background:var(--pale);color:var(--navy)}main{min-width:0}
.section{background:white;border:1px solid #d8e6f1;border-radius:18px;padding:clamp(20px,4vw,38px);margin-bottom:22px;box-shadow:var(--shadow);scroll-margin-top:90px}.section h2{font-size:clamp(1.55rem,3vw,2.3rem);line-height:1.18;color:var(--navy);margin:0 0 8px}.kicker{color:var(--blue);font-weight:800;text-transform:uppercase;letter-spacing:.08em;font-size:.77rem}.lead{font-size:1.05rem;color:var(--muted);max-width:820px}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}.card{background:var(--light);border:1px solid #d7e6f1;border-radius:13px;padding:16px}.card h3{color:var(--navy);margin:.1rem 0 .45rem;font-size:1.03rem}.callout{background:var(--pale);border:1px solid #b9d8ef;border-left:6px solid var(--blue);border-radius:10px;padding:16px;margin:18px 0}.private{background:#fffaf0;border-color:#f0d37e}.private .callout{background:var(--amber);border-color:#e6bf50;border-left-color:var(--amber-border)}.private-label{display:inline-block;background:#8a5a00;color:white;border-radius:999px;padding:5px 9px;font-size:.73rem;font-weight:850;letter-spacing:.05em}.warning{color:#704b00;font-weight:700}
table{width:100%;border-collapse:separate;border-spacing:0;margin:14px 0;border:1px solid #cbddeb;border-radius:11px;overflow:hidden}th,td{text-align:left;vertical-align:top;padding:12px;border-bottom:1px solid #dbe7f0}th{background:var(--pale);color:var(--navy)}tr:last-child td{border-bottom:0}tbody tr:nth-child(even){background:#f8fbfe}
details{border:1px solid #d4e4ef;border-radius:11px;margin:10px 0;background:#fbfdff}summary{cursor:pointer;padding:13px 15px;font-weight:800;color:var(--navy)}details>div{padding:0 15px 15px}.script{font-size:1.05rem;color:var(--navy);font-style:italic;border-left:4px solid var(--mid);padding:10px 16px;background:var(--pale);border-radius:0 9px 9px 0}.button-row{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}.mini{border:0;border-radius:8px;padding:8px 11px;background:var(--blue);color:white;font-weight:750;cursor:pointer}.mini.secondary{background:var(--pale);color:var(--navy)}
.interview{background:#eef6fc;border:1px solid #bfd9ec;border-radius:14px;padding:18px}.question-no{font-size:.8rem;color:var(--blue);font-weight:850;text-transform:uppercase;letter-spacing:.08em}.question-text{font-size:1.18rem;font-weight:800;color:var(--navy);min-height:58px}.answer-hint{color:var(--muted);min-height:54px}.hidden{display:none!important}.dim{display:none}.search-miss{display:none!important}.sources li{margin:8px 0}.meta{color:var(--muted);font-size:.9rem}.footer{text-align:center;color:var(--muted);padding:24px}.status{font-size:.86rem;color:var(--muted);min-height:1.3em}
@media(max-width:850px){.layout{grid-template-columns:1fr}.side{position:static}.grid{grid-template-columns:1fr}.tools input{order:3;width:100%;margin-left:0}.hero h1{font-size:2.5rem}}
@media print{body{background:white}.progress,.toolbar,.side,.button-row,.status{display:none!important}.layout{display:block;max-width:none;margin:0;padding:0}.section{box-shadow:none;border:0;border-radius:0;break-inside:avoid;padding:18mm 15mm;margin:0}.section+.section{break-before:page}a{color:inherit;text-decoration:none}header{padding:20mm 15mm;background:var(--navy)!important;-webkit-print-color-adjust:exact;print-color-adjust:exact}.card,th,.callout{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
</style>
</head>
<body>
<div class="progress" id="progress"></div>
<header><div class="wrap hero"><div class="eyebrow">SilverTrust | AI Consulting and Integration</div><h1>Dual-Role Project Report</h1><p>Complete preparation for an e-commerce consulting interview and an energy-engineering client role-play, including sector evidence, discovery questions, scenarios, scripts and a confidential answer bank.</p><div class="role-row"><span class="badge">E-commerce Consultant (Sheep Role)</span><span class="badge">Energy Client (Cat Role)</span></div></div></header>
<div class="toolbar"><div class="wrap tools" role="toolbar" aria-label="Report controls">
<button class="active" data-filter="all">Show all</button><button data-filter="sheep">Sheep role</button><button data-filter="cat">Cat role</button>
<button id="safeMode">Show private preparation</button><button id="expandAll">Expand sections</button><button onclick="window.print()">Print / Save PDF</button>
<input id="search" type="search" placeholder="Search this report" aria-label="Search report"><span class="status" id="status" aria-live="polite"></span>
</div></div>
<div class="layout"><nav class="side" aria-label="Report navigation"><strong>Contents</strong><a href="#overview">Overview</a><a href="#research">E-commerce research</a><a href="#questionnaire">Questionnaire</a><a href="#interview">Interview mode</a><a href="#cat-brief">Energy client brief</a><a href="#scripts">Cat role scripts</a><a href="#private">Confidential preparation</a><a href="#sources">Sources</a></nav>
<main>
<section class="section" id="overview" data-role="all"><div class="kicker">Project map</div><h2>Two roles, one evidence-based consulting process</h2><p class="lead">The Sheep Role investigates an e-commerce client's real need before proposing technology. The Cat Role presents a realistic energy-engineering challenge while keeping the hidden diagnosis private until the partner's questions earn the detail.</p>
<div class="grid"><article class="card"><h3>E-commerce Consultant (Sheep Role)</h3><p>Research the sector, run discovery, establish a baseline, compare AI with simpler alternatives and design a measurable pilot.</p></article><article class="card"><h3>Energy Client (Cat Role)</h3><p>Describe the company and workflow honestly, reveal details progressively, protect engineering accountability and challenge unsupported recommendations.</p></article></div>
<table><thead><tr><th>Date</th><th>Activity</th></tr></thead><tbody><tr><td>27 and 29 Aug, morning</td><td>Research and sector framing</td></tr><tr><td>29 Aug, afternoon</td><td>Paired interviews</td></tr><tr><td>1-2 Sep</td><td>Analysis and deliverables</td></tr><tr><td>5 Sep, afternoon</td><td>Presentations</td></tr></tbody></table></section>

<section class="section role-sheep" id="research" data-role="sheep"><div class="kicker">Formal core, page 1</div><h2>E-commerce sector research</h2><p class="lead">E-commerce includes orders for goods or services placed through computer networks and now spans direct-to-consumer stores, marketplaces, B2B portals, subscriptions, social commerce and omnichannel retail.</p>
<div class="callout"><strong>Sector signal.</strong> Eurostat reports that 78% of EU internet users bought online in 2025, 24% of enterprises used e-sales, and 35% of recent online shoppers reported a problem. This makes fulfilment, returns, service and trustworthy data as important as acquisition.</div>
<div class="grid"><article class="card"><h3>Conversational commerce</h3><p>Natural-language assistants can support discovery and service, but require grounded catalog, policy and availability data plus reliable escalation.</p></article><article class="card"><h3>Personalisation</h3><p>Recommendations and offers should be consent-aware, evaluated against a control and monitored for relevance and unintended exclusion.</p></article><article class="card"><h3>Predictive operations</h3><p>Forecasting can improve inventory, pricing and returns decisions when there is a clear operating action linked to the prediction.</p></article><article class="card"><h3>Visual and multimodal search</h3><p>Images, text and product attributes become one search surface, increasing the value of strong taxonomy and product metadata.</p></article><article class="card"><h3>Agentic commerce</h3><p>AI agents may discover products and prepare transactions, creating a need for structured data, permission boundaries and human confirmation.</p></article><article class="card"><h3>Trust and accessibility</h3><p>Privacy, fairness, cybersecurity, transparency and accessible journeys are design requirements, not post-launch paperwork.</p></article></div>
<details open><summary>What the AI consultant contributes</summary><div><ul><li>Frames the business problem and baseline before selecting technology.</li><li>Assesses catalog, customer, order, inventory and service data readiness.</li><li>Compares AI with workflow redesign, rules and conventional automation.</li><li>Designs a bounded pilot with human oversight, evaluation and stop criteria.</li><li>Integrates with current systems and monitors value, quality, risk and cost.</li></ul></div></details>
<details><summary>Case study: Zalando</summary><div><p>Zalando enhanced its assistant for multi-turn, natural-language requests and customer context. The company later reported that size recommendations avoided more than 8% of size-related returns in 2025. The transferable lesson is to connect AI to reliable data, a defined customer decision and a measurable outcome. The result is company-reported and context-specific.</p></div></details></section>

<section class="section role-sheep" id="questionnaire" data-role="sheep"><div class="kicker">Formal core, page 2</div><h2>E-commerce discovery questionnaire</h2><p class="lead">Use the questions conversationally. Ask for one recent example, quantify the baseline where possible and summarise what you heard before moving toward a solution.</p>
<details open><summary>1. Business outcome and urgency</summary><div><ul><li>What triggered this discussion now?</li><li>Which customer or operating result matters most?</li><li>How is the problem measured today, and what target would be meaningful?</li><li>Who owns the outcome and budget?</li></ul></div></details>
<details><summary>2. Customer journey</summary><div><ul><li>Where do customers abandon, complain or require staff help?</li><li>Can you walk me through one recent customer example?</li><li>Which customer groups, channels, regions or products are most affected?</li></ul></div></details>
<details><summary>3. Operations and decisions</summary><div><ul><li>Where do teams re-enter data or make repetitive decisions?</li><li>Which errors, delays or exceptions create the most cost?</li><li>Which decisions are rules-based and which require judgement?</li></ul></div></details>
<details><summary>4. Data readiness</summary><div><ul><li>Which catalog, customer, order, inventory and service data exist?</li><li>Who owns each dataset and how complete, current and accurate is it?</li><li>What consent, retention or usage restrictions apply?</li></ul></div></details>
<details><summary>5. Technology and integration</summary><div><ul><li>Which commerce, CRM, service, analytics and integration tools are in use?</li><li>Which APIs or event streams are available?</li><li>What cannot be replaced or changed during a first pilot?</li></ul></div></details>
<details><summary>6. Risk, pilot and adoption</summary><div><ul><li>What must always receive human review or approval?</li><li>Which errors would be unacceptable?</li><li>What narrow workflow could be tested in 6-10 weeks?</li><li>Whose work changes, and what support will users need?</li><li>What results would justify scaling, stopping or redesigning?</li></ul></div></details>
<div class="callout"><strong>Closing summary:</strong> My working understanding is that the priority is [problem] for [users], measured by [baseline]. The main constraints are [constraints]. I will validate the evidence, compare suitable AI and non-AI options, and propose a small pilot with success and stop criteria. What have I misunderstood or missed?</div></section>

<section class="section role-sheep" id="interview" data-role="sheep"><div class="kicker">Practice tool</div><h2>Interactive interview mode</h2><p>Use one question at a time. The hint describes what a strong listener should notice.</p><div class="interview"><div class="question-no" id="qNo"></div><div class="question-text" id="qText"></div><div class="answer-hint" id="qHint"></div><div class="button-row"><button class="mini secondary" id="prevQ">Previous</button><button class="mini" id="nextQ">Next question</button></div></div>
<h3>Listening scenarios</h3><table><thead><tr><th>Client signal</th><th>Consultant response</th></tr></thead><tbody><tr><td>We need a chatbot because competitors have one.</td><td>Ask which customer task is failing, how often, and what improved performance means.</td></tr><tr><td>Our data is everywhere, but AI can clean it.</td><td>Map the minimum data, owners, quality problems and remediation effort first.</td></tr><tr><td>We want full automation.</td><td>Identify consequences, exceptions and points where a person must review or approve.</td></tr><tr><td>We cannot share customer data.</td><td>Explore minimisation, pseudonymisation, access controls, retention and a lower-risk proof dataset.</td></tr></tbody></table></section>

<section class="section role-cat" id="cat-brief" data-role="cat"><div class="kicker">Partner-safe material</div><h2>Energy Client acting brief</h2><p class="lead">You are the Head of Industrial Energy Solutions at i@work, a Germany-based firm working in energy efficiency, electrification, renewable energy, storage, demand flexibility and grid connection.</p>
<div class="callout"><strong>Your position.</strong> You are open to AI, but you do not want a fashionable tool searching for a problem. You want practical advice that respects safety, confidentiality, cybersecurity and engineering accountability.</div>
<h3>Opening script</h3><p class="script" id="openingScript">We are considering how AI and digital transformation could improve our energy-project and grid-connection work, but I do not want to start with a fashionable tool and then search for a problem. Our teams receive many different files from industrial clients, and the early assessment phase can be slow and inconsistent. I would like your help identifying where AI could create measurable value, what data and controls we would need, and what a safe first pilot might look like.</p><div class="button-row"><button class="mini" data-copy="openingScript">Copy opening script</button></div>
<details open><summary>Recent project scenario</summary><div><p>A food-processing facility is considering process electrification, rooftop solar PV, a battery energy-storage system, greater grid capacity and demand response. Inputs include bills, 15-minute load data, equipment lists, production schedules, single-line diagrams, earlier reports, grid-operator correspondence, roof data and spreadsheets. The team must reconcile the evidence, identify missing information and prepare an initial opportunity brief.</p></div></details>
<details><summary>Current workflow and systems</summary><div><p>A project lead gathers files, engineers inspect them, questions return to the client, and findings are assembled in spreadsheets and a presentation or report. Systems include email, SharePoint, spreadsheets, PDF and CAD files, metering exports, project folders, grid-operator portals and specialist engineering tools.</p></div></details>
<details><summary>Non-negotiables</summary><div><ul><li>Qualified engineers approve technical findings, assumptions and savings claims.</li><li>Source evidence must be traceable.</li><li>Client information needs appropriate confidentiality and cybersecurity controls.</li><li>The first step should be bounded and compatible with current systems.</li></ul></div></details>
<details><summary>How to behave</summary><div><ul><li>Answer the question asked and offer one concrete example.</li><li>Reveal operational details progressively.</li><li>Distinguish estimates from audited facts.</li><li>Challenge recommendations that lack a workflow, baseline, owner or control.</li><li>Remain open to AI, standard automation or process redesign.</li></ul></div></details></section>

<section class="section role-cat" id="scripts" data-role="cat"><div class="kicker">Interview rehearsal</div><h2>Cat Role challenge scripts</h2>
<table><thead><tr><th>If the consultant says</th><th>Your response</th></tr></thead><tbody><tr><td>You need a chatbot.</td><td>Which exact workflow would it improve, who would use it, and which metric should change?</td></tr><tr><td>A digital twin will solve this.</td><td>What real-time data and asset models would that require? Which decision would it improve in the first pilot?</td></tr><tr><td>Automate the assessment end to end.</td><td>Our engineers remain accountable. Where would human review occur, and how would evidence and uncertainty be shown?</td></tr><tr><td>Replace the current platform.</td><td>Can value be tested within our current systems and a bounded dataset?</td></tr><tr><td>The model is highly accurate.</td><td>Accurate on which representative test set, against what baseline, and how does it perform with missing or conflicting data?</td></tr></tbody></table>
<details open><summary>Questions to ask the consultant</summary><div><ol><li>Which business problem would you prioritise first, and what evidence supports it?</li><li>Why does this require AI rather than workflow redesign, rules or automation?</li><li>What minimum data is needed, and how will quality, permission and provenance be assessed?</li><li>How will the solution connect to our current systems?</li><li>Which outputs require engineer approval?</li><li>What would a 6-10 week pilot include and exclude?</li><li>Which measures determine success?</li><li>What are the major security, privacy, regulatory and liability risks?</li><li>What would make you stop or redesign?</li></ol></div></details>
<h3>Closing script</h3><p class="script" id="closingScript">I am looking for a practical first use case, not a large transformation programme. The pilot should preserve engineering judgement, show its evidence, protect client information and prove measurable improvement before we scale. Please summarise the problem you believe we should address, your proposed test and the decisions or data you still need from us.</p><div class="button-row"><button class="mini" data-copy="closingScript">Copy closing script</button></div></section>

<section class="section role-cat private hidden" id="private" data-role="cat"><span class="private-label">CONFIDENTIAL PREPARATION</span><h2>Hidden need and progressive answer bank</h2><p class="warning">This section is hidden in partner-safe mode, but hiding content in an HTML file is not real access control. Create a separate shareable copy if confidentiality matters.</p>
<div class="callout"><strong>Hidden need.</strong> Reduce the time and inconsistency involved in turning fragmented client energy and grid-connection files into an auditable first opportunity brief.</div>
<table><thead><tr><th>Measure</th><th>Role-play estimate</th></tr></thead><tbody><tr><td>Assessment volume</td><td>18-25 early assessments per quarter</td></tr><tr><td>Input volume</td><td>12-30 mixed files per prospect</td></tr><tr><td>Lead time</td><td>10-15 working days to the first client-ready brief</td></tr><tr><td>Engineering effort</td><td>About 25-35% on collecting, cleaning, reconciling and checking inputs</td></tr><tr><td>Clarification and revision</td><td>Usually 3-4 cycles</td></tr></tbody></table>
<details open><summary>Answers to reveal only when earned</summary><div><ul><li><strong>How often?</strong> Roughly 18-25 early assessments each quarter, with varied complexity.</li><li><strong>How long?</strong> Typically 10-15 working days to a first client-ready brief.</li><li><strong>Where is effort lost?</strong> A directional 25-35% of engineering effort goes to collecting, cleaning, reconciling and checking inputs.</li><li><strong>How much rework?</strong> Often three or four clarification or revision cycles.</li><li><strong>What cannot be automated?</strong> Engineer approval of technical findings, assumptions and savings claims.</li></ul></div></details>
<details><summary>Private solution hypothesis</summary><div><p>Test an AI-assisted intake and triage workflow that classifies files, extracts agreed fields, flags missing or conflicting evidence, links statements to their sources and drafts a structured first brief for engineer review. Treat this as a hypothesis after discovery, not an opening recommendation.</p></div></details>
<details><summary>Pilot guardrails and stop conditions</summary><div><ul><li>Use appropriately authorised, minimised or anonymised historical projects.</li><li>No autonomous technical recommendations, grid applications or client-facing savings claims.</li><li>Require source citations and engineer approval for material conclusions.</li><li>Measure time, completeness, factual accuracy, unsupported claims, rework, adoption and cost.</li><li>Stop or redesign if critical evidence is missed, provenance fails, security is inadequate or review effort exceeds the benefit.</li></ul></div></details></section>

<section class="section" id="sources" data-role="all"><div class="kicker">Evidence</div><h2>Official and primary sources</h2><p>i@work is used as the client company for this course role-play. The scenario and internal figures are learning assumptions, not audited claims about company performance. Zalando results are company-reported and should not be assumed to transfer to another organisation.</p><ol class="sources">__SOURCES__</ol></section>
</main></div><div class="footer">Prepared by Walid Barakat | 27 August 2026 | SilverTrust project</div>
<script>
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const privateSection=$('#private'), safeBtn=$('#safeMode'), status=$('#status'); let safe=true;
function setSafeMode(){safe=!safe;privateSection.classList.toggle('hidden',safe);safeBtn.textContent=safe?'Show private preparation':'Partner-safe mode';safeBtn.classList.toggle('active',!safe);status.textContent=safe?'Partner-safe mode is on':'Private preparation is visible';}
safeBtn.addEventListener('click',setSafeMode);
$$('[data-filter]').forEach(btn=>btn.addEventListener('click',()=>{$$('[data-filter]').forEach(b=>b.classList.remove('active'));btn.classList.add('active');const f=btn.dataset.filter;$$('.section').forEach(s=>{const r=s.dataset.role;s.classList.toggle('dim',f!=='all'&&r!=='all'&&r!==f)});status.textContent=f==='all'?'Showing the complete report':`Showing ${f} role sections`;}));
let expanded=false;$('#expandAll').addEventListener('click',e=>{expanded=!expanded;$$('details').forEach(d=>d.open=expanded);e.target.textContent=expanded?'Collapse sections':'Expand sections';});
$$('[data-copy]').forEach(b=>b.addEventListener('click',async()=>{const t=$('#'+b.dataset.copy).innerText;try{await navigator.clipboard.writeText(t);status.textContent='Script copied to clipboard';}catch{status.textContent='Copy unavailable. Select the script manually.';}}));
const questions=[['What triggered this discussion now?','Listen for urgency, sponsor and a business event.'],['Which customer or operating result matters most?','Seek one measurable outcome, not a general wish.'],['Can you walk me through one recent example?','Anchor claims in a real journey, workflow or exception.'],['How is the problem measured today?','Establish a baseline, data source and owner.'],['Where do staff re-enter data or make repetitive decisions?','Identify time, queue, error and handoff costs.'],['Which data is required, and who owns it?','Check access, quality, consent, retention and freshness.'],['Which systems cannot change during a pilot?','Expose integration and operating constraints.'],['What must always receive human approval?','Clarify consequence, accountability and escalation.'],['What would a 6-10 week test include and exclude?','Force a bounded scope and representative sample.'],['What would make us stop or redesign?','Define failure thresholds before launch.']];let qi=0;
function showQ(){ $('#qNo').textContent=`Question ${qi+1} of ${questions.length}`;$('#qText').textContent=questions[qi][0];$('#qHint').textContent=questions[qi][1]; }showQ();
$('#nextQ').addEventListener('click',()=>{qi=(qi+1)%questions.length;showQ()});$('#prevQ').addEventListener('click',()=>{qi=(qi-1+questions.length)%questions.length;showQ()});
$('#search').addEventListener('input',e=>{const q=e.target.value.trim().toLowerCase();let n=0;$$('.section').forEach(s=>{const hit=!q||s.innerText.toLowerCase().includes(q);s.classList.toggle('search-miss',!hit);if(hit)n++});status.textContent=q?`${n} section${n===1?'':'s'} matched`:'';});
window.addEventListener('scroll',()=>{const d=document.documentElement;const pct=100*d.scrollTop/(d.scrollHeight-d.clientHeight);$('#progress').style.width=`${pct}%`;},{passive:true});
</script></body></html>'''
    html = html.replace("__SOURCES__", source_list_html())
    HTML_PATH.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    build_pdf()
    build_html()
    print(PDF_PATH)
    print(HTML_PATH)
