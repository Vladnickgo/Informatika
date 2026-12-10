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


def draw_card(ax, x, y, w, h, title, body, accent="#0071E3", title_size=11.8, body_size=10.5):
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


def make_schema_1_variables():
    fig, ax = plt.subplots(figsize=(12.2, 3.8))
    ax.set_xlim(0, 12.2)
    ax.set_ylim(0, 3.8)
    ax.axis("off")

    ax.text(
        6.1, 3.50, "Структура лінійної регресійної моделі у педагогічному дослідженні",
        ha="center", va="center", fontsize=14.5, fontweight="bold", color="#1D1D1F"
    )

    cards = [
        (
            "Незалежна змінна (X)",
            "Фактор-предиктор:\nкількість хвилин тренування\nу середовищі ScratchJr\nабо на клавіатурному тренажері.",
            "#0071E3"
        ),
        (
            "Рівняння регресії",
            "ŷ = b₀ + b₁ · X\nЛінійне правило зв'язку,\nпобудоване методом\nнайменших квадратів (МНК).",
            "#6E30A8"
        ),
        (
            "Залежна змінна (Y)",
            "Прогнозований результат:\nочікуваний тестовий бал\nучня 3–4 класу\nз інформатики.",
            "#248A3D"
        ),
    ]

    w, h = 3.60, 2.50
    gap = 0.42
    start_x = 0.28
    y = 0.38

    for idx, (title, body, col) in enumerate(cards):
        x = start_x + idx * (w + gap)
        draw_card(ax, x, y, w, h, title, body, accent=col, title_size=12.0, body_size=10.5)
        if idx < len(cards) - 1:
            ax.annotate(
                "", xy=(x + w + gap - 0.06, y + h / 2),
                xytext=(x + w + 0.06, y + h / 2),
                arrowprops=dict(arrowstyle="->", lw=2.0, color="#86868B"),
                zorder=5
            )

    return save_diagram(fig, "pz17_schema_1_variables")


