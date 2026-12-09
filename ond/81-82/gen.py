import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

os.makedirs("output", exist_ok=True)

plt.rcParams["svg.fonttype"] = "none"
plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial", "Helvetica"]


def draw_card(ax, x, y, w, h, title, body, accent="#0071E3", title_size=12, body_size=10.5):
    shadow = FancyBboxPatch(
        (x + 0.03, y - 0.04), w, h,
        boxstyle="round,pad=0.02,rounding_size=0.20",
        facecolor="#E5E5EA", edgecolor="none", alpha=0.55, zorder=1
    )
    ax.add_patch(shadow)
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.02,rounding_size=0.20",
        facecolor="#F5F5F7", edgecolor="#E5E5EA", linewidth=1.4, zorder=2
    )
    ax.add_patch(box)
    bar = FancyBboxPatch(
        (x + 0.16, y + h - 0.16), w - 0.32, 0.06,
        boxstyle="round,pad=0.0,rounding_size=0.03",
        facecolor=accent, edgecolor="none", zorder=3
    )
    ax.add_patch(bar)
    ax.text(
        x + w / 2, y + h - 0.42, title,
        ha="center", va="center", fontsize=title_size,
        fontweight="bold", color="#1D1D1F", zorder=4
    )
    ax.text(
        x + w / 2, y + (h - 0.58) / 2, body,
        ha="center", va="center", fontsize=body_size,
        color="#3A3A3C", linespacing=1.35, zorder=4
    )


def save_diagram(fig, name):
    png_path = os.path.join("output", f"{name}.png")
    svg_path = os.path.join("output", f"{name}.svg")
    fig.savefig(png_path, dpi=220, bbox_inches="tight", pad_inches=0.15)
    fig.savefig(svg_path, bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)
    return png_path


def make_schema_1():
    fig, ax = plt.subplots(figsize=(12.2, 3.8))
    ax.set_xlim(0, 12.2)
    ax.set_ylim(0, 3.8)
    ax.axis("off")

    ax.text(
        6.1, 3.50, "Алгоритм побудови варіаційного ряду в педагогічному дослідженні",
        ha="center", va="center", fontsize=14.5, fontweight="bold", color="#1D1D1F"
    )

    steps = [
        ("1. Первинні дані", "Необроблені результати\n(бали учнів за тест,\nчас роботи за ПК)", "#0071E3"),
        ("2. Ранжування", "Впорядкування значень\nвід найменшого x_min\nдо найбільшого x_max", "#6E30A8"),
        ("3. Підрахунок частот", "Визначення частоти n_i\nта відносної частки w_i\nкожного варіанта x_i", "#248A3D"),
        ("4. Зведена таблиця", "Дискретний або\nінтервальний ряд\nдля аналізу класу", "#C93400"),
    ]

    w, h = 2.65, 2.45
    gap = 0.36
    start_x = 0.26
    y = 0.38

    for idx, (title, body, col) in enumerate(steps):
        x = start_x + idx * (w + gap)
        draw_card(ax, x, y, w, h, title, body, accent=col, title_size=12.0, body_size=10.5)
        if idx < len(steps) - 1:
            ax.annotate(
                "", xy=(x + w + gap - 0.05, y + h / 2),
                xytext=(x + w + 0.05, y + h / 2),
                arrowprops=dict(arrowstyle="->", lw=2.0, color="#86868B"),
                zorder=5
            )

    return save_diagram(fig, "schema_1_variation_series")


