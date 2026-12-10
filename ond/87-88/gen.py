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


def draw_card(ax, x, y, w, h, title, body, accent="#0071E3", title_size=11.2, body_size=10.3):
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


def make_schema_1_direction():
    fig, ax = plt.subplots(figsize=(12.2, 3.8))
    ax.set_xlim(0, 12.2)
    ax.set_ylim(0, 3.8)
    ax.axis("off")

    ax.text(
        6.1, 3.50, "Напрям та межі значень коефіцієнта лінійної кореляції (r)",
        ha="center", va="center", fontsize=14.5, fontweight="bold", color="#1D1D1F"
    )

    cards = [
        (
            "Обернений зв’язок (-1 ≤ r < 0)",
            "Зі збільшенням показника X\nзначення показника Y зменшується\n(наприклад, більше тренувань —\nменше помилок у тесті).",
            "#C93400"
        ),
        (
            "Відсутність зв’язку (r ≈ 0)",
            "Зміни однієї величини\nне супроводжуються\nузгодженими змінами іншої\n(хаотична хмара точок).",
            "#6E30A8"
        ),
        (
            "Прямий зв’язок (0 < r ≤ +1)",
            "Зі зростанням показника X\nузгоджено зростає показник Y\n(наприклад, бал за логічний тест\nі бал за програмування у Scratch).",
            "#248A3D"
        ),
    ]

    w, h = 3.62, 2.55
    gap = 0.38
    start_x = 0.28
    y = 0.36

    for idx, (title, body, col) in enumerate(cards):
        x = start_x + idx * (w + gap)
        draw_card(ax, x, y, w, h, title, body, accent=col, title_size=11.0, body_size=10.3)

    return save_diagram(fig, "sr12_schema_1_direction")


