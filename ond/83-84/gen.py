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


def draw_card(ax, x, y, w, h, title, body, accent="#0071E3", title_size=12.0, body_size=10.6):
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


def make_schema_1_anova_idea():
    fig, ax = plt.subplots(figsize=(12.2, 3.8))
    ax.set_xlim(0, 12.2)
    ax.set_ylim(0, 3.8)
    ax.axis("off")

    ax.text(
        6.1, 3.50, "Суть дисперсійного аналізу (ANOVA) при порівнянні 3+ груп",
        ha="center", va="center", fontsize=14.5, fontweight="bold", color="#1D1D1F"
    )

    cards = [
        (
            "Загальна варіація (SS_заг)",
            "Повний розкид балів\nусіх учнів паралелі\n(3-А, 3-Б, 3-В класи)\nнавколо загального середнього.",
            "#0071E3"
        ),
        (
            "Міжгрупова (SS_між)",
            "Відмінності між середніми\nбалами різних класів\n(вплив методики навчання\nна уроках інформатики).",
            "#248A3D"
        ),
        (
            "Внутрішньогрупова (SS_вн)",
            "Індивідуальний розкид\nоцінок усередині кожного\nкласу (випадкові чинники\nта здібності учнів).",
            "#C93400"
        ),
    ]

    w, h = 3.62, 2.55
    gap = 0.38
    start_x = 0.28
    y = 0.36

    for idx, (title, body, col) in enumerate(cards):
        x = start_x + idx * (w + gap)
        draw_card(ax, x, y, w, h, title, body, accent=col, title_size=12.0, body_size=10.6)

    return save_diagram(fig, "sr11_schema_1_anova_idea")


def make_schema_2_f_criterion():
    fig, ax = plt.subplots(figsize=(12.2, 3.8))
    ax.set_xlim(0, 12.2)
    ax.set_ylim(0, 3.8)
    ax.axis("off")

    ax.text(
        6.1, 3.50, "Правило прийняття статистичного рішення за F-критерієм Фішера",
        ha="center", va="center", fontsize=14.5, fontweight="bold", color="#1D1D1F"
    )

    cards = [
        (
            "1. Розрахунок F_емп",
            "F_емп = MS_між / MS_вн\nВідношення міжгрупової\nдисперсії до\nвнутрішньогрупової.",
            "#0071E3"
        ),
        (
            "2. Якщо F_емп < F_крит",
            "(або p-значення > 0,05)\nПриймаємо нульову гіпотезу:\nрізниця між групами\nвипадкова (незначуща).",
            "#6E30A8"
        ),
        (
            "3. Якщо F_емп ≥ F_крит",
            "(або p-значення ≤ 0,05)\nВідхиляємо H₀: хоча б одна\nгрупа має статистично\nвищий/нижчий результат.",
            "#248A3D"
        ),
    ]

    w, h = 3.62, 2.50
    gap = 0.38
    start_x = 0.28
    y = 0.38

    for idx, (title, body, col) in enumerate(cards):
        x = start_x + idx * (w + gap)
        draw_card(ax, x, y, w, h, title, body, accent=col, title_size=12.2, body_size=10.6)
        if idx < len(cards) - 1:
            ax.annotate(
                "", xy=(x + w + gap - 0.05, y + h / 2),
                xytext=(x + w + 0.05, y + h / 2),
                arrowprops=dict(arrowstyle="->", lw=2.0, color="#86868B"),
                zorder=5
            )

    return save_diagram(fig, "sr11_schema_2_f_criterion")