def make_schema_2():
    fig, ax = plt.subplots(figsize=(12.0, 3.9))
    ax.set_xlim(0, 12.0)
    ax.set_ylim(0, 3.9)
    ax.axis("off")

    ax.text(
        6.0, 3.60, "Міри центральної тенденції: вибір показника для аналізу успішності",
        ha="center", va="center", fontsize=14.5, fontweight="bold", color="#1D1D1F"
    )

    cards = [
        (
            "Середнє арифметичне (X̄)",
            "Сума всіх балів, поділена\nна кількість учнів N.\nЧутливе до викидів\n(одного «2» чи «12»).",
            "#0071E3"
        ),
        (
            "Медіана (Me)",
            "Середнє значення у\nвпорядкованому ряді.\nДілить клас навпіл\n(50% нижче, 50% вище).",
            "#248A3D"
        ),
        (
            "Мода (Mo)",
            "Найчастіший результат\nу класі (пік частоти).\nПоказує найтиповіший\nрівень виконання.",
            "#C93400"
        ),
    ]

    w, h = 3.60, 2.60
    gap = 0.36
    start_x = 0.24
    y = 0.40

    for idx, (title, body, col) in enumerate(cards):
        x = start_x + idx * (w + gap)
        draw_card(ax, x, y, w, h, title, body, accent=col, title_size=12.5, body_size=11.0)

    return save_diagram(fig, "schema_2_central_tendency")


def make_schema_3():
    fig, ax = plt.subplots(figsize=(11.6, 4.2))
    ax.set_xlim(0, 11.6)
    ax.set_ylim(0, 4.2)
    ax.axis("off")

    ax.text(
        5.8, 3.90, "Показники варіації (розсіювання) результатів навчання",
        ha="center", va="center", fontsize=14.5, fontweight="bold", color="#1D1D1F"
    )

    cards = [
        (
            "Розмах варіації (R)",
            "R = x_max − x_min\nРізниця між найвищим\nта найнижчим балом.",
            "#0071E3"
        ),
        (
            "Дисперсія (D або σ²)",
            "Середній квадрат\nвідхилень балів учнів\nвід середнього X̄.",
            "#6E30A8"
        ),
        (
            "Середнє квадр. відхилення (σ)",
            "σ = √D (у балах)\nПоказує типовий розкид\nнавколо середнього X̄.",
            "#248A3D"
        ),
        (
            "Коефіцієнт варіації (V)",
            "V = (σ / X̄) · 100%\nV < 10% — слабка;\n10–20% — середня; >20% — сильна.",
            "#C4001D"
        ),
    ]

    w, h = 5.30, 1.50
    gap_x = 0.44
    positions = [
        (0.28, 2.02),
        (0.28 + w + gap_x, 2.02),
        (0.28, 0.22),
        (0.28 + w + gap_x, 0.22),
    ]

    for (x, y), (title, body, col) in zip(positions, cards):
        draw_card(ax, x, y, w, h, title, body, accent=col, title_size=12.8, body_size=11.0)

    return save_diagram(fig, "schema_3_dispersion")


def make_schema_4():
    fig, ax = plt.subplots(figsize=(12.2, 3.8))
    ax.set_xlim(0, 12.2)
    ax.set_ylim(0, 3.8)
    ax.axis("off")

    ax.text(
        6.1, 3.50, "Порівняння контрольного та експериментального класів",
        ha="center", va="center", fontsize=14.5, fontweight="bold", color="#1D1D1F"
    )

    cards = [
        (
            "Крок 1. Центральна тенденція",
            "Порівняти X̄ та Me до і після\nвпровадження ігрових тренажерів\nна уроках інформатики.",
            "#0071E3"
        ),
        (
            "Крок 2. Однорідність знань",
            "Обчислити σ та V.\nЗменшення V означає, що слабші\nучні підтягнулися до рівня класу.",
            "#248A3D"
        ),
        (
            "Крок 3. Педагогічний висновок",
            "Зростання X̄ при зниженні V\nпідтверджує ефективність\nметодики вчителя.",
            "#C93400"
        ),
    ]

    w, h = 3.60, 2.45
    gap = 0.42
    start_x = 0.28
    y = 0.38

    for idx, (title, body, col) in enumerate(cards):
        x = start_x + idx * (w + gap)
        draw_card(ax, x, y, w, h, title, body, accent=col, title_size=12.0, body_size=10.6)
        if idx < len(cards) - 1:
            ax.annotate(
                "", xy=(x + w + gap - 0.06, y + h / 2),
                xytext=(x + w + 0.06, y + h / 2),
                arrowprops=dict(arrowstyle="->", lw=2.0, color="#86868B"),
                zorder=5
            )

    return save_diagram(fig, "schema_4_pedagogical_interpretation")