def make_schema_2_chaddock():
    fig, ax = plt.subplots(figsize=(11.8, 4.1))
    ax.set_xlim(0, 11.8)
    ax.set_ylim(0, 4.1)
    ax.axis("off")

    ax.text(
        5.9, 3.82, "Оцінювання тісноти зв’язку за шкалою Чеддока (за модулем |r|)",
        ha="center", va="center", fontsize=14.5, fontweight="bold", color="#1D1D1F"
    )

    cards = [
        (
            "Слабкий зв’язок (0,10 – 0,29)",
            "Взаємозв’язок між результатами\nобчислень ледь помітний;\nпереважають випадкові чинники.",
            "#86868B"
        ),
        (
            "Помірний зв’язок (0,30 – 0,49)",
            "Простежується певна тенденція\nузгодженості балів, проте\nвона потребує додаткової перевірки.",
            "#0071E3"
        ),
        (
            "Помітний зв’язок (0,50 – 0,69)",
            "Суттєва узгодженість результатів\nдвох вимірювань або методик\nоцінювання учнів.",
            "#6E30A8"
        ),
        (
            "Високий та дуже високий (0,70 – 0,99)",
            "Тісна лінійна залежність;\nвисока надійність і погодженість\nдіагностичних інструментів.",
            "#248A3D"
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
        draw_card(ax, x, y, w, h, title, body, accent=col, title_size=11.8, body_size=10.4)

    return save_diagram(fig, "sr12_schema_2_chaddock")


def make_schema_3_critical_rules():
    fig, ax = plt.subplots(figsize=(12.2, 3.8))
    ax.set_xlim(0, 12.2)
    ax.set_ylim(0, 3.8)
    ax.axis("off")

    ax.text(
        6.1, 3.50, "Критична перевірка достовірності кореляційних висновків",
        ha="center", va="center", fontsize=14.5, fontweight="bold", color="#1D1D1F"
    )

    cards = [
        (
            "1. Вибір коефіцієнта",
            "Пірсона (r) — для кількісних\nданих із нормальним розподілом.\nСпірмена (ρ) — для рангів,\nрівнів або малих вибірок з викидами.",
            "#0071E3"
        ),
        (
            "2. Статистична значущість",
            "На малій вибірці (n = 8–12)\nнавіть r = 0,55 може бути\nвипадковим. Перевіряємо\nкритичне значення r_крит (α = 0,05).",
            "#6E30A8"
        ),
        (
            "3. Кореляція ≠ причина",
            "Високий коефіцієнт кореляції\nфіксує сумісну зміну ознак,\nале сам по собі не доводить,\nщо X є причиною Y.",
            "#C93400"
        ),
    ]

    w, h = 3.62, 2.50
    gap = 0.38
    start_x = 0.28
    y = 0.38

    for idx, (title, body, col) in enumerate(cards):
        x = start_x + idx * (w + gap)
        draw_card(ax, x, y, w, h, title, body, accent=col, title_size=11.4, body_size=10.3)
        if idx < len(cards) - 1:
            ax.annotate(
                "", xy=(x + w + gap - 0.05, y + h / 2),
                xytext=(x + w + 0.05, y + h / 2),
                arrowprops=dict(arrowstyle="->", lw=2.0, color="#86868B"),
                zorder=5
            )

    return save_diagram(fig, "sr12_schema_3_critical_rules")


def make_schema_4_workflow():
    fig, ax = plt.subplots(figsize=(12.4, 3.8))
    ax.set_xlim(0, 12.4)
    ax.set_ylim(0, 3.8)
    ax.axis("off")

    ax.text(
        6.2, 3.50, "Етапи виконання самостійної роботи № 12",
        ha="center", va="center", fontsize=14.5, fontweight="bold", color="#1D1D1F"
    )

    steps = [
        ("Етап 1. Теорія", "Опрацювання суті\nкореляційного аналізу\nта шкали Чеддока", "#0071E3"),
        ("Етап 2. Розрахунки", "Обчислення r Пірсона\nта ρ Спірмена в Excel\nдля 2 наборів даних", "#6E30A8"),
        ("Етап 3. Діаграма", "Побудова кореляційного\nполя (точкової діаграми)\nта перевірка r_крит", "#248A3D"),
        ("Етап 4. Презентація", "Оформлення 7–9 слайдів\nіз висновками для\nзахисту на занятті", "#C93400"),
    ]

    w, h = 2.70, 2.45
    gap = 0.35
    start_x = 0.26
    y = 0.38

    for idx, (title, body, col) in enumerate(steps):
        x = start_x + idx * (w + gap)
        draw_card(ax, x, y, w, h, title, body, accent=col, title_size=11.4, body_size=10.3)
        if idx < len(steps) - 1:
            ax.annotate(
                "", xy=(x + w + gap - 0.05, y + h / 2),
                xytext=(x + w + 0.05, y + h / 2),
                arrowprops=dict(arrowstyle="->", lw=2.0, color="#86868B"),
                zorder=5
            )

    return save_diagram(fig, "sr12_schema_4_workflow")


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


def build_independent_work_12_docx():
    s1 = make_schema_1_direction()
    s2 = make_schema_2_chaddock()
    s3 = make_schema_3_critical_rules()
    s4 = make_schema_4_workflow()

    doc = Document()
    for section in doc.sections:
        section.top_margin = Cm(2.0)
        section.bottom_margin = Cm(2.0)
        section.left_margin = Cm(2.2)
        section.right_margin = Cm(1.8)
        add_page_number_footer(section)

    # Заголовок
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_after = Pt(4)
    r_t = p_title.add_run("САМОСТІЙНА РОБОТА № 12")
    set_run_font(r_t, size=14, bold=True, color=DARK_BLUE)

    # Тема
    p_topic = doc.add_paragraph()
    p_topic.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_topic.paragraph_format.space_after = Pt(8)
    r_tp = p_topic.add_run("Тема: Використання коефіцієнта кореляції для порівняння результатів обчислень.")
    set_run_font(r_tp, size=14, bold=True, color=TEXT_DARK)

    # Мета
    add_body_p(doc, [
        ("Мета: ", {"bold": True, "color": DARK_BLUE}),
        ("сформувати у студентів вміння використовувати коефіцієнти кореляції Пірсона та Спірмена для порівняння результатів обчислень і педагогічних вимірювань; розвивати вміння виявляти, візуалізувати та коректно інтерпретувати взаємозв’язки між змінними у середовищі табличного процесора; виховувати критичність і наукову виваженість в оцінюванні кореляційних залежностей під час підготовки навчально-дослідницької презентації.", {})
    ])

    # Обладнання
    add_section_heading(doc, "Обладнання та програмне забезпечення")
    add_numbered_paren(doc, 1, "Інструкційні картки з алгоритмом обчислення коефіцієнтів кореляції та варіантами вихідних даних.")
    add_numbered_paren(doc, 2, "Персональний комп’ютер або ноутбук із табличним процесором (MS Excel / LibreOffice Calc).")
    add_numbered_paren(doc, 3, "Програмне забезпечення для створення мультимедійних презентацій (MS PowerPoint, LibreOffice Impress або Google Презентації).")

    # Література
    add_section_heading(doc, "Література")
    sources = [
        "Дубасенюк О. А. Методологія та методи науково-педагогічного дослідження. Житомир : Полісся, 2016. 256 с.",
        "Кравець Н. П. Основи наукових досліджень : навчальний посібник. Київ : Вид-во НПУ імені М. П. Драгоманова, 2020. 74 с.",
        "Лимар Ю. М. Основи науково-педагогічних досліджень. Чернігів : Чернігівський національний педагогічний університет імені Т. Г. Шевченка, 2011. 56 с.",
    ]
    for src in sources:
        add_list_item(doc, src, "List Number")

    # Завдання самостійної роботи
    add_section_heading(doc, "Завдання самостійної роботи")
    tasks = [
        "Опрацювати рекомендовану літературу та стислий теоретичний огляд щодо сутності кореляційного аналізу, шкали Чеддока й умов вибору параметричного (Пірсона) та непараметричного (Спірмена) коефіцієнтів.",
        "Підготувати письмові відповіді на перелік опрацьовуваних питань у зошиті або електронному конспекті.",
        "Виконати практичне завдання з порівняння двох серій навчальних обчислень учнів початкової школи у табличному процесорі (розрахувати коефіцієнти r Пірсона та ρ Спірмена, побудувати кореляційне поле).",
        "Заповнити зведену аналітичну таблицю результатів та перевірити статистичну значущість отриманого коефіцієнта кореляції.",
        "Створити мультимедійну презентацію (7–9 слайдів) за підсумками виконаного дослідження та підготуватися до її захисту на наступному занятті.",
    ]
    for t in tasks:
        add_list_item(doc, t, "List Number")

    # Терміни виконання
    add_body_p(doc, [
        ("Терміни виконання: ", {"bold": True, "color": DARK_BLUE}),
        ("самостійна робота виконується в позааудиторний час протягом тижня; файл електронних таблиць із розрахунками та мультимедійна презентація подаються викладачеві та захищаються на наступному аудиторному занятті.", {})
    ])

    # Очікувані результати
    add_section_heading(doc, "Очікувані результати")
    outcomes = [
        "Студент визначає напрям (прямий або обернений) та тісноту взаємозв’язку між двома наборами числових даних за шкалою Чеддока.",
        "Обґрунтовано обирає між коефіцієнтом лінійної кореляції Пірсона (r) та рангової кореляції Спірмена (ρ).",
        "Обчислює коефіцієнти кореляції засобами табличного процесора та будує точкову діаграму розсіювання (кореляційне поле).",
        "Критично оцінює результати кореляційного аналізу, відрізняючи статистичний зв’язок від причинно-наслідкової залежності.",
        "Структуровано представляє результати обчислень у наочній мультимедійній презентації.",
    ]
    for o in outcomes:
        add_list_item(doc, o, "List Bullet")

    # Перелік опрацьовуваних питань
    add_section_heading(doc, "Перелік опрацьовуваних питань")
    study_questions = [
        "Що називають кореляційним зв’язком у педагогічних дослідженнях та чим він відрізняється від функціональної залежності?",
        "У яких межах змінюється коефіцієнт кореляції r та про що свідчить його знак («+» або «–»)?",
        "Як за шкалою Чеддока класифікують силу зв’язку між двома змінними?",
        "У яких випадках застосовують коефіцієнт лінійної кореляції Пірсона, а в яких — рангової кореляції Спірмена?",
        "Як перевірити, чи є обчислений коефіцієнт кореляції статистично значущим (невипадковим) для вибірки обсягом n?",
        "Що таке «хибна кореляція» і чому високе значення r не доводить прямого причинно-наслідкового впливу?",
        "Які вбудовані функції MS Excel / LibreOffice Calc використовують для обчислення коефіцієнтів кореляції та ранжування даних?",
    ]
    for sq in study_questions:
        add_list_item(doc, sq, "List Number")

    # Теоретичні відомості (стислий огляд)
    add_section_heading(doc, "Теоретичні відомості (стислий огляд)")

    add_sub_heading(doc, "1. Сутність коефіцієнта кореляції при порівнянні результатів")
    add_body_p(doc, [
        ("У практиці роботи вчителя інформатики початкової школи часто виникає потреба порівняти дві серії обчислень або два показники навчальних досягнень одних і тих самих учнів. Наприклад, ми хочемо з’ясувати, чи узгоджуються результати діагностики алгоритмічного мислення (у балах) із успішністю виконання практичних завдань у середовищі ScratchJr, або чи збігаються оцінки за автоматизованим тестом і перевіркою вчителя. Для кількісного вимірювання узгодженості таких рядів даних застосовують ", {}),
        ("коефіцієнт кореляції", {"bold": True}),
        (" — міру лінійного або монотонного зв’язку між двома змінними X та Y.", {})
    ])

    add_diagram_to_doc(doc, s1, "Рис. 1. Інтерпретація знака та меж значень коефіцієнта кореляції")

    add_sub_heading(doc, "2. Оцінювання тісноти зв’язку за шкалою Чеддока")
    add_body_p(doc, [
        ("Абсолютне значення коефіцієнта кореляції |r| показує силу (тісноту) взаємозв’язку. У педагогічній та психологічній статистиці для словесної інтерпретації сили зв’язку традиційно використовують ", {}),
        ("шкалу Чеддока", {"bold": True}),
        (".", {})
    ])

    add_diagram_to_doc(doc, s2, "Рис. 2. Градація сили взаємозв’язку між змінними за шкалою Чеддока")

    add_sub_heading(doc, "3. Вибір методу та критичність оцінювання кореляцій")
    add_body_p(doc, [
        ("Для точного аналізу важливо правильно обрати тип коефіцієнта та критично перевірити отримане число на статистичну значущість.", {})
    ])

    add_diagram_to_doc(doc, s3, "Рис. 3. Три правила критичного аналізу кореляційних залежностей")

    add_callout(doc, [
        ("Пам’ятайте про третій (прихований) чинник: якщо в учнів 4-го класу виявлено високу кореляцію між швидкістю читання умови задачі (X) та балом за складання блок-схем (Y), це не означає, що читання саме по собі навчає програмуванню — обома показниками може керувати загальний рівень розвитку довільної уваги дитини.", {})
    ], fill_hex="FFF6EB", border_hex="C93400")

    # Етапи виконання самостійної роботи
    add_section_heading(doc, "Етапи виконання самостійної роботи")
    add_diagram_to_doc(doc, s4, "Рис. 4. Послідовність етапів виконання самостійної роботи № 12")

    # Інструкційна картка практичного завдання
    add_section_heading(doc, "Інструкційна картка практичного завдання")
    add_body_p(doc, [
        ("Умова завдання: ", {"bold": True, "color": DARK_BLUE}),
        ("для порівняння результатів двох методик оцінювання логіко-алгоритмічних умінь учнів 4-го класу (n = 10) зафіксовано бали за автоматизованим онлайн-тестом (X) та бали за практичним творчим завданням (Y). Вихідні пари значень (X; Y): ", {}),
        ("(6; 5), (7; 7), (8; 7), (9; 8), (10; 10), (7; 6), (11; 10), (8; 9), (12; 11), (9; 8)", {"bold": True}),
        (". Виконайте порівняльний кореляційний аналіз у табличному процесорі за кроками (табл. 1).", {})
    ])

    add_styled_table(
        doc,
        headers=["Крок", "Дія студента", "Команда / формула у табличному процесорі", "Очікуваний результат"],
        rows=[
            [
                "1",
                "Внести дані 10 учнів у стовпці A (ПІБ/№), B (Тест X), C (Практика Y).",
                "B1: Тест (X); C1: Практика (Y);\nB2:C11 — числові бали",
                "Сформовано таблицю первинних даних (n = 10)."
            ],
            [
                "2",
                "Обчислити коефіцієнт лінійної кореляції Пірсона (r).",
                "=CORREL(B2:B11; C2:C11)\nабо =PEARSON(B2:B11; C2:C11)",
                "Отримано r ≈ 0,947 (прямий дуже високий зв’язок)."
            ],
            [
                "3",
                "Присвоїти рангам значень X та Y порядкові номери у стовпцях D та E для розрахунку коефіцієнта Спірмена.",
                "У D2: =RANK.AVG(B2; $B$2:$B$11; 1)\nУ E2: =RANK.AVG(C2; $C$2:$C$11; 1)",
                "Отримано зв’язані ранги для обох рядів обчислень."
            ],
            [
                "4",
                "Обчислити ранговий коефіцієнт кореляції Спірмена (ρ) як кореляцію Пірсона між рангами.",
                "=CORREL(D2:D11; E2:E11)",
                "Отримано ρ ≈ 0,945 (підтверджено стійкість зв’язку)."
            ],
            [
                "5",
                "Перевірити статистичну значущість (t-статистику Стьюдента для r при df = n − 2 = 8).",
                "=B13*SQRT(8)/SQRT(1-B13^2)\n(де B13 — комірка зі значенням r)",
                "t_емп ≈ 8,34 > t_крит = 2,31 (при α = 0,05); зв’язок значущий."
            ],
            [
                "6",
                "Побудувати кореляційне поле (точкову діаграму) з лінією тренду.",
                "Виділити B1:C11 → Вставка → Точкова діаграма → Додати лінію тренду",
                "Наочно відображено зростаючу лінійну залежність."
            ],
        ],
        col_widths_cm=[1.4, 4.7, 5.6, 4.8],
        cmd_cols={2},
        center_cols={0},
    )

    # Завдання на заповнення таблиці
    add_section_heading(doc, "Завдання на заповнення зведеної таблиці")
    add_body_p(doc, [
        ("За результатами виконаних обчислень заповніть підсумкову таблицю (табл. 2) та використайте її для підготовки аналітичного слайда презентації.", {})
    ])

    add_styled_table(
        doc,
        headers=["Показник порівняння", "Отримане значення", "Інтерпретація результату"],
        rows=[
            ["Коефіцієнт лінійної кореляції Пірсона (r)", "0,947", "Прямий, дуже високий зв’язок (за шкалою Чеддока 0,9–0,99)."],
            ["Коефіцієнт рангової кореляції Спірмена (ρ)", "0,945", "Підтверджує монотонну узгодженість результатів обох методик."],
            ["Критичне значення r_крит (n = 10, α = 0,05)", "0,632", "Оскільки |r| = 0,947 > 0,632, кореляція статистично значуща."],
            ["Педагогічний висновок", "Узгодженість висока", "Результати автоматизованого тесту надійно узгоджуються з практичною роботою."],
        ],
        col_widths_cm=[5.2, 3.6, 7.7],
        center_cols={1},
    )

    # Вимоги до створення та оформлення презентації
    add_section_heading(doc, "Вимоги до створення та оформлення презентації")
    add_body_p(doc, [
        ("За підсумками виконаної роботи студент готує мультимедійну презентацію обсягом ", {}),
        ("7–9 слайдів", {"bold": True}),
        (" (рекомендована структура наведена у табл. 3).", {})
    ])

    add_styled_table(
        doc,
        headers=["Слайд", "Назва слайда", "Обов’язковий зміст"],
        rows=[
            ["1", "Титульний слайд", "Назва закладу освіти, тема самостійної роботи № 12, ПІБ студента, група, рік."],
            ["2", "Мета та завдання", "Мета дослідження, об’єкт порівняння (два набори результатів обчислень) та гіпотеза."],
            ["3", "Теоретична довідка", "Сутність коефіцієнтів Пірсона та Спірмена, шкала оцінювання сили зв’язку Чеддока."],
            ["4", "Вихідні дані обчислень", "Акуратно оформлена таблиця вхідних показників X та Y для досліджуваної групи учнів."],
            ["5", "Результати розрахунків в Excel", "Скриншот робочого аркуша з формулами CORREL, RANK.AVG та зведеними показниками r і ρ."],
            ["6", "Візуалізація (кореляційне поле)", "Точкова діаграма розсіювання з лінією тренду та підписаними осями координат."],
            ["7", "Критична оцінка та висновки", "Перевірка значущості (|r| > r_крит), застереження щодо хибних кореляцій, практичні поради вчителю."],
        ],
        col_widths_cm=[1.6, 4.7, 10.2],
        center_cols={0},
    )

    add_callout(doc, [
        ("Поради щодо дизайну слайдів: дотримуйтеся правила «1 слайд — 1 ключова думка», використовуйте контрастний шрифт без засічок (кегль основного тексту не менше 18–20 pt), уникайте суцільних абзаців тексту та обов’язково підписуйте осі X і Y на діаграмі розсіювання.", {})
    ], fill_hex="F2F8F4", border_hex="248A3D")

    # Теоретичні питання для самоперевірки
    add_section_heading(doc, "Теоретичні питання для самоперевірки")
    self_check = [
        "Яку задачу педагогічного дослідження розв’язує порівняння двох рядів обчислень за допомогою коефіцієнта кореляції?",
        "Чому значення коефіцієнта кореляції не може бути більшим за +1 або меншим за −1?",
        "Як інтерпретувати від’ємний коефіцієнт кореляції r = −0,78 на прикладі навчання інформатики?",
        "У чому полягає принципова різниця між коефіцієнтом Пірсона та коефіцієнтом Спірмена?",
        "Як за допомогою функції CORREL перевірити узгодженість двох серій вимірювань у MS Excel?",
        "Чому на малій вибірці учнів (n < 15) недостатньо подивитися лише на величину r без порівняння з r_крит?",
        "Наведіть приклад можливої хибної кореляції у шкільній практиці та поясніть роль третього чинника.",
    ]
    for q in self_check:
        add_list_item(doc, q, "List Number")

    # Критерії оцінювання
    add_section_heading(doc, "Критерії оцінювання")
    add_styled_table(
        doc,
        headers=["Складова роботи", "Показники якості виконання", "Макс. бал"],
        rows=[
            [
                "Теоретична підготовка",
                "Повнота та точність письмових відповідей на питання для опрацювання, вільне володіння поняттями кореляційного аналізу.",
                "3"
            ],
            [
                "Розрахунки у табличному процесорі",
                "Правильність застосування формул CORREL, RANK.AVG, обчислення r Пірсона, ρ Спірмена та перевірка значущості.",
                "4"
            ],
            [
                "Критична інтерпретація",
                "Коректна оцінка сили зв’язку за шкалою Чеддока, обґрунтований педагогічний висновок без підміни кореляції причинно-наслідковим зв’язком.",
                "2"
            ],
            [
                "Якість і захист презентації",
                "Дотримання структури (7–9 слайдів), наочність діаграми розсіювання, культура оформлення та впевнені відповіді під час захисту.",
                "3"
            ],
            [
                "Разом",
                "Максимальна сума балів за самостійну роботу № 12",
                "12"
            ],
        ],
        col_widths_cm=[4.5, 9.5, 2.5],
        center_cols={2},
    )

    out_docx = "Самостійна_робота_12_Коефіцієнт_кореляції.docx"
    doc.save(out_docx)
    print(f"Успішно створено документ: {out_docx}")


if __name__ == "__main__":
    build_independent_work_12_docx()