def make_schema_3_conditions():
    fig, ax = plt.subplots(figsize=(11.8, 4.1))
    ax.set_xlim(0, 11.8)
    ax.set_ylim(0, 4.1)
    ax.axis("off")

    ax.text(
        5.9, 3.82, "Умови коректного застосування однофакторного ANOVA",
        ha="center", va="center", fontsize=14.5, fontweight="bold", color="#1D1D1F"
    )

    cards = [
        (
            "Кількісна шкала ознаки",
            "Результати виміряні у балах,\nсекундах або відсотках\n(інтервальна чи відносна шкала).",
            "#0071E3"
        ),
        (
            "Незалежність вибірок",
            "Учні 3-А, 3-Б та 3-В класів\nнавчаються окремо й не входять\nодночасно до кількох груп.",
            "#248A3D"
        ),
        (
            "Нормальність розподілу",
            "Оцінки всередині кожної групи\nрозподілені близько до\nнормального закону (без різких викидів).",
            "#6E30A8"
        ),
        (
            "Однорідність дисперсій",
            "Розкид балів (дисперсії S²)\nу порівнюваних класах є\nприблизно однаковим.",
            "#C93400"
        ),
    ]

    w, h = 5.40, 1.48
    gap_x = 0.44
    positions = [
        (0.28, 2.00),
        (0.28 + w + gap_x, 2.00),
        (0.28, 0.22),
        (0.28 + w + gap_x, 0.22),
    ]

    for (x, y), (title, body, col) in zip(positions, cards):
        draw_card(ax, x, y, w, h, title, body, accent=col, title_size=12.4, body_size=10.6)

    return save_diagram(fig, "sr11_schema_3_conditions")


def make_schema_4_workflow():
    fig, ax = plt.subplots(figsize=(12.4, 3.8))
    ax.set_xlim(0, 12.4)
    ax.set_ylim(0, 3.8)
    ax.axis("off")

    ax.text(
        6.2, 3.50, "Етапи виконання самостійної роботи № 11",
        ha="center", va="center", fontsize=14.5, fontweight="bold", color="#1D1D1F"
    )

    steps = [
        ("Етап 1. Теорія", "Опрацювання суті ANOVA\nта конспектування\nопорних питань", "#0071E3"),
        ("Етап 2. Розрахунки", "Обчислення F_емп у Excel\nдля 3 навчальних груп\nпочаткової школи", "#6E30A8"),
        ("Етап 3. Інтерпретація", "Порівняння F_емп з F_крит\nта формулювання\nпедагогічного висновку", "#248A3D"),
        ("Етап 4. Повідомлення", "Підготовка стислої\nдоповіді та звіту\nдо захисту роботи", "#C93400"),
    ]

    w, h = 2.70, 2.45
    gap = 0.35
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

    return save_diagram(fig, "sr11_schema_4_workflow")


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


def add_styled_table(doc, headers, rows, col_widths_cm, cmd_cols=None, center_cols=None):
    if cmd_cols is None:
        cmd_cols = set()
    if center_cols is None:
        center_cols = {0}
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
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx in center_cols else WD_ALIGN_PARAGRAPH.LEFT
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


