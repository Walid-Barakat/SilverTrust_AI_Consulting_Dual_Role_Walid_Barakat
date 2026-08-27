from pathlib import Path

from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path('/workspace/scratch/8c1317fb6b15')
OUT = ROOT / 'output' / 'documents' / 'Ecommerce_Sector_Research_and_Client_Questionnaire_2_Page_Walid_Barakat.docx'
OUT.parent.mkdir(parents=True, exist_ok=True)

# Standard business brief preset
WIDTH = 9360
NAVY = '0B2545'
BLUE = '2E74B5'
DARK_BLUE = '1F4D78'
INK = '172B4D'
MUTED = '667085'
LIGHT = 'F2F4F7'
PALE_BLUE = 'EAF3FB'
PALE_GREEN = 'EAF7F1'
GREEN = '176B4D'
PALE_GOLD = 'FFF7E6'
GOLD = '7A5A00'
WHITE = 'FFFFFF'


def font(run, size=11, color=INK, bold=False, italic=False):
    run.font.name = 'Calibri'
    run._element.get_or_add_rPr().rFonts.set(qn('w:ascii'), 'Calibri')
    run._element.get_or_add_rPr().rFonts.set(qn('w:hAnsi'), 'Calibri')
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor.from_string(color)
    run.bold = bold
    run.italic = italic


def shade(cell, fill):
    pr = cell._tc.get_or_add_tcPr()
    node = pr.find(qn('w:shd'))
    if node is None:
        node = OxmlElement('w:shd')
        pr.append(node)
    node.set(qn('w:fill'), fill)


def set_cell_margins(cell, top=80, start=120, bottom=80, end=120):
    pr = cell._tc.get_or_add_tcPr()
    margins = pr.first_child_found_in('w:tcMar')
    if margins is None:
        margins = OxmlElement('w:tcMar')
        pr.append(margins)
    for key, value in [('top', top), ('start', start), ('bottom', bottom), ('end', end)]:
        item = margins.find(qn(f'w:{key}'))
        if item is None:
            item = OxmlElement(f'w:{key}')
            margins.append(item)
        item.set(qn('w:w'), str(value))
        item.set(qn('w:type'), 'dxa')


def set_geometry(table, widths):
    table.autofit = False
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    pr = table._tbl.tblPr
    tbl_w = pr.first_child_found_in('w:tblW')
    if tbl_w is None:
        tbl_w = OxmlElement('w:tblW')
        pr.append(tbl_w)
    tbl_w.set(qn('w:w'), str(sum(widths)))
    tbl_w.set(qn('w:type'), 'dxa')
    tbl_ind = pr.first_child_found_in('w:tblInd')
    if tbl_ind is None:
        tbl_ind = OxmlElement('w:tblInd')
        pr.append(tbl_ind)
    tbl_ind.set(qn('w:w'), '120')
    tbl_ind.set(qn('w:type'), 'dxa')
    grid = table._tbl.tblGrid
    for child in list(grid):
        grid.remove(child)
    for value in widths:
        col = OxmlElement('w:gridCol')
        col.set(qn('w:w'), str(value))
        grid.append(col)
    for row in table.rows:
        row_pr = row._tr.get_or_add_trPr()
        row_pr.append(OxmlElement('w:cantSplit'))
        for idx, cell in enumerate(row.cells):
            value = widths[min(idx, len(widths) - 1)]
            tc_pr = cell._tc.get_or_add_tcPr()
            tc_w = tc_pr.first_child_found_in('w:tcW')
            if tc_w is None:
                tc_w = OxmlElement('w:tcW')
                tc_pr.append(tc_w)
            tc_w.set(qn('w:w'), str(value))
            tc_w.set(qn('w:type'), 'dxa')
            set_cell_margins(cell)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP


def repeat_header(row):
    pr = row._tr.get_or_add_trPr()
    node = OxmlElement('w:tblHeader')
    node.set(qn('w:val'), 'true')
    pr.append(node)


def add_page_field(paragraph):
    run = paragraph.add_run()
    begin = OxmlElement('w:fldChar')
    begin.set(qn('w:fldCharType'), 'begin')
    instr = OxmlElement('w:instrText')
    instr.set(qn('xml:space'), 'preserve')
    instr.text = ' PAGE '
    end = OxmlElement('w:fldChar')
    end.set(qn('w:fldCharType'), 'end')
    run._r.append(begin)
    run._r.append(instr)
    run._r.append(end)