def make_schema_2_quality():
    fig, ax = plt.subplots(figsize=(11.8, 4.1))
    ax.set_xlim(0, 11.8)
    ax.set_ylim(0, 4.1)
    ax.axis("off")

    ax.text(
        5.9, 3.82, "Показники якості та точності регресійної моделі",
        ha="center", va="center", fontsize=14.5, fontweight="bold", color="#1D1D1F"
    )

    cards = [
        (
            "Кутовий коефіцієнт (b₁)",
            "Показує, на скільки балів зміниться\nуспішність Y при збільшенні\nчасу занять X на 1 одиницю.",
            "#0071E3"
        ),
        (
            "Вільний член (b₀)",
            "Теоретичний початковий рівень Y\nза нульового значення фактора X\n(точка перетину з віссю OY).",
            "#6E30A8"
        ),
        (
            "Коефіцієнт детермінації (R²)",
            "Частка варіації оцінок Y (від 0 до 1),\nщо пояснюється впливом фактора X.\nПри R² ≥ 0,5 модель придатна для прогнозу.",
            "#248A3D"
        ),
        (
            "Межі прогнозування",
            "Інтерполяція — прогноз усередині\nдіапазону даних (надійна).\nЕкстраполяція — вихід за межі (ризикована).",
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
        draw_card(ax, x, y, w, h, title, body, accent=col, title_size=12.2, body_size=10.5)

    return save_diagram(fig, "pz17_schema_2_quality")


def make_schema_3_levels():
    fig, ax = plt.subplots(figsize=(12.2, 3.8))
    ax.set_xlim(0, 12.2)
    ax.set_ylim(0, 3.8)
    ax.axis("off")

    ax.text(
        6.1, 3.50, "Структура різнорівневих завдань практичної роботи (25–30 хв)",
        ha="center", va="center", fontsize=14.5, fontweight="bold", color="#1D1D1F"
    )

    levels = [
        (
            "Рівень 1. Репродуктивний",
            "Теоретичний бліц-контроль:\nзаповнення таблиці ключових\nтермінів та параметрів регресії\n(5 запитань — до 3 балів).",
            "#0071E3"
        ),
        (
            "Рівень 2. Алгоритмічний",
            "Побудова моделі в Excel:\nрозрахунок b₀, b₁, R² та\nточковий прогноз успішності\n(за кроками — до 5 балів).",
            "#248A3D"
        ),
        (
            "Рівень 3. Аналітичний",
            "Педагогічне моделювання:\nпобудова лінії тренду, оцінка\nмеж прогнозу та звіт\n(до 4 балів).",
            "#C93400"
        ),
    ]

    w, h = 3.60, 2.50
    gap = 0.42
    start_x = 0.28
    y = 0.38

    for idx, (title, body, col) in enumerate(levels):
        x = start_x + idx * (w + gap)
        draw_card(ax, x, y, w, h, title, body, accent=col, title_size=11.6, body_size=10.5)
        if idx < len(levels) - 1:
            ax.annotate(
                "", xy=(x + w + gap - 0.06, y + h / 2),
                xytext=(x + w + 0.06, y + h / 2),
                arrowprops=dict(arrowstyle="->", lw=2.0, color="#86868B"),
                zorder=5
            )

    return save_diagram(fig, "pz17_schema_3_levels")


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


def build_practical_docx():
    s1 = make_schema_1_variables()
    s2 = make_schema_2_quality()
    s3 = make_schema_3_levels()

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
    r_t = p_title.add_run("ПРАКТИЧНЕ ЗАНЯТТЯ № 17")
    set_run_font(r_t, size=14, bold=True, color=DARK_BLUE)

    p_topic = doc.add_paragraph()
    p_topic.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_topic.paragraph_format.space_after = Pt(8)
    r_tp = p_topic.add_run("Тема: Регресійний аналіз: прогнозування значень залежної змінної.")
    set_run_font(r_tp, size=14, bold=True, color=TEXT_DARK)

    add_body_p(doc, [
        ("Мета: ", {"bold": True, "color": DARK_BLUE}),
        ("ознайомити студентів із сутністю простого лінійного регресійного аналізу та методикою прогнозування значень залежної змінної за даними педагогічного спостереження; розвивати вміння встановлювати причинно-наслідкові залежності, будувати рівняння регресії засобами табличного процесора та прогнозувати навчальні результати учнів початкової школи; виховувати відповідальність за обґрунтованість і коректність статистичних прогнозів у науковому дослідженні.", {})
    ])

    add_section_heading(doc, "Обладнання та програмне забезпечення")
    add_numbered_paren(doc, 1, "Інструкційні картки з алгоритмом побудови регресійної моделі та варіантами педагогічних даних.")
    add_numbered_paren(doc, 2, "Персональні комп’ютери або ноутбуки з табличним процесором (MS Excel / LibreOffice Calc).")
    add_numbered_paren(doc, 3, "Мультимедійний проектор для демонстрації діаграм розсіювання та ліній тренду.")

    add_section_heading(doc, "Література")
    sources = [
        "Дубасенюк О. А. Методологія та методи науково-педагогічного дослідження. Житомир : Полісся, 2016. 256 с.",
        "Лаппо В. В. Основи педагогічних досліджень. Івано-Франківськ : НАІР, 2016. 284 с.",
        "Сисоєва С. О., Кристопчук Т. Є. Методологія науково-педагогічних досліджень. Рівне : Волинські обереги, 2013. 360 с.",
    ]
    for src in sources:
        add_list_item(doc, src, "List Number")

    add_section_heading(doc, "Теоретичні відомості")

    add_sub_heading(doc, "1. Сутність регресійного аналізу та відмінність від кореляції")
    add_body_p(doc, [
        ("Якщо кореляційний аналіз відповідає на запитання, наскільки тісно пов’язані дві ознаки (наприклад, час виконання тренувальних вправ на клавіатурі та швидкість набору тексту учнями 4-го класу), то ", {}),
        ("регресійний аналіз", {"bold": True}),
        (" дозволяє записати цей зв’язок у вигляді математичної формули й обчислити очікуване значення однієї змінної за відомим значенням іншої. У педагогічному експерименті змінну-причину називають ", {}),
        ("незалежною змінною (предиктором X)", {"bold": True}),
        (", а змінну-наслідок, яку ми прогнозуємо, — ", {}),
        ("залежною змінною (відгуком Y)", {"bold": True}),
        (".", {})
    ])

    add_diagram_to_doc(doc, s1, "Рис. 1. Компоненти простої лінійної регресійної моделі у педагогіці")

    add_sub_heading(doc, "2. Рівняння простої лінійної регресії та зміст його коефіцієнтів")
    add_body_p(doc, [
        ("Найчастіше в психолого-педагогічних дослідженнях використовують модель ", {}),
        ("простої лінійної регресії", {"bold": True}),
        (", яка має вигляд: ", {}),
        ("ŷ = b₀ + b₁ · X", {"bold": True}),
        (", де ŷ — прогнозоване значення залежної змінної; ", {}),
        ("b₀ (вільний член)", {"bold": True}),
        (" — теоретичне значення Y при X = 0; ", {}),
        ("b₁ (коефіцієнт регресії)", {"bold": True}),
        (" — показник, який демонструє, на скільки одиниць у середньому зміниться Y, якщо фактор X збільшити на одну одиницю. Якщо b₁ > 0, залежність пряма (зі зростанням часу тренувань зростає тестовий бал); якщо b₁ < 0 — обернена (зі збільшенням кількості тренувань зменшується кількість помилок).", {})
    ])

    add_sub_heading(doc, "3. Оцінювання точності моделі та межі педагогічного прогнозу")
    add_body_p(doc, [
        ("Перш ніж використовувати рівняння регресії для прогнозування, дослідник перевіряє якість побудованої моделі за допомогою ", {}),
        ("коефіцієнта детермінації R²", {"bold": True}),
        (" (квадрата коефіцієнта кореляції Пірсона). Він набуває значень від 0 до 1 (або від 0% до 100%) і показує, яка частка змін залежної змінної Y зумовлена саме фактором X, а не випадковими обставинами.", {})
    ])

    add_diagram_to_doc(doc, s2, "Рис. 2. Критерії оцінювання якості регресійної моделі та правила прогнозування")

    add_sub_heading(doc, "4. Автоматизація регресійних розрахунків у табличному процесорі")
    add_body_p(doc, [
        ("У середовищі MS Excel або LibreOffice Calc параметри лінійної регресії обчислюють без складних ручних підрахунків за допомогою вбудованих статистичних функцій (якщо значення X містяться в діапазоні ", {}),
        ("A2:A11", {"font": "Consolas", "color": CMD_RED, "size": 13}),
        (", а значення Y — у ", {}),
        ("B2:B11", {"font": "Consolas", "color": CMD_RED, "size": 13}),
        ("): ", {}),
        ("=SLOPE(B2:B11; A2:A11)", {"font": "Consolas", "color": CMD_RED, "size": 13}),
        (" повертає коефіцієнт нахилу b₁; ", {}),
        ("=INTERCEPT(B2:B11; A2:A11)", {"font": "Consolas", "color": CMD_RED, "size": 13}),
        (" — вільний член b₀; ", {}),
        ("=RSQ(B2:B11; A2:A11)", {"font": "Consolas", "color": CMD_RED, "size": 13}),
        (" — коефіцієнт детермінації R²; ", {}),
        ("=FORECAST.LINEAR(x_нове; B2:B11; A2:A11)", {"font": "Consolas", "color": CMD_RED, "size": 13}),
        (" — прогнозоване значення ŷ для нового значення фактора x_нове.", {})
    ])

    add_callout(doc, [
        ("Відповідальність дослідника: ніколи не будуйте прогноз далеко за межами досліджуваного діапазону (екстраполяція). Якщо ви вивчали залежність балів від тривалості додаткових занять від 10 до 50 хвилин, формула не може передбачити результат при 300 хвилинах, адже в молодших школярів настане втома й продуктивність знизиться.", {})
    ], fill_hex="FFF6EB", border_hex="C93400")

    add_section_heading(doc, "Покроковий алгоритм виконання різнорівневих завдань")
    add_body_p(doc, [
        ("Загальна тривалість виконання практичної частини заняття становить ", {}),
        ("25–30 хвилин", {"bold": True}),
        (". Студент послідовно виконує завдання трьох рівнів складності та фіксує результати у звіті.", {})
    ])

    add_diagram_to_doc(doc, s3, "Рис. 3. Розподіл завдань практичного заняття № 17 за рівнями складності")

    add_sub_heading(doc, "Рівень 1. Репродуктивний (теоретичний самоконтроль)")
    add_body_p(doc, [
        ("Заповніть праву колонку таблиці 1, давши стислі та точні відповіді на 5 контрольних запитань на основі теоретичних відомостей.", {})
    ])

    add_styled_table(
        doc,
        headers=["№", "Контрольне запитання", "Відповідь студента (заповнити)"],
        rows=[
            ["1", "У чому полягає головне призначення регресійного аналізу в педагогічному дослідженні?", ""],
            ["2", "Як у рівнянні ŷ = b₀ + b₁·X позначають незалежну та залежну змінні?", ""],
            ["3", "Що означає додатне (b₁ > 0) та від’ємне (b₁ < 0) значення кутового коефіцієнта регресії?", ""],
            ["4", "Який показник характеризує частку варіації результату Y, пояснену фактором X, та в яких межах він змінюється?", ""],
            ["5", "Чим інтерполяція відрізняється від екстраполяції під час прогнозування навчальних досягнень учнів?", ""],
        ],
        col_widths_cm=[1.3, 8.2, 7.0],
        center_cols={0},
    )

    add_sub_heading(doc, "Рівень 2. Алгоритмічний (побудова регресійної моделі в табличному процесорі)")
    add_body_p(doc, [
        ("Умова завдання: ", {"bold": True, "color": DARK_BLUE}),
        ("вчитель інформатики дослідив, як кількість хвилин щотижневої роботи учнів 4-го класу на інтерактивному тренажері алгоритмів (X) впливає на бал за підсумкову контрольну роботу (Y). Дані 10 учнів наведено у парі (X; Y): ", {}),
        ("(10; 5), (15; 6), (20; 7), (25; 7), (30; 8), (35; 9), (40; 9), (45; 10), (50; 11), (55; 11)", {"bold": True}),
        (". Виконайте побудову моделі та розрахунок прогнозу за кроками (табл. 2).", {})
    ])

    add_styled_table(
        doc,
        headers=["Крок", "Зміст операції", "Формула / дія в Excel (Calc)", "Очікуваний результат"],
        rows=[
            [
                "1",
                "Ввести дані 10 учнів у два стовпці: X (хвилини) — у A2:A11, Y (бали) — у B2:B11.",
                "A1: Час (X); B1: Бал (Y);\nA2:B11 — числові дані",
                "Підготовлено таблицю спостережень (N = 10)."
            ],
            [
                "2",
                "Обчислити кутовий коефіцієнт регресії b₁ (приріст бала на 1 хв тренування).",
                "=SLOPE(B2:B11; A2:A11)",
                "b₁ ≈ 0,136 бала/хв (додатний зв'язок)."
            ],
            [
                "3",
                "Обчислити вільний член b₀ рівняння регресії.",
                "=INTERCEPT(B2:B11; A2:A11)",
                "b₀ ≈ 3,87 бала."
            ],
            [
                "4",
                "Записати рівняння лінійної регресії у вигляді формули.",
                "ŷ = 3,87 + 0,136 · X",
                "Сформовано математичну модель залежності."
            ],
            [
                "5",
                "Обчислити коефіцієнт детермінації R² для перевірки якості моделі.",
                "=RSQ(B2:B11; A2:A11)",
                "R² ≈ 0,979 (97,9% варіації балів пояснюється часом X)."
            ],
            [
                "6",
                "Спрогнозувати бал учня, який тренуватиметься 32 хв (інтерполяція) та 48 хв.",
                "=FORECAST.LINEAR(32; B2:B11; A2:A11)\n=FORECAST.LINEAR(48; B2:B11; A2:A11)",
                "При X = 32 хв: ŷ ≈ 8,2 бала;\nпри X = 48 хв: ŷ ≈ 10,4 бала."
            ],
        ],
        col_widths_cm=[1.4, 4.8, 5.5, 4.8],
        cmd_cols={2},
        center_cols={0},
    )

    add_sub_heading(doc, "Рівень 3. Творчо-аналітичний (візуалізація тренду та педагогічний прогноз)")
    add_body_p(doc, [
        ("На основі даних Рівня 2 побудуйте графічну модель залежності та виконайте аналітичне узагальнення результатів за такими пунктами:", {})
    ])
    lvl3_steps = [
        "Виділіть діапазон A1:B11 у табличному процесорі та побудуйте точкову діаграму розсіювання (Вставка → Діаграми → Точкова).",
        "Додайте до точок лінійну лінію тренду, увімкнувши відображення рівняння регресії та величини вірогідності апроксимації R² безпосередньо на полі діаграми.",
        "Перевірте, чи коректно робити прогноз за отриманою формулою для X = 100 хв (обґрунтуйте з позицій вікової фізіології молодших школярів та статистичних обмежень екстраполяції).",
        "Заповніть підсумкову картку аналізу результатів (табл. 3) та сформулюйте методичну рекомендацію для вчителя інформатики початкової школи.",
    ]
    for st in lvl3_steps:
        add_list_item(doc, st, "List Number")

    add_styled_table(
        doc,
        headers=["Аналітичний показник", "Отримане значення", "Педагогічна інтерпретація"],
        rows=[
            ["Рівняння лінійної регресії", "ŷ = 3,87 + 0,136 · X", "Кожні додаткові 10 хв тренування підвищують результат у середньому на 1,36 бала."],
            ["Коефіцієнт детермінації (R²)", "0,979 (97,9%)", "Висока точність моделі; час занять є визначальним фактором успіху."],
            ["Прогноз при X = 32 хв", "8,2 бала (достатній рівень)", "Надійний прогноз (інтерполяція всередині діапазону 10–55 хв)."],
            ["Оцінка прогнозу при X = 100 хв", "17,5 бала (некоректно)", "Екстраполяція виходить за межі 12-бальної шкали та не враховує втому учня."],
        ],
        col_widths_cm=[4.8, 4.5, 7.2],
        center_cols=set(),
    )

    add_section_heading(doc, "Критерії оцінювання")
    add_styled_table(
        doc,
        headers=["Рівень завдання", "Критерії оцінювання навчальних досягнень студента", "Макс. бал"],
        rows=[
            [
                "Рівень 1 (репродуктивний)",
                "Правильність, повнота та точність заповнення таблиці з 5 теоретичних запитань (по 0,6 бала за кожну правильну відповідь).",
                "3"
            ],
            [
                "Рівень 2 (алгоритмічний)",
                "Безпомилкове введення вихідних даних, коректне застосування функцій SLOPE, INTERCEPT, RSQ, FORECAST.LINEAR та точність прогнозування.",
                "5"
            ],
            [
                "Рівень 3 (творчо-аналітичний)",
                "Грамотна побудова точкової діаграми з лінією тренду, заповнення аналітичної таблиці, обґрунтування меж екстраполяції та педагогічний висновок.",
                "4"
            ],
            [
                "Разом",
                "Максимальна сума балів за практичне заняття № 17",
                "12"
            ],
        ],
        col_widths_cm=[4.5, 9.5, 2.5],
        center_cols={2},
    )

    add_section_heading(doc, "Форма звітності")
    add_body_p(doc, [
        ("Студент подає оформлений звіт про виконання практичного заняття № 17 у електронному (файл ", {}),
        ("DOCX/PDF", {"font": "Consolas", "color": CMD_RED, "size": 13}),
        (" + книга електронних таблиць ", {}),
        ("XLSX/ODS", {"font": "Consolas", "color": CMD_RED, "size": 13}),
        (") або письмовому вигляді. Звіт має містити: назву й тему практичного заняття, заповнену таблицю відповідей Рівня 1, таблицю розрахунків та прогнозування Рівня 2, скриншот точкової діаграми з лінією тренду, заповнену аналітичну таблицю Рівня 3 та підсумковий педагогічний висновок щодо коректності побудованого прогнозу.", {})
    ])

    out_docx = "Практичне_заняття_17_Регресійний_аналіз.docx"
    doc.save(out_docx)
    print(f"Успішно створено документ: {out_docx}")
    print(f"Схеми збережено у папці output/: {s1}, {s2}, {s3} (та відповідні .svg)")


if __name__ == "__main__":
    build_practical_docx()