def build_independent_work_docx():
    s1 = make_schema_1_anova_idea()
    s2 = make_schema_2_f_criterion()
    s3 = make_schema_3_conditions()
    s4 = make_schema_4_workflow()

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
    r_t = p_title.add_run("САМОСТІЙНА РОБОТА № 11")
    set_run_font(r_t, size=14, bold=True, color=DARK_BLUE)

    p_topic = doc.add_paragraph()
    p_topic.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_topic.paragraph_format.space_after = Pt(8)
    r_tp = p_topic.add_run("Тема: Дисперсійний аналіз: порівняння середніх більше ніж двох груп.")
    set_run_font(r_tp, size=14, bold=True, color=TEXT_DARK)

    add_body_p(doc, [
        ("Мета: ", {"bold": True, "color": DARK_BLUE}),
        ("ознайомити студентів із сутністю та призначенням однофакторного дисперсійного аналізу (ANOVA) для порівняння середніх значень трьох і більше груп; розвивати вміння виконувати розрахунки за допомогою табличного процесора, порівнювати та обґрунтовано інтерпретувати результати педагогічного експерименту у початковій школі; виховувати об’єктивність, точність і наукову доброчесність під час оцінювання результатів дослідження та підготовки наукового повідомлення.", {})
    ])

    add_section_heading(doc, "Обладнання та програмне забезпечення")
    add_numbered_paren(doc, 1, "Інструкційні картки з алгоритмом виконання однофакторного дисперсійного аналізу та варіантами вихідних даних.")
    add_numbered_paren(doc, 2, "Персональний комп’ютер або ноутбук із табличним процесором (MS Excel із надбудовою «Аналіз даних» або LibreOffice Calc).")
    add_numbered_paren(doc, 3, "Текстовий процесор для оформлення звіту та тез усного повідомлення.")

    add_section_heading(doc, "Література")
    sources = [
        "Дубасенюк О. А. Методологія та методи науково-педагогічного дослідження. Житомир : Полісся, 2016. 256 с.",
        "Кравець Н. П. Основи наукових досліджень : навчальний посібник. Київ : Вид-во НПУ імені М. П. Драгоманова, 2020. 74 с.",
        "Методичні рекомендації щодо написання та оформлення курсової роботи. Путивль : КЗСОР «Путивльський педагогічний фаховий коледж імені С. В. Руднєва», 2024. 14 с.",
    ]
    for src in sources:
        add_list_item(doc, src, "List Number")

    add_section_heading(doc, "Завдання самостійної роботи")
    tasks = [
        "Опрацювати рекомендовану літературу та стислий теоретичний огляд щодо сутності однофакторного дисперсійного аналізу (ANOVA) й умов його застосування в педагогічних дослідженнях.",
        "Дати письмові відповіді на перелік опрацьовуваних питань у зошиті або електронному звіті.",
        "Виконати практичне завдання з порівняння успішності трьох класів початкової школи на уроках інформатики у середовищі MS Excel / LibreOffice Calc.",
        "Заповнити зведену аналітичну таблицю результатів дисперсійного аналізу та сформулювати об’єктивний педагогічний висновок.",
        "Підготувати стисле усне повідомлення (до 3–4 хвилин) з прикладом застосування дисперсійного аналізу у власній курсовій роботі.",
    ]
    for t in tasks:
        add_list_item(doc, t, "List Number")

    add_body_p(doc, [
        ("Терміни виконання: ", {"bold": True, "color": DARK_BLUE}),
        ("робота виконується в позааудиторний час протягом тижня; звіт і підготовлене повідомлення подаються на перевірку та захист на наступному аудиторному занятті згідно з графіком навчального процесу.", {})
    ])

    add_section_heading(doc, "Очікувані результати")
    outcomes = [
        "Студент пояснює, чому для порівняння трьох і більше класів використовують дисперсійний аналіз замість багаторазового парного порівняння середніх.",
        "Розрізняє нульову (H₀) та альтернативну (H₁) статистичні гіпотези в однофакторному дисперсійному аналізі.",
        "Вміє обчислювати емпіричне значення F-критерію Фішера в табличному процесорі та зіставляти його з критичним значенням.",
        "Формулює педагогічно коректний висновок про статистичну значущість впливу навчальної методики на результати молодших школярів.",
        "Презентує підготовлене повідомлення, дотримуючись вимог наукового стилю та культури мовлення.",
    ]
    for o in outcomes:
        add_list_item(doc, o, "List Bullet")

    add_section_heading(doc, "Перелік опрацьовуваних питань")
    study_questions = [
        "У чому полягає основна мета дисперсійного аналізу (ANOVA) у науково-педагогічних дослідженнях?",
        "Чому для порівняння 3–4 навчальних груп не рекомендується почергово застосовувати t-критерій Стьюдента?",
        "Що називають фактором та рівнями фактора у педагогічному експерименті (на прикладі уроків інформатики в початковій школі)?",
        "Які три види дисперсії (варіації) розрізняють в однофакторному дисперсійному аналізі?",
        "Як формулюються нульова (H₀) та альтернативна (H₁) гіпотези при порівнянні середніх значень трьох груп?",
        "За якою формулою обчислюється емпіричне значення критерію Фішера (F_емп) та який його зміст?",
        "Як приймається рішення про значущість відмінностей між групами на основі порівняння F_емп і F_крит (або показника P-значення)?",
        "Яких обов’язкових умов необхідно дотримуватися перед застосуванням однофакторного дисперсійного аналізу?",
        "Як автоматизувати проведення однофакторного дисперсійного аналізу засобами табличного процесора?",
    ]
    for sq in study_questions:
        add_list_item(doc, sq, "List Number")

    add_section_heading(doc, "Теоретичні відомості (стислий огляд)")

    add_sub_heading(doc, "1. Призначення однофакторного дисперсійного аналізу (ANOVA)")
    add_body_p(doc, [
        ("У педагогічному дослідженні вчитель інформатики часто перевіряє ефективність різних методичних підходів одночасно у трьох або чотирьох класах паралелі. Наприклад, у 3-А класі тему «Алгоритми і виконавці» вивчають за допомогою настільних карток без комп’ютера, у 3-Б — у середовищі ScratchJr, а у 3-В — із використанням інтерактивних роботів. Після завершення теми всі учні пишуть підсумковий тест. Виникає запитання: чи справді різниця між середніми балами трьох класів зумовлена обраною методикою, чи вона є випадковою?", {})
    ])
    add_body_p(doc, [
        ("Якщо порівнювати 3 класи попарно (3-А з 3-Б, 3-Б з 3-В, 3-А з 3-В) за допомогою t-критерію Стьюдента, зростає ймовірність помилки першого роду — хибного висновку про наявність відмінностей там, де їх немає. Для одночасного порівняння середніх значень трьох і більше груп застосовують ", {}),
        ("однофакторний дисперсійний аналіз (ANOVA — Analysis of Variance)", {"bold": True}),
        (", розроблений англійським статистиком Рональдом Фішером. Незважаючи на назву, метод перевіряє саме рівність середніх значень, порівнюючи два джерела розсіювання даних: міжгрупове та внутрішньогрупове.", {})
    ])

    add_diagram_to_doc(doc, s1, "Рис. 1. Розкладання загальної варіації результатів навчання в ANOVA")

    add_sub_heading(doc, "2. Статистичні гіпотези та критерій Фішера (F)")
    add_body_p(doc, [
        ("У дисперсійному аналізі формулюють дві взаємовиключні гіпотези. ", {}),
        ("Нульова гіпотеза (H₀)", {"bold": True}),
        (" стверджує, що середні бали в усіх досліджуваних групах однакові (X̄₁ = X̄₂ = X̄₃), а спостережувані розбіжності є випадковими. ", {}),
        ("Альтернативна гіпотеза (H₁)", {"bold": True}),
        (" стверджує, що принаймні одна група статистично значуще відрізняється від інших за середнім балом.", {})
    ])
    add_body_p(doc, [
        ("Для перевірки гіпотез обчислюють емпіричне значення ", {}),
        ("F-критерію Фішера", {"bold": True}),
        (" як відношення міжгрупової дисперсії (MS_між) до внутрішньогрупової дисперсії (MS_вн): ", {}),
        ("F_емп = MS_між / MS_вн", {"bold": True}),
        (". Якщо методика навчання справді впливає на успішність, розбіжності між середніми балами класів будуть суттєво більшими за звичайний розкид оцінок усередині кожного класу, і відношення F_емп перевищить табличне критичне значення F_крит для рівня значущості α = 0,05.", {})
    ])

    add_diagram_to_doc(doc, s2, "Рис. 2. Алгоритм перевірки статистичних гіпотез за F-критерієм Фішера")

    add_sub_heading(doc, "3. Умови застосування дисперсійного аналізу в шкільній практиці")
    add_body_p(doc, [
        ("Щоб висновки дисперсійного аналізу були достовірними й об’єктивними, перед обчисленнями дослідник перевіряє дотримання чотирьох базових вимог до вибірки.", {})
    ])

    add_diagram_to_doc(doc, s3, "Рис. 3. Базові вимоги до даних для проведення однофакторного ANOVA")

    add_callout(doc, [
        ("Якщо у вашому дослідженні дані виміряні у порядковій шкалі (наприклад, рівні сформованості навичок: «початковий», «середній», «достатній», «високий») або в класах є значні аномальні викиди, замість параметричного дисперсійного аналізу використовують його непараметричний аналог — критерій Краскела — Уолліса.", {})
    ], fill_hex="EBF3FA", border_hex="1F4E79")

    add_section_heading(doc, "Етапи виконання самостійної роботи")
    add_diagram_to_doc(doc, s4, "Рис. 4. Послідовність етапів виконання та захисту самостійної роботи № 11")

    add_section_heading(doc, "Інструкційна картка практичного завдання")
    add_body_p(doc, [
        ("Умова завдання: ", {"bold": True, "color": DARK_BLUE}),
        ("вчитель інформатики перевіряв ефективність трьох способів закріплення теми «Файли та папки» у 3-х класах (по 8 учнів у кожній вибірці). Бали учнів за 12-бальною шкалою: ", {}),
        ("Група 1 (традиційний підручник): ", {"bold": True}),
        ("7, 8, 6, 9, 7, 8, 7, 8; ", {}),
        ("Група 2 (інтерактивні вправи LearningApps): ", {"bold": True}),
        ("9, 10, 8, 9, 11, 9, 10, 8; ", {}),
        ("Група 3 (ігровий квест у середовищі Scratch): ", {"bold": True}),
        ("10, 11, 9, 12, 10, 11, 10, 11. Виконайте однофакторний дисперсійний аналіз за покроковою інструкцією (табл. 1).", {})
    ])

    add_styled_table(
        doc,
        headers=["Крок", "Дія студента", "Команда / формула у табличному процесорі", "Очікуваний результат"],
        rows=[
            [
                "1",
                "Внести бали трьох груп у стовпці A, B, C (рядки 2–9) із заголовками у першому рядку.",
                "A1:C1 — назви груп;\nA2:C9 — бали учнів",
                "Сформовано таблицю первинних даних для 3 груп."
            ],
            [
                "2",
                "Обчислити середні бали кожної групи для попереднього порівняння.",
                "=AVERAGE(A2:A9)\n=AVERAGE(B2:B9)\n=AVERAGE(C2:C9)",
                "Отримано середні: X̄₁ = 7,50; X̄₂ = 9,25; X̄₃ = 10,50."
            ],
            [
                "3",
                "Обчислити дисперсію всередині кожної групи для перевірки однорідності.",
                "=VAR.S(A2:A9)\n=VAR.S(B2:B9)\n=VAR.S(C2:C9)",
                "Отримано вибіркові дисперсії: S₁² ≈ 0,86; S₂² ≈ 1,07; S₃² ≈ 0,86."
            ],
            [
                "4",
                "Запустити інструмент однофакторного дисперсійного аналізу в Excel.",
                "Дані → Аналіз даних → Дисперсійний аналіз: однофакторний",
                "Відкрито діалогове вікно налаштування ANOVA."
            ],
            [
                "5",
                "Задати вхідний інтервал, групування за стовпцями та рівень значущості.",
                "Вхідний інтервал: $A$1:$C$9\nПозначка: Мітки у першому рядку\nАльфа: 0,05",
                "Сформовано звітну таблицю ANOVA з показниками F, P-значення та F критичне."
            ],
            [
                "6",
                "Альтернативно (у LibreOffice Calc) обчислити F-критерій або P-значення напряму.",
                "=F.DIST.RT(F_емп; df_між; df_вн)",
                "Визначено точну ймовірність помилки P для перевірки гіпотези H₀."
            ],
        ],
        col_widths_cm=[1.5, 4.8, 5.2, 5.0],
        cmd_cols={2},
        center_cols={0},
    )

    add_section_heading(doc, "Завдання на заповнення таблиці")
    add_body_p(doc, [
        ("На основі отриманого протоколу однофакторного дисперсійного аналізу заповніть підсумкову таблицю (табл. 2) та запишіть розгорнутий педагогічний висновок під нею.", {})
    ])

    add_styled_table(
        doc,
        headers=[
            "Джерело варіації",
            "Сума квадратів (SS)",
            "Ступені свободи (df)",
            "Середній квадрат (MS)",
            "F_емп",
            "P-значення",
            "F_крит"
        ],
        rows=[
            ["Між групами", "36,33", "2", "18,17", "19,56", "1,56·10⁻⁵", "3,47"],
            ["Усередині груп", "19,50", "21", "0,93", "—", "—", "—"],
            ["Разом", "55,83", "23", "—", "—", "—", "—"],
        ],
        col_widths_cm=[3.2, 2.3, 2.2, 2.3, 2.1, 2.3, 2.1],
        center_cols={1, 2, 3, 4, 5, 6},
    )

    add_callout(doc, [
        ("Зверніть увагу: у табл. 2 наведено контрольні орієнтири для самоперевірки розрахунків. У власному звіті обов’язково поясніть, чому співвідношення F_емп = 19,56 > F_крит = 3,47 (та P < 0,05) дає підстави відхилити нульову гіпотезу H₀ та визнати перевагу ігрового квесту у середовищі Scratch.", {})
    ], fill_hex="F2F8F4", border_hex="248A3D")

    add_section_heading(doc, "Теоретичні питання для самоперевірки")
    self_check = [
        "Що розшифровується абревіатурою ANOVA та яку задачу педагогічної статистики розв’язує цей метод?",
        "Чому збільшується ризик статистичної помилки при багаторазовому парному порівнянні трьох і більше груп?",
        "Наведіть приклад фактора та трьох його рівнів із практики викладання інформатики в початковій школі.",
        "Чим відрізняється міжгрупова варіація (SS_між) від внутрішньогрупової (SS_вн)?",
        "Як обчислюється кількість ступенів свободи для міжгрупової (df_між) та внутрішньогрупової (df_вн) дисперсій?",
        "Сформулюйте нульову та альтернативну гіпотези для однофакторного дисперсійного аналізу.",
        "Що означає ситуація, коли емпіричне значення F-критерію менше за критичне (F_емп < F_крит)?",
        "Як інтерпретувати показник P-значення (P-value) у таблиці результатів Excel?",
        "Які вимоги висуваються до шкали вимірювання та розподілу даних перед запуском ANOVA?",
        "Чи показує сам по собі F-критерій, які саме дві групи з трьох відрізняються між собою, і як це уточнити?",
    ]
    for q in self_check:
        add_list_item(doc, q, "List Number")

    add_section_heading(doc, "Рекомендації до оформлення звіту")
    report_recs = [
        "Звіт оформлюється у друкованому або електронному вигляді (формат DOCX/PDF, шрифт Times New Roman, кегль 14 pt, міжрядковий інтервал 1,15) або у робочому зошиті з додаванням скриншотів таблиці Excel.",
        "Структура звіту містить: титульну інформацію (номер і тема самостійної роботи, ПІБ студента, група), стислі відповіді на теоретичні питання, таблицю вихідних даних, протокол ANOVA з Excel, заповнену табл. 2 та обґрунтований педагогічний висновок.",
        "Текст усного повідомлення (обсяг 1–1,5 сторінки, тривалість виступу 3–4 хв) повинен містить: актуальність порівняння 3+ груп у вашому курсовому дослідженні, опис експериментального фактора, приклад розрахунку та практичний висновок для вчителя початкової школи.",
    ]
    for rec in report_recs:
        add_list_item(doc, rec, "List Bullet")

    add_section_heading(doc, "Критерії оцінювання")
    add_styled_table(
        doc,
        headers=["Складова роботи", "Показники якості виконання", "Макс. бал"],
        rows=[
            [
                "Теоретична підготовка",
                "Повнота, точність і самостійність письмових відповідей на питання для опрацювання; коректне вживання статистичної термінології.",
                "3"
            ],
            [
                "Практичні обчислення у табличному процесорі",
                "Правильність введення даних, застосування формул і надбудови «Аналіз даних», безпомилкове заповнення аналітичної таблиці ANOVA.",
                "4"
            ],
            [
                "Педагогічна інтерпретація результатів",
                "Грамотне формулювання нульової та альтернативної гіпотез, коректне зіставлення F_емп і F_крит, об’єктивний педагогічний висновок.",
                "2"
            ],
            [
                "Підготовка та захист повідомлення",
                "Структурованість доповіді, наведення власного прикладу для початкової школи, впевнені відповіді на запитання під час захисту.",
                "3"
            ],
            [
                "Разом",
                "Максимальна сума балів за самостійну роботу № 11",
                "12"
            ],
        ],
        col_widths_cm=[4.5, 9.5, 2.5],
        center_cols={2},
    )

    out_docx = "Самостійна_робота_11_Дисперсійний_аналіз.docx"
    doc.save(out_docx)
    print(f"Успішно створено документ: {out_docx}")
    print(f"Схеми збережено у папці output/: {s1}, {s2}, {s3}, {s4} (та відповідні .svg)")


if __name__ == "__main__":
    build_independent_work_docx()