def add_hyperlink(paragraph, text, url):
    rel_id = paragraph.part.relate_to(
        url,
        'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',
        is_external=True,
    )
    link = OxmlElement('w:hyperlink')
    link.set(qn('r:id'), rel_id)
    run = OxmlElement('w:r')
    pr = OxmlElement('w:rPr')
    fonts = OxmlElement('w:rFonts')
    fonts.set(qn('w:ascii'), 'Calibri')
    fonts.set(qn('w:hAnsi'), 'Calibri')
    pr.append(fonts)
    color = OxmlElement('w:color')
    color.set(qn('w:val'), BLUE)
    pr.append(color)
    underline = OxmlElement('w:u')
    underline.set(qn('w:val'), 'single')
    pr.append(underline)
    size = OxmlElement('w:sz')
    size.set(qn('w:val'), '16')
    pr.append(size)
    run.append(pr)
    text_node = OxmlElement('w:t')
    text_node.text = text
    run.append(text_node)
    link.append(run)
    paragraph._p.append(link)


def setup(doc):
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)
    section.header_distance = Inches(0.492)
    section.footer_distance = Inches(0.492)

    normal = doc.styles['Normal']
    normal.font.name = 'Calibri'
    normal._element.rPr.rFonts.set(qn('w:ascii'), 'Calibri')
    normal._element.rPr.rFonts.set(qn('w:hAnsi'), 'Calibri')
    normal.font.size = Pt(11)
    normal.font.color.rgb = RGBColor.from_string(INK)
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.10

    for name, size, color, before, after in [
        ('Heading 1', 16, BLUE, 16, 8),
        ('Heading 2', 13, BLUE, 12, 6),
        ('Heading 3', 12, DARK_BLUE, 8, 4),
    ]:
        style = doc.styles[name]
        style.font.name = 'Calibri'
        style._element.rPr.rFonts.set(qn('w:ascii'), 'Calibri')
        style._element.rPr.rFonts.set(qn('w:hAnsi'), 'Calibri')
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor.from_string(color)
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True

    header = section.header.paragraphs[0]
    font(header.add_run('SILVERTRUST | DUAL-ROLE SECTOR RESEARCH'), 8.2, MUTED, True)
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    font(footer.add_run('Walid Barakat | 27 August 2026 | Page '), 8.2, MUTED)
    add_page_field(footer)


def add_para(doc, text='', size=11, color=INK, bold=False, italic=False, after=6, align=None, line=1.10):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = line
    if align is not None:
        p.alignment = align
    font(p.add_run(text), size, color, bold, italic)
    return p


def add_rich(doc, label, text, size=10.2, after=4):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = 1.05
    font(p.add_run(label + ' '), size, NAVY, True)
    font(p.add_run(text), size, INK)
    return p


def add_table(doc, headers, rows, widths, size=8.3, fill=LIGHT):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = 'Table Grid'
    set_geometry(table, widths)
    repeat_header(table.rows[0])
    for idx, header in enumerate(headers):
        shade(table.rows[0].cells[idx], fill)
        p = table.rows[0].cells[idx].paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        font(p.add_run(header), size, NAVY, True)
    for row in rows:
        cells = table.add_row().cells
        for idx, value in enumerate(row):
            p = cells[idx].paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            font(p.add_run(str(value)), size, INK)
    set_geometry(table, widths)
    return table


def callout(doc, label, text, fill=PALE_BLUE, accent=BLUE, size=9.4):
    table = doc.add_table(rows=1, cols=1)
    table.style = 'Table Grid'
    set_geometry(table, [WIDTH])
    cell = table.cell(0, 0)
    shade(cell, fill)
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.05
    font(p.add_run(label + ': '), size, accent, True)
    font(p.add_run(text), size, NAVY)
    return table


def add_title(doc):
    p = add_para(doc, 'PRELIMINARY SECTOR RESEARCH', 8.8, GOLD, True, after=2)
    p.paragraph_format.space_before = Pt(0)
    add_para(doc, 'E-commerce and AI Consulting Opportunities', 21, NAVY, True, after=2, line=1.0)
    add_para(doc, 'SilverTrust pair-consulting project | E-commerce Consultant (Sheep Role) | Energy Client (Cat Role)', 9.4, MUTED, False, True, after=1)
    add_para(doc, 'Prepared and presented by Walid Barakat', 8.6, DARK_BLUE, True, False, after=4)