DARK_BLUE = RGBColor(0x1F, 0x4E, 0x79)
MED_BLUE = RGBColor(0x2E, 0x75, 0xB6)
TEXT_DARK = RGBColor(0x1A, 0x1A, 0x1A)
CMD_RED = RGBColor(0xC0, 0x39, 0x2B)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)


def set_run_font(run, size=14, bold=False, italic=False, color=TEXT_DARK, font_name="Times New Roman"):
    run.font.name = font_name
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = color
    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), font_name)
    rFonts.set(qn("w:hAnsi"), font_name)
    rFonts.set(qn("w:cs"), font_name)


def add_body_p(doc, parts, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=5, left_indent=0.0):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(0)
    if left_indent:
        p.paragraph_format.left_indent = Cm(left_indent)

    if isinstance(parts, str):
        parts = [(parts, {})]

    for text, style in parts:
        run = p.add_run(text)
        set_run_font(
            run,
            size=style.get("size", 14),
            bold=style.get("bold", False),
            italic=style.get("italic", False),
            color=style.get("color", TEXT_DARK),
            font_name=style.get("font", "Times New Roman"),
        )
    return p


def add_section_heading(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    set_run_font(run, size=14, bold=True, color=DARK_BLUE)
    return p


def add_sub_heading(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    set_run_font(run, size=14, bold=True, color=MED_BLUE)
    return p


def add_list_item(doc, parts, style_name="List Number"):
    p = doc.add_paragraph(style=style_name)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.left_indent = Cm(1.0)

    if isinstance(parts, str):
        parts = [(parts, {})]

    for text, st in parts:
        run = p.add_run(text)
        set_run_font(
            run,
            size=st.get("size", 14),
            bold=st.get("bold", False),
            italic=st.get("italic", False),
            color=st.get("color", TEXT_DARK),
            font_name=st.get("font", "Times New Roman"),
        )
    return p


def add_numbered_paren(doc, idx, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.left_indent = Cm(1.0)
    r_num = p.add_run(f"{idx}) ")
    set_run_font(r_num, size=14, bold=True, color=DARK_BLUE)
    r_txt = p.add_run(text)
    set_run_font(r_txt, size=14, bold=False, color=TEXT_DARK)
    return p


def set_cell_shading(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill_hex)
    tcPr.append(shd)


def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def add_callout(doc, parts, fill_hex="EBF3FA", border_hex="1F4E79"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    cell = tbl.cell(0, 0)
    cell.width = Cm(16.5)

    set_cell_shading(cell, fill_hex)
    set_cell_margins(cell, top=120, bottom=120, left=180, right=160)

    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = OxmlElement("w:tcBorders")
    for side in ["top", "bottom", "right"]:
        b = OxmlElement(f"w:{side}")
        b.set(qn("w:val"), "none")
        tcBorders.append(b)
    left_b = OxmlElement("w:left")
    left_b.set(qn("w:val"), "single")
    left_b.set(qn("w:sz"), "28")
    left_b.set(qn("w:space"), "0")
    left_b.set(qn("w:color"), border_hex)
    tcBorders.append(left_b)
    tcPr.append(tcBorders)

    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(0)

    if isinstance(parts, str):
        parts = [(parts, {})]
    for text, st in parts:
        run = p.add_run(text)
        set_run_font(
            run,
            size=st.get("size", 14),
            bold=st.get("bold", False),
            italic=st.get("italic", False),
            color=st.get("color", TEXT_DARK),
            font_name=st.get("font", "Times New Roman"),
        )

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(4)


def add_styled_table(doc, headers, rows, col_widths_cm, cmd_cols=None):
    if cmd_cols is None:
        cmd_cols = set()
    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.style = "Table Grid"
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False

    hdr_row = tbl.rows[0]
    trPr = hdr_row._tr.get_or_add_trPr()
    tblHeader = OxmlElement("w:tblHeader")
    trPr.append(tblHeader)
    cantSplit = OxmlElement("w:cantSplit")
    trPr.append(cantSplit)

    for c_idx, h_text in enumerate(headers):
        cell = hdr_row.cells[c_idx]
        cell.width = Cm(col_widths_cm[c_idx])
        set_cell_shading(cell, "1F4E79")
        set_cell_margins(cell, top=90, bottom=90, left=110, right=110)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(0)
        run = p.add_run(h_text)
        set_run_font(run, size=14, bold=True, color=WHITE)

    for r_idx, row_data in enumerate(rows):
        row = tbl.rows[r_idx + 1]
        r_trPr = row._tr.get_or_add_trPr()
        r_trPr.append(OxmlElement("w:cantSplit"))
        bg = "F7FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            cell.width = Cm(col_widths_cm[c_idx])
            set_cell_shading(cell, bg)
            set_cell_margins(cell, top=80, bottom=80, left=110, right=110)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx == 0 else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(0)
            is_cmd = c_idx in cmd_cols
            run = p.add_run(str(val))
            set_run_font(
                run,
                size=13 if is_cmd else 14,
                bold=False,
                color=CMD_RED if is_cmd else TEXT_DARK,
                font_name="Consolas" if is_cmd else "Times New Roman",
            )

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(4)


def add_diagram_to_doc(doc, img_path, caption):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(4)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.paragraph_format.keep_with_next = True
    run_img = p_img.add_run()
    run_img.add_picture(img_path, width=Cm(15.8))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(0)
    p_cap.paragraph_format.space_after = Pt(6)
    r_cap = p_cap.add_run(caption)
    set_run_font(r_cap, size=13, italic=True, color=DARK_BLUE)


def add_page_number_footer(section):
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_left = p.add_run("— ")
    set_run_font(run_left, size=12, color=DARK_BLUE)

    fldSimple = OxmlElement("w:fldSimple")
    fldSimple.set(qn("w:instr"), "PAGE")
    p._p.append(fldSimple)

    run_right = p.add_run(" —")
    set_run_font(run_right, size=12, color=DARK_BLUE)


def build_lecture_docx():
    s1 = make_schema_1()
    s2 = make_schema_2()
    s3 = make_schema_3()
    s4 = make_schema_4()

    doc = Document()
    for section in doc.sections:
        section.top_margin = Cm(2.0)
        section.bottom_margin = Cm(2.0)
        section.left_margin = Cm(2.2)
        section.right_margin = Cm(1.8)
        add_page_number_footer(section)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_after = Pt(4)
    r_t = p_title.add_run("ЛЕКЦІЯ 14. ОБЧИСЛЕННЯ ОСНОВНИХ СТАТИСТИЧНИХ ХАРАКТЕРИСТИК ВАРІАЦІЙНОГО РЯДУ")
    set_run_font(r_t, size=14, bold=True, color=DARK_BLUE)

    p_topic = doc.add_paragraph()
    p_topic.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_topic.paragraph_format.space_after = Pt(8)
    r_tp = p_topic.add_run("Тема: Обчислення основних статистичних характеристик варіаційного ряду.")
    set_run_font(r_tp, size=14, bold=True, color=TEXT_DARK)

    add_body_p(doc, [
        ("Мета: ", {"bold": True, "color": DARK_BLUE}),
        ("сформувати у студентів вміння обчислювати основні статистичні характеристики варіаційного ряду та інтерпретувати їх у педагогічному дослідженні; розвивати обчислювальні навички, статистичне мислення й здатність застосовувати методи математичної статистики для аналізу результатів навчання учнів початкової школи на уроках інформатики; виховувати точність і відповідальність у статистичних обчисленнях.", {})
    ])

    add_section_heading(doc, "Обладнання та програмне забезпечення")
    add_numbered_paren(doc, 1, "Інструкційні картки з формулами та прикладами розрахунку статистичних характеристик варіаційного ряду.")
    add_numbered_paren(doc, 2, "Персональні комп’ютери або ноутбуки з табличним процесором (MS Excel / LibreOffice Calc).")
    add_numbered_paren(doc, 3, "Мультимедійний проектор для візуалізації схем побудови та аналізу варіаційних рядів.")

    add_body_p(doc, [
        ("Ключові поняття: ", {"bold": True, "color": DARK_BLUE}),
        ("варіаційний ряд, варіанта, частота, відносна частота, середнє арифметичне, медіана, мода, розмах варіації, дисперсія, середнє квадратичне відхилення, коефіцієнт варіації.", {})
    ])

    add_section_heading(doc, "План лекції")
    plan_items = [
        "Поняття варіаційного ряду та правила його побудови за результатами педагогічного спостереження.",
        "Міри центральної тенденції: середнє арифметичне, медіана та мода у шкільній практиці.",
        "Показники варіації (розсіювання) ознаки: розмах, дисперсія, середнє квадратичне відхилення та коефіцієнт варіації.",
        "Педагогічна інтерпретація статистичних характеристик та автоматизація розрахунків у табличному процесорі.",
    ]
    for item in plan_items:
        add_list_item(doc, item, "List Number")

    add_sub_heading(doc, "1. Поняття варіаційного ряду та правила його побудови")
    add_body_p(doc, [
        ("Під час проведення педагогічного дослідження в початковій школі вчитель інформатики отримує масив первинних числових даних. Наприклад, ви пропонуєте учням 3-го класу виконати інтерактивний тест із безпеки в Інтернеті або вимірюєте час (у секундах), за який діти знаходять потрібну папку на Робочому столі. Невпорядкований список оцінок виглядає хаотично й не дає змоги швидко оцінити загальний рівень класу.", {})
    ])
    add_body_p(doc, [
        ("Щоб систематизувати первинні результати, будують ", {}),
        ("варіаційний ряд", {"bold": True}),
        (" — впорядкований за зростанням або спаданням перелік числових значень досліджуваної ознаки із зазначенням того, скільки разів кожне значення трапляється у вибірці. Окреме числове значення ознаки називають ", {}),
        ("варіантою (xᵢ)", {"bold": True}),
        (", кількість повторень цієї варіанти — ", {}),
        ("абсолютною частотою (nᵢ)", {"bold": True}),
        (", а частку варіанти в загальній кількості спостережень N — ", {}),
        ("відносною частотою (wᵢ = nᵢ / N)", {"bold": True}),
        (". Сума всіх абсолютних частот завжди дорівнює обсягу вибірки N, а сума відносних частот дорівнює 1 (або 100%).", {})
    ])

    add_diagram_to_doc(doc, s1, "Рис. 1. Етапи перетворення первинних оцінок учнів у варіаційний ряд")

    add_body_p(doc, [
        ("Розглянемо наскрізний шкільний приклад. Нехай 10 учнів 4-го класу отримали за практичну роботу у графічному редакторі такі бали: ", {}),
        ("8, 10, 7, 9, 10, 6, 8, 10, 9, 8", {"bold": True}),
        (". Ранжуємо їх від найменшого до найбільшого: ", {}),
        ("6, 7, 8, 8, 8, 9, 9, 10, 10, 10", {"bold": True}),
        (". Зведемо ці дані у дискретний варіаційний ряд (табл. 1).", {})
    ])

    add_styled_table(
        doc,
        headers=["Варіанта (бал xᵢ)", "6", "7", "8", "9", "10", "Разом (N)"],
        rows=[
            ["Частота (nᵢ)", "1", "1", "3", "2", "3", "10"],
            ["Відносна частота (wᵢ)", "0,10", "0,10", "0,30", "0,20", "0,30", "1,00"],
            ["Накопичена частота (n_нак)", "1", "2", "5", "7", "10", "—"],
        ],
        col_widths_cm=[4.5, 2.0, 2.0, 2.0, 2.0, 2.0, 2.0],
    )

    add_callout(doc, [
        ("Якщо кількість різних значень ознаки велика (наприклад, час виконання вправи на клавіатурному тренажері від 35 до 95 секунд у 30 учнів), створюють ", {}),
        ("інтервальний варіаційний ряд", {"bold": True}),
        (". Для цього весь діапазон значень ділять на 5–7 рівних інтервалів (наприклад, 35–45 с, 45–55 с тощо) і підраховують кількість учнів, чий результат потрапив у кожен проміжок.", {})
    ])

    add_sub_heading(doc, "2. Міри центральної тенденції: середнє арифметичне, медіана та мода")
    add_body_p(doc, [
        ("Зведена таблиця дає наочну картину, проте для порівняння двох класів (контрольного й експериментального) потрібно згорнути ряд до одного узагальнювального числа, яке описує «центр» розподілу. У педагогічній статистиці використовують три основні міри центральної тенденції.", {})
    ])

    add_diagram_to_doc(doc, s2, "Рис. 2. Характеристика основних мір центральної тенденції")

    add_list_item(doc, [
        ("Середнє арифметичне (X̄) ", {"bold": True}),
        ("— сума всіх значень ознаки, поділена на загальну кількість учнів N. Для варіаційного ряду з частотами обчислюється за формулою зваженого середнього: ", {}),
        ("X̄ = (∑ xᵢ · nᵢ) / N", {"bold": True}),
        (". У нашому прикладі: X̄ = (6·1 + 7·1 + 8·3 + 9·2 + 10·3) / 10 = 85 / 10 = 8,5 бала.", {})
    ], "List Bullet")

    add_list_item(doc, [
        ("Медіана (Me) ", {"bold": True}),
        ("— варіанта, яка стоїть точно посередині впорядкованого ряду та ділить вибірку на дві рівні за кількістю частини. Якщо N непарне (наприклад, 11 учнів), медіаною є 6-й елемент. Якщо N парне (як у нашому прикладі, N = 10), медіана дорівнює півсумі двох центральних елементів (5-го та 6-го): ", {}),
        ("Me = (8 + 9) / 2 = 8,5 бала", {"bold": True}),
        (". Головна перевага медіани — стійкість до аномальних викидів.", {})
    ], "List Bullet")

    add_list_item(doc, [
        ("Мода (Mo) ", {"bold": True}),
        ("— варіанта, яка трапляється у вибірці найчастіше (має найбільшу частоту nᵢ). У нашому ряді найвищу частоту (по 3 учні) мають одразу два значення: ", {}),
        ("Mo₁ = 8 та Mo₂ = 10", {"bold": True}),
        (" (такий розподіл називають бімодальним). Мода показує найбільш типовий результат у класі.", {})
    ], "List Bullet")

    add_callout(doc, [
        ("Аналогія для практики: уявіть, що 9 учнів виконали завдання на 9–10 балів, а один учень не зрозумів інструкцію й отримав 1 бал. Середнє арифметичне різко впаде, створюючи хибне враження про слабкість класу, тоді як медіана й мода залишаться на рівні 9–10 балів і чесно відобразять успіх більшості.", {})
    ], fill_hex="F2F8F4", border_hex="248A3D")

    add_sub_heading(doc, "3. Показники варіації (розсіювання) ознаки")
    add_body_p(doc, [
        ("Самих лише середніх значень недостатньо для глибокого педагогічного аналізу. Два 3-ті класи можуть мати однаковий середній бал ", {}),
        ("X̄ = 8,5", {"bold": True}),
        (", але в першому класі всі учні отримали 8 або 9 балів (рівний, однорідний клас), а в другому — половина має 12 балів, а інша половина — 5 балів (різкий розрив у знаннях). Ступінь розкиду результатів навколо середнього вимірюють показники варіації.", {})
    ])

    add_diagram_to_doc(doc, s3, "Рис. 3. Система показників варіації у педагогічних вимірюваннях")

    add_styled_table(
        doc,
        headers=["Показник", "Формула обчислення", "Розрахунок для прикладу (X̄ = 8,5)", "Педагогічний зміст"],
        rows=[
            [
                "Розмах варіації (R)",
                "R = x_max − x_min",
                "R = 10 − 6 = 4 бали",
                "Показує повну амплітуду між найслабшим і найсильнішим учнем."
            ],
            [
                "Дисперсія (D)",
                "D = ∑(xᵢ − X̄)² · nᵢ / N",
                "D = [(6−8,5)²·1 + (7−8,5)²·1 + (8−8,5)²·3 + (9−8,5)²·2 + (10−8,5)²·3] / 10 = 16,5 / 10 = 1,65",
                "Усереднений квадрат відхилень; базовий показник для подальших тестів."
            ],
            [
                "Середнє квадратичне відхилення (σ)",
                "σ = √D",
                "σ = √1,65 ≈ 1,28 бала",
                "Показує, на скільки балів у середньому відхиляється оцінка учня від X̄."
            ],
            [
                "Коефіцієнт варіації (V)",
                "V = (σ / X̄) · 100%",
                "V = (1,28 / 8,5) · 100% ≈ 15,1%",
                "Відносна міра розсіювання у відсотках для порівняння різних шкал."
            ],
        ],
        col_widths_cm=[3.5, 4.0, 4.7, 4.3],
    )

    add_body_p(doc, [
        ("У педагогічних дослідженнях прийнято таку шкалу оцінювання однорідності вибірки за коефіцієнтом варіації: якщо ", {}),
        ("V < 10%", {"bold": True}),
        (" — варіація слабка (група дуже однорідна); якщо ", {}),
        ("10% ≤ V ≤ 20%", {"bold": True}),
        (" — варіація середня (типова картина для шкільного класу, як у нашому прикладі 15,1%); якщо ", {}),
        ("V > 20%", {"bold": True}),
        (" — варіація сильна, що свідчить про значне розшарування учнів за рівнем підготовки та потребу в диференційованих завданнях.", {})
    ])

    add_sub_heading(doc, "4. Педагогічна інтерпретація та автоматизація обчислень у табличному процесорі")
    add_body_p(doc, [
        ("Під час написання курсової або кваліфікаційної роботи майбутній учитель інформатики обчислює статистичні характеристики двічі: на констатувальному етапі (до застосування авторської методики) та на контрольному етапі (після впровадження). Головна вимога — не просто навести сухі числа, а пояснити їхній педагогічний зміст.", {})
    ])

    add_diagram_to_doc(doc, s4, "Рис. 4. Логіка порівняння статистичних показників у педагогічному експерименті")

    add_body_p(doc, [
        ("Щоб уникнути арифметичних помилок під час оброблення анкет чи результатів тестування 25–30 учнів, використовують вбудовані статистичні функції табличного процесора (MS Excel або LibreOffice Calc). Якщо оцінки учнів розміщені у діапазоні комірок ", {}),
        ("B2:B26", {"font": "Consolas", "color": CMD_RED, "size": 13}),
        (", основні показники обчислюються миттєво за допомогою стандартних формул (табл. 3).", {})
    ])

    add_styled_table(
        doc,
        headers=["Статистична характеристика", "Формула в англомовному Excel", "Примітка щодо застосування"],
        rows=[
            ["Середнє арифметичне (X̄)", "=AVERAGE(B2:B26)", "Обчислює середній бал класу без ручного підсумовування."],
            ["Медіана (Me)", "=MEDIAN(B2:B26)", "Автоматично впорядковує діапазон і знаходить центр."],
            ["Мода (Mo)", "=MODE.SNGL(B2:B26)", "Повертає найчастіше значення у вибірці."],
            ["Розмах варіації (R)", "=MAX(B2:B26)-MIN(B2:B26)", "Різниця між максимальним і мінімальним балом."],
            ["Дисперсія вибірки (D)", "=VAR.P(B2:B26)", "Для генеральної сукупності (усього класу); VAR.S — для вибірки."],
            ["Середнє квадр. відхилення (σ)", "=STDEV.P(B2:B26)", "Повертає значення у тих самих одиницях, що й оцінки."],
        ],
        col_widths_cm=[5.2, 5.5, 5.8],
        cmd_cols={1},
    )

    add_callout(doc, [
        ("Перевіряйте правильність побудови варіаційного ряду за двома контрольними правилами: сума всіх частот обов’язково дорівнює кількості обстежених учнів (∑nᵢ = N), а алгебраїчна сума відхилень усіх варіант від середнього арифметичного завжди дорівнює нулю: ∑(xᵢ − X̄)·nᵢ = 0.", {})
    ], fill_hex="FFF6EB", border_hex="C93400")

    add_section_heading(doc, "Контрольні питання")
    questions = [
        "Що називають варіаційним рядом у педагогічному дослідженні та з яких елементів він складається?",
        "У чому полягає відмінність між дискретним та інтервальним варіаційними рядами? Наведіть приклади з практики вчителя інформатики.",
        "Як обчислюють абсолютну та відносну частоти варіанти? Чому дорівнює їхня сума?",
        "За якою формулою визначають середнє арифметичне для згрупованого варіаційного ряду?",
        "Що таке медіана варіаційного ряду та як її знаходять для парної й непарної кількості учнів у класі?",
        "У яких педагогічних ситуаціях медіана є більш об’єктивним показником успішності, ніж середнє арифметичне?",
        "Що характеризує мода варіаційного ряду та чи може один ряд мати дві моди?",
        "Чому для порівняння двох класів недостатньо знати лише їхній середній бал?",
        "Як обчислюють розмах варіації, дисперсію та середнє квадратичне відхилення?",
        "Для чого використовують коефіцієнт варіації та як за його значенням оцінюють однорідність навчальних досягнень учнів?",
        "Які функції табличного процесора дозволяють автоматизувати обчислення статистичних характеристик варіаційного ряду?",
    ]
    for q in questions:
        add_list_item(doc, q, "List Number")

    add_section_heading(doc, "Рекомендовані джерела")
    sources = [
        "Дубасенюк О. А. Методологія та методи науково-педагогічного дослідження. Житомир : Полісся, 2016. 256 с.",
        "Методичні рекомендації до виконання та захисту курсових робіт для здобувачів ОС «Бакалавр» спеціальності 012 «Дошкільна освіта» / уклад. Н. В. Лісневська, Л. П. Загородня, С. А. Тітаренко, І. Г. Данильченко, І. В. Корякіна, Н. М. Гордій. Глухів, 2023. 65 с.",
        "Сидоренко В. К., Дмитренко П. В. Основи наукових досліджень : навч. посіб. Київ : РННЦ «ДІНІТ», 2000. 259 с.",
    ]
    for src in sources:
        add_list_item(doc, src, "List Number")

    out_docx = "Лекція_14_Статистичні_характеристики_варіаційного_ряду.docx"
    doc.save(out_docx)
    print(f"Успішно створено документ: {out_docx}")


if __name__ == "__main__":
    build_lecture_docx()