def page_one(doc):
    add_title(doc)
    doc.add_heading('E-commerce sector overview (Sheep Role)', level=2)
    add_rich(doc, 'Scope.', 'E-commerce covers orders for goods or services placed through websites, apps, marketplaces, electronic data interchange, and increasingly AI-assisted channels. It includes B2C retail, direct-to-consumer brands, B2B commerce, marketplaces, subscriptions, resale, and omnichannel businesses. Although the storefront is visible to the customer, the sector also depends on product data, payments, inventory, fulfilment, delivery, service, returns, and customer retention.')
    add_rich(doc, 'Market picture.', 'Online buying is now normal behaviour in Europe. Eurostat reports that 78% of EU internet users bought online in 2025 and that 24% of EU businesses conducted e-sales. The opportunity is therefore not simply to put more products online. Service quality still varies: 35% of recent online shoppers reported a problem, most commonly late delivery, a difficult website, or incorrect or damaged goods.')

    add_table(doc, ['Commercial focus', 'Typical evidence', 'Potential AI contribution'], [
        ('Discovery and conversion', 'Search exits, zero-result queries, abandonment', 'Semantic search, ranking, recommendations, guided shopping'),
        ('Catalog and marketing', 'Slow SKU launch, missing attributes, translation rework', 'Attribute extraction, draft content, image and taxonomy support'),
        ('Operations', 'Stockouts, excess stock, late delivery, manual exceptions', 'Forecasting, replenishment support, ETA and anomaly prediction'),
        ('Service and returns', 'Repeated contacts, long handling time, avoidable returns', 'Triage, grounded reply drafts, fit and return-reason intelligence'),
        ('Trust and control', 'Fraud, false declines, misleading claims, privacy risk', 'Anomaly detection, moderation, validation and human review'),
    ], [2050, 3350, 3960], 7.7)

    doc.add_heading('Current trends and the consultant role', level=2)
    add_rich(doc, 'Current direction.', 'The strongest developments are conversational and multimodal shopping, personalised ranking and fit guidance, merchant copilots, predictive inventory, returns prevention, fraud detection, and agentic commerce. In parallel, EU expectations around privacy, consumer transparency, accessibility, marketplace responsibility, and AI governance make controls part of the design rather than an afterthought.', 9.7, 3)
    add_rich(doc, 'Consulting contribution.', 'An AI Consulting and Integration consultant first identifies the business problem and baseline. The next steps are to map the workflow, find the source systems, test data readiness, compare AI and non-AI options, and design a narrow pilot. The useful deliverable is not a model alone; it is a changed workflow with clear ownership, human approval, measurable value, and a safe failure path.', 9.7, 4)

    callout(doc, 'Case study: Zalando', 'Zalando reports that its AI shopping assistant became more personalised by using customer preferences and history, while its Size & Fit AI avoided more than 8% of size-related returns. The lesson is practical: customer-facing AI becomes valuable when it is connected to trusted product and customer data and measured against a specific outcome. These results are company-reported and should not be treated as a guaranteed benchmark.', PALE_GREEN, GREEN, 8.8)

    doc.add_heading('References', level=3)
    sources = [
        ('Eurostat, Digitalisation in Europe 2026', 'https://ec.europa.eu/eurostat/web/interactive-publications/digitalisation-2026'),
        ('OECD, 2025 Definition of E-commerce', 'https://www.oecd.org/en/publications/the-2025-oecd-definition-of-e-commerce-and-guidelines-for-interpretation_2254f1de-en.html'),
        ('OECD, Local Retail, Global Trends', 'https://www.oecd.org/en/publications/local-retail-global-trends_55e2edec-en/full-report/overview_495627bd.html'),
        ('Zalando, 2025 AI Assistant and Results', 'https://corporate.zalando.com/en/investor-relations/zalando-full-year-2025-results'),
    ]
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    for idx, (label, url) in enumerate(sources):
        if idx:
            font(p.add_run(' | '), 8, MUTED)
        add_hyperlink(p, label, url)


def page_two(doc):
    doc.add_page_break()
    doc.add_heading('Dual-role interview preparation', level=1)
    add_para(doc, 'The Sheep Role investigates the e-commerce client without forcing a solution. The Cat Role presents an energy-engineering business that is interested in AI but uncertain about the correct starting point.', 9.3, MUTED, False, True, after=4, line=1.03)

    add_table(doc, ['Timing', '0-3', '3-8', '8-20', '20-30', '30-37', '37-42', '42-45'], [('Focus', 'Contract', 'Context', 'Workflow', 'Exception', 'Impact', 'Readiness', 'Playback')], [900, 1200, 1200, 1200, 1200, 1200, 1200, 1260], 7.2, PALE_BLUE)

    doc.add_heading('E-commerce Consultant (Sheep Role): core questions', level=2)
    questions = [
        ('Business', 'What does the business sell, to whom, and through which online channels?'),
        ('Goal', 'Which commercial or operational outcome matters most this quarter, and how is it measured?'),
        ('Recent work', 'Walk me through the most recent order, campaign, product launch, service case, or return.'),
        ('Workflow', 'Who acts and approves, which systems are used, and where does the work wait or repeat?'),
        ('Friction', 'Where did the work wait, repeat, require manual copying, or return for correction?'),
        ('Exception', 'Tell me about the last case where the normal method failed. How was it detected and recovered?'),
        ('Impact', 'How often does it happen and what does it change for customers, staff, revenue, margin, or risk?'),
        ('Readiness', 'What data is available, what has been tried, what must remain under human approval, and how will success be measured?'),
    ]
    add_table(doc, ['Theme', 'Question'], questions, [1500, 7860], 7.35)

    doc.add_heading('E-commerce listening scenarios', level=3)
    scenarios = [
        ('Service queue', 'Follow one recent case from intake to resolution.'),
        ('Returns and fit', 'Follow one return from request through refund and stock disposition.'),
        ('Catalog bottleneck', 'Choose one difficult SKU and reconstruct every handoff before publication.'),
    ]
    add_table(doc, ['Listening lens', 'Evidence-seeking probe'], scenarios, [2200, 7160], 7.25, PALE_GOLD)

    doc.add_heading('Energy Client (Cat Role): shareable client brief', level=2)
    add_rich(doc, 'Client context.', 'I represent i@work, a Germany-based firm working on industrial energy projects, electrification, renewable energy and storage development, demand flexibility, and grid-connection assessments.', 8.8, 2)
    callout(doc, 'Opening to the consultant', 'We are interested in AI, digital twins, forecasting, automated engineering analysis, and smarter grid planning, but I am not sure where we should begin. Some colleagues favour forecasting or grid analysis, while others believe that our project information and internal workflows should be improved first. I would like you to understand how our projects currently move from client information to engineering assessment and proposal, then advise us on the most practical AI or digital-transformation starting point.', PALE_BLUE, BLUE, 8.15)

    add_table(doc, ['What I need from the consultant', 'Boundary for the engagement'], [
        ('Identify the most defensible first use case and separate AI needs from normal automation or process improvement.', 'Do not assume that a chatbot, digital twin, forecasting model, or full platform replacement is automatically required.'),
        ('Assess our data, integration and organisational readiness, then define a small measurable pilot.', 'Qualified engineers retain approval of technical findings, grid assumptions, savings estimates and client recommendations.'),
        ('Explain value, risks, required evidence, implementation effort and stop conditions.', 'Protect client confidentiality, cybersecurity, evidence provenance and traceability.'),
    ], [4680, 4680], 7.15, PALE_GREEN)

    add_para(doc, 'Questions I will ask the consultant: What problem do you believe we should solve first? Which evidence supports it? What data and integrations are required? What should remain under engineering approval? What would the pilot include, exclude and measure?', 8.0, INK, False, False, after=2, line=1.0)
    callout(doc, 'Role-play tip', 'Sheep Role: listen, probe and diagnose before proposing. Cat Role: describe uncertainty, answer through real workflow examples, reveal evidence progressively, and do not disclose the hidden problem or preferred solution before the consultant playback.', PALE_GOLD, GOLD, 7.9)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    font(p.add_run('Energy references: '), 7.7, MUTED, True)
    add_hyperlink(p, 'IEA Energy and AI', 'https://www.iea.org/reports/energy-and-ai/executive-summary')
    font(p.add_run(' | '), 7.7, MUTED)
    add_hyperlink(p, 'European Commission AI.grids', 'https://energy.ec.europa.eu/topics/eus-energy-system/digitalisation-energy-system_en')
    font(p.add_run(' | '), 7.7, MUTED)
    add_hyperlink(p, 'CORDIS TwinEU', 'https://cordis.europa.eu/project/id/101136119')


def audit(doc):
    section = doc.sections[0]
    assert round(section.page_width / 914400, 2) == 8.5
    assert round(section.page_height / 914400, 2) == 11.0
    for attr in ['top_margin', 'bottom_margin', 'left_margin', 'right_margin']:
        assert round(getattr(section, attr) / 914400, 2) == 1.0
    assert doc.styles['Normal'].font.name == 'Calibri'
    assert doc.styles['Normal'].font.size.pt == 11
    for table in doc.tables:
        pr = table._tbl.tblPr
        width = pr.first_child_found_in('w:tblW')
        indent = pr.first_child_found_in('w:tblInd')
        assert int(width.get(qn('w:w'))) == WIDTH
        assert int(indent.get(qn('w:w'))) == 120


def build():
    doc = Document()
    setup(doc)
    doc.core_properties.title = 'E-commerce Sector Research and Client Questionnaire'
    doc.core_properties.subject = 'SilverTrust preliminary sector research'
    doc.core_properties.author = 'Walid Barakat'
    doc.core_properties.keywords = 'e-commerce, AI consulting, client discovery, questionnaire'
    page_one(doc)
    page_two(doc)
    audit(doc)
    doc.save(OUT)
    print(OUT)


if __name__ == '__main__':
    build()
