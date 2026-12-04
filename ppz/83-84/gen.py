import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


# ==============================================================================
# 1. НАЛАШТУВАННЯ MATPLOTLIB ДЛЯ ГЕНЕРАЦІЇ СХЕМ (SVG + PNG)
# ==============================================================================

plt.rcParams["svg.fonttype"] = "none"
plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial", "Helvetica"]

OUT_DIR = "output"
os.makedirs(OUT_DIR, exist_ok=True)


def save_diagram(fig, name):
    png_path = os.path.join(OUT_DIR, f"{name}.png")
    svg_path = os.path.join(OUT_DIR, f"{name}.svg")
    fig.savefig(png_path, dpi=220, bbox_inches="tight", pad_inches=0.15, facecolor="white")
    fig.savefig(svg_path, bbox_inches="tight", pad_inches=0.15, facecolor="white")
    plt.close(fig)
    return png_path


def draw_rounded_card(ax, x, y, w, h, facecolor="#F5F5F7", edgecolor="#E5E5EA", lw=1.4, rounding=0.20):
    card = patches.FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0.0,rounding_size={rounding}",
        facecolor=facecolor,
        edgecolor=edgecolor,
        linewidth=lw,
        zorder=2,
    )
    ax.add_patch(card)
    return card


def generate_all_diagrams():
    paths = {}

    # --------------------------------------------------------------------------
    # СХЕМА 1: Класифікація та дидактичні функції мультимедійних ресурсів
    # --------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(16, 6.2))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 6.2)
    ax.axis("off")

    ax.text(
        8.0, 5.75,
        "Типи мультимедійних ресурсів у початковій школі",
        ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F"
    )
    ax.text(
        8.0, 5.33,
        "Поєднання візуального, слухового та інтерактивного каналів сприйняття учнів 1–4 класів",
        ha="center", va="center", fontsize=11.5, color="#86868B"
    )

    cards_1 = [
        {
            "tag": "ГРАФІКА",
            "color": "#0071E3",
            "title": "Навчальна графіка",
            "lines": [
                "• Схеми та інфографіка",
                "• Ілюстрації до правил",
                "• Образна опора пам'яті",
                "• Формати: PNG, SVG, JPG",
            ],
            "footer": "Зоровий канал сприйняття",
        },
        {
            "tag": "АУДІО",
            "color": "#248A3D",
            "title": "Аудіосупровід",
            "lines": [
                "• Аудіодиктанти з мови",
                "• Казки та звукові загадки",
                "• Музичні фізкультхвилинки",
                "• Формати: MP3, WAV",
            ],
            "footer": "Слуховий канал сприйняття",
        },
        {
            "tag": "ВІДЕО",
            "color": "#C93400",
            "title": "Навчальне відео",
            "lines": [
                "• Скринкасти програм",
                "• Анімовані алгоритми",
                "• Відеодосліди з «ЯДС»",
                "• Формат: MP4 (до 5 хв)",
            ],
            "footer": "Комплексний аудіовізуальний вплив",
        },
        {
            "tag": "ІНТЕРАКТИВ",
            "color": "#6E30A8",
            "title": "Інтерактивні плакати",
            "lines": [
                "• Мітки з підказками",
                "• Вбудовані мінітести",
                "• Самостійна навігація",
                "• Сервіси: Genially, Canva",
            ],
            "footer": "Активна взаємодія учня",
        },
    ]

    margin_x = 0.35
    gap_x = 0.30
    card_w = (16.0 - 2 * margin_x - 3 * gap_x) / 4.0
    card_y = 0.40
    card_h = 4.50

    for idx, c in enumerate(cards_1):
        cx = margin_x + idx * (card_w + gap_x)
        draw_rounded_card(ax, cx, card_y, card_w, card_h)

        # Кольоровий бейдж категорії
        badge_w = card_w - 0.44
        badge_h = 0.38
        badge_x = cx + 0.22
        badge_y = card_y + card_h - 0.56
        draw_rounded_card(
            ax, badge_x, badge_y, badge_w, badge_h,
            facecolor=c["color"], edgecolor=c["color"], lw=0, rounding=0.14
        )
        ax.text(
            cx + card_w / 2.0, badge_y + badge_h / 2.0,
            c["tag"], ha="center", va="center", fontsize=11.5, fontweight="bold", color="#FFFFFF", zorder=3
        )

        # Заголовок картки
        ax.text(
            cx + card_w / 2.0, badge_y - 0.38,
            c["title"], ha="center", va="center", fontsize=13, fontweight="bold", color="#1D1D1F", zorder=3
        )

        # Розділювач
        ax.plot(
            [cx + 0.22, cx + card_w - 0.22],
            [badge_y - 0.68, badge_y - 0.68],
            color="#E5E5EA", linewidth=1.2, zorder=3
        )

        # Пункти опису
        start_y = badge_y - 1.05
        for line_idx, line_text in enumerate(c["lines"]):
            ax.text(
                cx + 0.24, start_y - line_idx * 0.44,
                line_text, ha="left", va="center", fontsize=11.5, color="#1D1D1F", zorder=3
            )

        # Нижня примітка
        ax.text(
            cx + card_w / 2.0, card_y + 0.32,
            c["footer"], ha="center", va="center", fontsize=11, color="#86868B", zorder=3
        )

    paths["types"] = save_diagram(fig, "schema_1_multimedia_types")

    # --------------------------------------------------------------------------
    # СХЕМА 2: Ергономічні та санітарні вимоги до мультимедіа в 1–4 класах
    # --------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(16, 5.8))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 5.8)
    ax.axis("off")

    ax.text(
        8.0, 5.35,
        "Ергономічні та санітарні вимоги до мультимедіа в 1–4 класах",
        ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F"
    )
    ax.text(
        8.0, 4.93,
        "Збереження зору, слуху та стійкої концентрації уваги молодших школярів",
        ha="center", va="center", fontsize=11.5, color="#86868B"
    )

    rules = [
        {
            "x": 0.35, "y": 2.55,
            "color": "#0071E3",
            "metric": "10–15 хв",
            "sub": "за урок",
            "title": "Тривалість роботи з екраном",
            "desc": "Відповідно до Санітарного регламенту\nдля учнів 1–4 класів (у 1 класі — до 10 хв)"
        },
        {
            "x": 8.20, "y": 2.55,
            "color": "#248A3D",
            "metric": "3–5 хв",
            "sub": "1 ролик",
            "title": "Принцип мікронавчання у відео",
            "desc": "Один відеофрагмент розкриває лише одну\nмікротему без зайвих деталей і реклами"
        },
        {
            "x": 0.35, "y": 0.30,
            "color": "#C93400",
            "metric": "≥ 20 pt",
            "sub": "кегль",
            "title": "Читабельність тексту на слайдах",
            "desc": "Шрифти без засічок (Arial, Verdana),\nвисокий контраст, не більше 5–6 рядків"
        },
        {
            "x": 8.20, "y": 0.30,
            "color": "#6E30A8",
            "metric": "60–70%",
            "sub": "гучність",
            "title": "Комфортний звуковий супровід",
            "desc": "Чітка дикція вчителя у середньому темпі,\nбез різких звукових ефектів і фонового шуму"
        },
    ]

    cw2 = 7.45
    ch2 = 1.95
    for r in rules:
        draw_rounded_card(ax, r["x"], r["y"], cw2, ch2)

        # Лівий кольоровий індикатор показника
        bx = r["x"] + 0.22
        by = r["y"] + 0.22
        bw = 1.70
        bh = ch2 - 0.44
        draw_rounded_card(
            ax, bx, by, bw, bh,
            facecolor=r["color"], edgecolor=r["color"], lw=0, rounding=0.16
        )
        ax.text(
            bx + bw / 2.0, by + bh * 0.62,
            r["metric"], ha="center", va="center", fontsize=14, fontweight="bold", color="#FFFFFF", zorder=3
        )
        ax.text(
            bx + bw / 2.0, by + bh * 0.28,
            r["sub"], ha="center", va="center", fontsize=11.5, color="#FFFFFF", zorder=3
        )

        # Текстовий блок праворуч
        tx = bx + bw + 0.28
        ax.text(
            tx, r["y"] + ch2 - 0.48,
            r["title"], ha="left", va="center", fontsize=13, fontweight="bold", color="#1D1D1F", zorder=3
        )
        ax.text(
            tx, r["y"] + 0.72,
            r["desc"], ha="left", va="center", fontsize=11.5, color="#1D1D1F", linespacing=1.35, zorder=3
        )

    paths["ergonomics"] = save_diagram(fig, "schema_2_ergonomics_rules")

    # --------------------------------------------------------------------------
    # СХЕМА 3: Етапи створення авторського мультимедійного ресурсу
    # --------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(16, 4.6))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 4.6)
    ax.axis("off")

    ax.text(
        8.0, 4.15,
        "Етапи створення авторського мультимедійного ресурсу",
        ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F"
    )
    ax.text(
        8.0, 3.73,
        "Послідовність дій учителя під час підготовки цифрового контенту до уроку",
        ha="center", va="center", fontsize=11.5, color="#86868B"
    )

    steps = [
        ("Етап 1", "#0071E3", "Мета і тема", "Визначення віку\nучнів та навчальних\nцілей уроку"),
        ("Етап 2", "#248A3D", "Сценарій", "Написання тексту,\nдобір ілюстрацій\nта звукових ефектів"),
        ("Етап 3", "#C93400", "Виробництво", "Верстка плаката,\nзапис голосу або\nмонтаж відеоряду"),
        ("Етап 4", "#6E30A8", "Перевірка", "Тестування звуку,\nчитабельності та\nтривалості показу"),
        ("Етап 5", "#C4001D", "Інтеграція", "Вбудовування в хід\nуроку та методичний\nсупровід учнів"),
    ]

    m3 = 0.30
    g3 = 0.44
    w3 = (16.0 - 2 * m3 - 4 * g3) / 5.0
    y3 = 0.40
    h3 = 2.90

    for i, (badge, col, title, body) in enumerate(steps):
        sx = m3 + i * (w3 + g3)
        draw_rounded_card(ax, sx, y3, w3, h3)

        # Верхній бейдж етапу
        bw3 = w3 - 0.36
        bh3 = 0.34
        bx3 = sx + 0.18
        by3 = y3 + h3 - 0.48
        draw_rounded_card(ax, bx3, by3, bw3, bh3, facecolor=col, edgecolor=col, lw=0, rounding=0.12)
        ax.text(
            sx + w3 / 2.0, by3 + bh3 / 2.0,
            badge, ha="center", va="center", fontsize=11.5, fontweight="bold", color="#FFFFFF", zorder=3
        )

        # Заголовок
        ax.text(
            sx + w3 / 2.0, by3 - 0.36,
            title, ha="center", va="center", fontsize=13, fontweight="bold", color="#1D1D1F", zorder=3
        )

        # Текст етапу
        ax.text(
            sx + w3 / 2.0, y3 + 0.92,
            body, ha="center", va="center", fontsize=11.5, color="#1D1D1F", linespacing=1.35, zorder=3
        )

        # Стрілка переходу до наступного етапу
        if i < len(steps) - 1:
            ax.annotate(
                "",
                xy=(sx + w3 + g3 - 0.05, y3 + h3 / 2.0),
                xytext=(sx + w3 + 0.05, y3 + h3 / 2.0),
                arrowprops=dict(arrowstyle="->", color="#86868B", lw=2.2, mutation_scale=16),
                zorder=4,
            )

    paths["pipeline"] = save_diagram(fig, "schema_3_creation_pipeline")

    # --------------------------------------------------------------------------
    # СХЕМА 4: Структура практичної роботи (три рівні завдань)
    # --------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(16, 5.2))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 5.2)
    ax.axis("off")

    ax.text(
        8.0, 4.75,
        "Різнорівневі практичні завдання (тривалість: 25–30 хв)",
        ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F"
    )
    ax.text(
        8.0, 4.33,
        "Поступовий перехід від створення інтерактивної графіки до аудіо- та відеомонтажу",
        ha="center", va="center", fontsize=11.5, color="#86868B"
    )

    levels = [
        {
            "tag": "РІВЕНЬ 1 • РЕПРОДУКТИВНИЙ",
            "color": "#248A3D",
            "title": "Інтерактивний плакат",
            "sub": "«Безпека за комп’ютером» (2 клас)",
            "bullets": [
                "• Середовище: Canva або Genially",
                "• 4 інтерактивні мітки з правилами",
                "• Файл: plakat_bezpeka.png + посилання",
            ],
            "score": "Максимальна оцінка: 4 бали",
        },
        {
            "tag": "РІВЕНЬ 2 • КОНСТРУКТИВНИЙ",
            "color": "#0071E3",
            "title": "Навчальний аудіодиктант",
            "sub": "«Весняна природа» (3 клас)",
            "bullets": [
                "• Середовище: Audacity",
                "• Запис голосу + паузи для письма",
                "• Шумозаглушення, файл .mp3",
            ],
            "score": "Максимальна оцінка: 4 бали",
        },
        {
            "tag": "РІВЕНЬ 3 • ТВОРЧИЙ",
            "color": "#C93400",
            "title": "Навчальне відео-пояснення",
            "sub": "«Що таке алгоритм?» (3–4 класи)",
            "bullets": [
                "• Середовище: Clipchamp / OpenShot",
                "• Скринкаст + титри + озвучення",
                "• Хронометраж 1,5–2 хв, файл .mp4",
            ],
            "score": "Максимальна оцінка: 4 бали",
        },
    ]

    m4 = 0.35
    g4 = 0.42
    w4 = (16.0 - 2 * m4 - 2 * g4) / 3.0
    y4 = 0.38
    h4 = 3.55

    for idx, lv in enumerate(levels):
        lx = m4 + idx * (w4 + g4)
        draw_rounded_card(ax, lx, y4, w4, h4)

        bw4 = w4 - 0.44
        bh4 = 0.36
        bx4 = lx + 0.22
        by4 = y4 + h4 - 0.54
        draw_rounded_card(ax, bx4, by4, bw4, bh4, facecolor=lv["color"], edgecolor=lv["color"], lw=0, rounding=0.14)
        ax.text(
            lx + w4 / 2.0, by4 + bh4 / 2.0,
            lv["tag"], ha="center", va="center", fontsize=11.5, fontweight="bold", color="#FFFFFF", zorder=3
        )

        ax.text(
            lx + w4 / 2.0, by4 - 0.36,
            lv["title"], ha="center", va="center", fontsize=13.5, fontweight="bold", color="#1D1D1F", zorder=3
        )
        ax.text(
            lx + w4 / 2.0, by4 - 0.70,
            lv["sub"], ha="center", va="center", fontsize=11.5, color="#86868B", zorder=3
        )

        ax.plot(
            [lx + 0.22, lx + w4 - 0.22],
            [by4 - 0.94, by4 - 0.94],
            color="#E5E5EA", linewidth=1.2, zorder=3
        )

        for b_i, b_txt in enumerate(lv["bullets"]):
            ax.text(
                lx + 0.26, by4 - 1.28 - b_i * 0.42,
                b_txt, ha="left", va="center", fontsize=11.5, color="#1D1D1F", zorder=3
            )

        ax.text(
            lx + w4 / 2.0, y4 + 0.30,
            lv["score"], ha="center", va="center", fontsize=11.5, fontweight="bold", color=lv["color"], zorder=3
        )

    paths["levels"] = save_diagram(fig, "schema_4_levels")
    return paths


# ==============================================================================
# 2. ДОПОМІЖНІ ФУНКЦІЇ ДЛЯ ФОРМАТУВАННЯ DOCX (PYTHON-DOCX)
# ==============================================================================

COLOR_PRIMARY = RGBColor(0x1F, 0x4E, 0x79)    # #1F4E79 темно-синій
COLOR_SECONDARY = RGBColor(0x2E, 0x75, 0xB6)  # #2E75B6 акцентний синій
COLOR_CODE = RGBColor(0xC0, 0x39, 0x2B)       # #C0392B червоний моноширинний
COLOR_DARK = RGBColor(0x00, 0x00, 0x00)
COLOR_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
COLOR_GRAY = RGBColor(0x59, 0x59, 0x59)


def set_run_font(run, font_name="Times New Roman", size_pt=14, bold=False, italic=False, color=COLOR_DARK):
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    if color is not None:
        run.font.color.rgb = color

    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), font_name)
    rFonts.set(qn("w:hAnsi"), font_name)
    rFonts.set(qn("w:eastAsia"), font_name)
    rFonts.set(qn("w:cs"), font_name)


def configure_base_styles(doc):
    normal_style = doc.styles["Normal"]
    normal_style.font.name = "Times New Roman"
    normal_style.font.size = Pt(14)
    normal_style.font.color.rgb = COLOR_DARK
    normal_style.paragraph_format.line_spacing = 1.15
    normal_style.paragraph_format.space_after = Pt(5)

    for style_name in ["List Bullet", "List Number"]:
        if style_name in doc.styles:
            st = doc.styles[style_name]
            st.font.name = "Times New Roman"
            st.font.size = Pt(14)
            st.font.color.rgb = COLOR_DARK
            st.paragraph_format.line_spacing = 1.15
            st.paragraph_format.space_after = Pt(4)
            st.paragraph_format.left_indent = Cm(1.0)


def append_segments(paragraph, segments, default_size=14, default_color=COLOR_DARK):
    """
    segments: рядок або список кортежів (text, style_flag), де style_flag:
      'normal' | 'bold' | 'italic' | 'bold_italic' | 'code' | 'primary_bold'
    """
    if isinstance(segments, str):
        segments = [(segments, "normal")]

    for text, flag in segments:
        r = paragraph.add_run(text)
        if flag == "bold":
            set_run_font(r, "Times New Roman", default_size, bold=True, color=default_color)
        elif flag == "italic":
            set_run_font(r, "Times New Roman", default_size, italic=True, color=default_color)
        elif flag == "bold_italic":
            set_run_font(r, "Times New Roman", default_size, bold=True, italic=True, color=default_color)
        elif flag == "primary_bold":
            set_run_font(r, "Times New Roman", default_size, bold=True, color=COLOR_PRIMARY)
        elif flag == "code":
            set_run_font(r, "Consolas", default_size - 0.5, bold=False, color=COLOR_CODE)
        else:
            set_run_font(r, "Times New Roman", default_size, bold=False, color=default_color)


def add_body_p(container, segments, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=5, left_indent=0):
    p = container.add_paragraph()
    p.alignment = align
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    if left_indent:
        p.paragraph_format.left_indent = Cm(left_indent)
    append_segments(p, segments)
    return p


def add_section_heading(doc, text, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=10, space_after=5):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    set_run_font(r, "Times New Roman", 14, bold=True, color=COLOR_PRIMARY)
    return p


def add_subheading(doc, text, space_before=8, space_after=4):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    set_run_font(r, "Times New Roman", 14, bold=True, color=COLOR_SECONDARY)
    return p


def numbered_paren(doc, items):
    for idx, item in enumerate(items, start=1):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.left_indent = Cm(1.0)
        append_segments(p, [(f"{idx}) ", "bold")] + (item if isinstance(item, list) else [(item, "normal")]))


def add_list_bullet(doc, segments):
    p = doc.add_paragraph(style="List Bullet")
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.left_indent = Cm(1.0)
    append_segments(p, segments)
    return p


def add_list_number(doc, segments):
    p = doc.add_paragraph(style="List Number")
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.left_indent = Cm(1.0)
    append_segments(p, segments)
    return p


def add_callout(doc, segments, bg_hex="EEF5FC", border_hex="0071E3"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False

    cell = tbl.cell(0, 0)
    cell.width = Cm(17.5)

    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), bg_hex)
    tcPr.append(shd)

    tcBorders = OxmlElement("w:tcBorders")
    for side in ["top", "right", "bottom"]:
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:val"), "nil")
        tcBorders.append(el)
    left_el = OxmlElement("w:left")
    left_el.set(qn("w:val"), "single")
    left_el.set(qn("w:sz"), "28")
    left_el.set(qn("w:space"), "0")
    left_el.set(qn("w:color"), border_hex)
    tcBorders.append(left_el)
    tcPr.append(tcBorders)

    tcMar = OxmlElement("w:tcMar")
    for m_side, m_val in [("top", "130"), ("bottom", "130"), ("left", "200"), ("right", "180")]:
        m_el = OxmlElement(f"w:{m_side}")
        m_el.set(qn("w:w"), m_val)
        m_el.set(qn("w:type"), "dxa")
        tcMar.append(m_el)
    tcPr.append(tcMar)

    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    append_segments(p, segments, default_size=13.5)

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(4)


def add_styled_table(doc, headers, rows_data, col_widths_cm):
    tbl = doc.add_table(rows=1 + len(rows_data), cols=len(headers))
    tbl.style = "Table Grid"
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False

    # Заголовок таблиці (повторюється на кожній сторінці)
    hdr_row = tbl.rows[0]
    hdr_trPr = hdr_row._tr.get_or_add_trPr()
    hdr_trPr.append(OxmlElement("w:tblHeader"))
    hdr_trPr.append(OxmlElement("w:cantSplit"))

    for c_idx, h_text in enumerate(headers):
        cell = hdr_row.cells[c_idx]
        cell.width = Cm(col_widths_cm[c_idx])
        tcPr = cell._tc.get_or_add_tcPr()

        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), "1F4E79")
        tcPr.append(shd)

        tcMar = OxmlElement("w:tcMar")
        for m_side, m_val in [("top", "100"), ("bottom", "100"), ("left", "120"), ("right", "120")]:
            m_el = OxmlElement(f"w:{m_side}")
            m_el.set(qn("w:w"), m_val)
            m_el.set(qn("w:type"), "dxa")
            tcMar.append(m_el)
        tcPr.append(tcMar)

        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h_text)
        set_run_font(r, "Times New Roman", 13.5, bold=True, color=COLOR_WHITE)

    # Рядки даних
    for r_idx, row_cells in enumerate(rows_data):
        row = tbl.rows[r_idx + 1]
        trPr = row._tr.get_or_add_trPr()
        trPr.append(OxmlElement("w:cantSplit"))

        bg_fill = "F7FAFD" if r_idx % 2 == 1 else "FFFFFF"

        for c_idx, cell_content in enumerate(row_cells):
            cell = row.cells[c_idx]
            cell.width = Cm(col_widths_cm[c_idx])
            tcPr = cell._tc.get_or_add_tcPr()

            shd = OxmlElement("w:shd")
            shd.set(qn("w:val"), "clear")
            shd.set(qn("w:color"), "auto")
            shd.set(qn("w:fill"), bg_fill)
            tcPr.append(shd)

            tcMar = OxmlElement("w:tcMar")
            for m_side, m_val in [("top", "85"), ("bottom", "85"), ("left", "120"), ("right", "120")]:
                m_el = OxmlElement(f"w:{m_side}")
                m_el.set(qn("w:w"), m_val)
                m_el.set(qn("w:type"), "dxa")
                tcMar.append(m_el)
            tcPr.append(tcMar)

            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx == 0 and len(str(cell_content)) <= 8 else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            append_segments(p, cell_content, default_size=13)

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(4)
    return tbl


def add_diagram_block(doc, img_path, caption):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(6)
    p_img.paragraph_format.space_after = Pt(3)
    p_img.paragraph_format.keep_with_next = True
    run_img = p_img.add_run()
    run_img.add_picture(img_path, width=Cm(15.8))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(0)
    p_cap.paragraph_format.space_after = Pt(6)
    r_cap = p_cap.add_run(caption)
    set_run_font(r_cap, "Times New Roman", 12.5, italic=True, color=COLOR_GRAY)


def add_footer_page_number(doc):
    section = doc.sections[0]
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)

    r1 = p.add_run()
    set_run_font(r1, "Times New Roman", 12, color=COLOR_GRAY)
    fldChar1 = OxmlElement("w:fldChar")
    fldChar1.set(qn("w:fldCharType"), "begin")
    r1._r.append(fldChar1)

    r2 = p.add_run()
    set_run_font(r2, "Times New Roman", 12, color=COLOR_GRAY)
    instrText = OxmlElement("w:instrText")
    instrText.set(qn("xml:space"), "preserve")
    instrText.text = " PAGE "
    r2._r.append(instrText)

    r3 = p.add_run()
    set_run_font(r3, "Times New Roman", 12, color=COLOR_GRAY)
    fldChar2 = OxmlElement("w:fldChar")
    fldChar2.set(qn("w:fldCharType"), "separate")
    r3._r.append(fldChar2)

    r4 = p.add_run()
    set_run_font(r4, "Times New Roman", 12, color=COLOR_GRAY)
    fldChar3 = OxmlElement("w:fldChar")
    fldChar3.set(qn("w:fldCharType"), "end")
    r4._r.append(fldChar3)


# ==============================================================================
# 3. ФОРМУВАННЯ ДОКУМЕНТА ПРАКТИЧНОГО ЗАНЯТТЯ № 24
# ==============================================================================

def build_document():
    diagram_paths = generate_all_diagrams()

    doc = Document()
    configure_base_styles(doc)

    # Поля сторінки A4 (робоча ширина = 21.0 - 2.0 - 1.5 = 17.5 см)
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.0)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(2.0)
    section.right_margin = Cm(1.5)

    add_footer_page_number(doc)

    # --------------------------------------------------------------------------
    # ЗАГОЛОВОК, ТЕМА, МЕТА, ОБЛАДНАННЯ, ЛІТЕРАТУРА
    # --------------------------------------------------------------------------
    add_section_heading(doc, "ПРАКТИЧНЕ ЗАНЯТТЯ № 24", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=4)

    p_tema = doc.add_paragraph()
    p_tema.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_tema.paragraph_format.line_spacing = 1.15
    p_tema.paragraph_format.space_before = Pt(0)
    p_tema.paragraph_format.space_after = Pt(8)
    r_tema = p_tema.add_run(
        "Тема: Мультимедійні ресурси в освіті. Використання відео, аудіо та графіки "
        "для підвищення ефективності навчання. Створення мультимедійних матеріалів для уроків."
    )
    set_run_font(r_tema, "Times New Roman", 14, bold=True, color=COLOR_DARK)

    add_body_p(
        doc,
        [
            ("Мета: ", "primary_bold"),
            (
                "навчати добирати та створювати мультимедійні ресурси (навчальні відео, аудіодиктанти, "
                "інтерактивні плакати) для підвищення ефективності занять. Розвивати дидактичні навички, "
                "творчу уяву, вміння адаптувати мультимедіа під навчальні цілі. Виховувати педагогічний такт, "
                "відповідальність за якість навчального контенту, прагнення до інновацій.",
                "normal",
            ),
        ],
        space_after=6,
    )

    add_section_heading(doc, "Обладнання та програмне забезпечення", space_before=6, space_after=4)
    numbered_paren(
        doc,
        [
            "Інструкційні картки.",
            "Персональні комп’ютери з доступом до мережі Інтернет, гарнітури (навушники з мікрофоном).",
            [
                ("Програмне забезпечення для створення та редагування мультимедіа: онлайн-сервіси ", "normal"),
                ("Canva", "bold"),
                (" або ", "normal"),
                ("Genially", "bold"),
                (" (інтерактивна графіка), аудіоредактор ", "normal"),
                ("Audacity", "bold"),
                (", відеоредактор ", "normal"),
                ("Clipchamp", "bold"),
                (" або ", "normal"),
                ("OpenShot", "bold"),
                (".", "normal"),
            ],
        ],
    )

    add_section_heading(doc, "Література", space_before=6, space_after=4)
    add_list_number(
        doc,
        "Офісні технології : навч. посіб. / Трофименко О. Г., Прокоп Ю. В., Логінова Н. І., Чанишев Р. І. Одеса : Фенікс, 2019. 207 с.",
    )
    add_list_number(
        doc,
        "Холод О. М. Комунікаційні технології : навч. посіб. Київ : Центр навчальної літератури, 2019. 211 с.",
    )
    add_list_number(
        doc,
        "Шумілова І. Ф. Новітні технології викладання освітніх галузей у початковій школі : навч. посіб. Київ : Олді, 2023. 248 с.",
    )

    # --------------------------------------------------------------------------
    # ПИТАННЯ ДЛЯ ОБГОВОРЕННЯ
    # --------------------------------------------------------------------------
    add_section_heading(doc, "Питання для обговорення", space_before=8, space_after=4)
    discussion_questions = [
        "Які мультимедійні ресурси ви використовуєте на уроках або під час підготовки до занять?",
        "Чому відеоматеріали часто краще сприймаються учнями, ніж текст?",
        "Які переваги має аудіосупровід на уроці (наприклад, аудіодиктанти, музичні паузи)?",
        "Які ризики пов'язані з використанням мультимедіа в освіті?",
        "Як ви вважаєте, чи може графіка замінити текст при поясненні нового матеріалу?",
    ]
    for q in discussion_questions:
        add_list_number(doc, q)

    # --------------------------------------------------------------------------
    # ТЕОРЕТИЧНІ ВІДОМОСТІ
    # --------------------------------------------------------------------------
    add_section_heading(doc, "Теоретичні відомості", space_before=10, space_after=4)

    # Підрозділ 1
    add_subheading(doc, "1. Поняття мультимедійних ресурсів та їх дидактичний потенціал у початковій школі")
    add_body_p(
        doc,
        [
            ("Мультимедійні навчальні ресурси", "bold"),
            (
                " — це цифрові дидактичні матеріали, які поєднують в одному продукті кілька способів подання "
                "інформації: текст, статичну й анімовану графіку, звуковий супровід, відеофрагменти та інтерактивні "
                "елементи керування. Для учнів 1–4 класів переважає наочно-образне мислення, тому одночасне залучення "
                "зорового та слухового аналізаторів допомагає швидше утворювати асоціативні зв’язки й утримувати увагу.",
                "normal",
            ),
        ],
    )
    add_body_p(
        doc,
        "Водночас мультимедіа не замінює живого спілкування з учителем, а виконує роль дидактичного підсилювача: "
        "візуалізує абстрактні поняття (наприклад, поняття алгоритму чи будови комп’ютера), створює ігрову "
        "мотивацію та дозволяє кожному учневі працювати у комфортному темпі.",
    )
    add_diagram_block(
        doc,
        diagram_paths["types"],
        "Рис. 1. Класифікація та дидактичні функції мультимедійних ресурсів у початковій школі",
    )

    # Підрозділ 2
    add_subheading(doc, "2. Навчальна графіка та інтерактивні плакати")
    add_body_p(
        doc,
        [
            ("Навчальна графіка ", "bold"),
            (
                "(ілюстрації, піктограми, схеми, інфографіка) структурує складний навчальний матеріал у вигляді "
                "зрозумілих візуальних опор. Особливу цінність на уроках інформатики та «Я досліджую світ» мають ",
                "normal",
            ),
            ("інтерактивні плакати", "bold"),
            (
                " — багатошарові цифрові зображення, на яких розміщено інтерактивні мітки (кнопки). Натискаючи на мітку, "
                "молодший школяр відкриває текстову підказку, аудіопояснення, коротке відео або мінізавдання для самоперевірки.",
                "normal",
            ),
        ],
    )

    add_styled_table(
        doc,
        headers=["Тип ресурсу", "Поширені формати", "Інструменти створення", "Застосування в 1–4 класах"],
        rows_data=[
            [
                [("Навчальна графіка та плакати", "bold")],
                [(".png", "code"), (", ", "normal"), (".svg", "code"), (", ", "normal"), (".jpg", "code")],
                "Canva, Genially, Inkscape, MS PowerPoint",
                "Опорні схеми правил, інтерактивні карти, плакати з безпеки життєдіяльності",
            ],
            [
                [("Аудіоресурси", "bold")],
                [(".mp3", "code"), (", ", "normal"), (".wav", "code"), (", ", "normal"), (".ogg", "code")],
                "Audacity, Online Voice Recorder",
                "Аудіодиктанти з української мови, озвучені казки, музичні фізкультхвилинки",
            ],
            [
                [("Навчальне відео", "bold")],
                [(".mp4", "code"), (", ", "normal"), (".webm", "code")],
                "Clipchamp, OpenShot, Canva Video, OBS Studio",
                "Скринкасти виконання вправ у ScratchJr, анімовані пояснення нових понять",
            ],
        ],
        col_widths_cm=[4.0, 3.3, 4.5, 5.7],
    )

    # Підрозділ 3
    add_subheading(doc, "3. Аудіосупровід на уроках: аудіодиктанти, казки та музичні паузи")
    add_body_p(
        doc,
        "Якісний звуковий супровід розвиває фонематичний слух, орфографічну пильність і культуру слухання молодших "
        "школярів. Заздалегідь записаний аудіодиктант усуває поспіх, забезпечує однакові паузи для запису кожного "
        "речення та вивільняє вчителя для індивідуального спостереження за поставою і темпом письма учнів.",
    )
    add_callout(
        doc,
        [
            ("Технічні вимоги до навчального аудіозапису: ", "bold"),
            (
                "запис голосу виконують у тихому приміщенні на відстані 15–20 см від мікрофона у середньому темпі "
                "мовлення. В аудіоредакторі Audacity обов’язково видаляють фоновий шум (ефект ",
                "normal",
            ),
            ("Noise Reduction", "code"),
            ("), вирівнюють гучність (", "normal"),
            ("Normalize", "code"),
            (" до ", "normal"),
            ("-3.0 dB", "code"),
            (") та додають контрольовані паузи тиші (", "normal"),
            ("Generate -> Silence", "code"),
            (") тривалістю 8–12 секунд між реченнями для учнів 2–4 класів.", "normal"),
        ],
        bg_hex="F2F8F4",
        border_hex="248A3D",
    )

    # Підрозділ 4
    add_subheading(doc, "4. Навчальне відео та принцип мікронавчання (Microlearning)")
    add_body_p(
        doc,
        [
            ("У початковій школі найвищу ефективність демонструють короткі відеофрагменти, створені за принципом ", "normal"),
            ("мікронавчання (Microlearning)", "bold"),
            (
                ": один ролик тривалістю 1,5–4 хвилини пояснює одну конкретну навчальну дію або поняття. Для уроків "
                "інформатики незамінними є ",
                "normal",
            ),
            ("скринкасти", "bold"),
            (
                " — відеозаписи екрана з голосовими коментарями вчителя та підсвічуванням курсора миші, які покроково "
                "демонструють роботу в графічному редакторі або середовищі візуального програмування.",
                "normal",
            ),
        ],
    )
    add_diagram_block(
        doc,
        diagram_paths["ergonomics"],
        "Рис. 2. Ергономічні та санітарні норми використання мультимедіа в початковій школі",
    )

    # Підрозділ 5
    add_subheading(doc, "5. Етапи проєктування мультимедійного контенту та авторське право")
    add_body_p(
        doc,
        "Створення авторського мультимедійного продукту починається не з вибору ефектів анімації, а з формулювання "
        "дидактичної мети та написання короткого сценарію (розкадрування). Усі медіафайли, які вчитель використовує "
        "у власних розробках, мають бути вільними від порушень авторського права та не містити сторонніх рекламних банерів.",
    )
    add_diagram_block(
        doc,
        diagram_paths["pipeline"],
        "Рис. 3. Послідовність етапів розроблення авторського мультимедійного ресурсу",
    )
    add_callout(
        doc,
        [
            ("Дотримання авторського права та цифрової гігієни: ", "bold"),
            (
                "для оформлення навчальних матеріалів використовуйте зображення, аудіо- та відеофайли з відкритими "
                "ліцензіями ",
                "normal",
            ),
            ("Creative Commons (CC0 / CC BY)", "code"),
            (
                " із перевірених освітніх банків (Pixabay, Wikimedia Commons, Freesound). Під час демонстрації відео "
                "на уроці завантажуйте файл локально у папку ",
                "normal",
            ),
            ("D:\\Multimedia_Lesson\\Video", "code"),
            (", щоб уникнути раптової появи реклами чи залежності від швидкості Інтернету.", "normal"),
        ],
        bg_hex="EEF5FC",
        border_hex="0071E3",
    )

    # --------------------------------------------------------------------------
    # ПОКРОКОВИЙ АЛГОРИТМ ВИКОНАННЯ РІЗНОРІВНЕВИХ ЗАВДАНЬ
    # --------------------------------------------------------------------------
    add_section_heading(
        doc,
        "Покроковий алгоритм виконання різнорівневих завдань",
        space_before=10,
        space_after=4,
    )
    add_body_p(
        doc,
        [
            ("Загальна тривалість виконання практичної частини: ", "bold"),
            ("25–30 хвилин. Перед початком роботи створіть на локальному диску ", "normal"),
            ("D:", "code"),
            (" робочу структуру папок для впорядкування мультимедійних ресурсів за допомогою команди термінала ", "normal"),
            ("mkdir D:\\Multimedia_Lesson\\Poster D:\\Multimedia_Lesson\\Audio D:\\Multimedia_Lesson\\Video", "code"),
            (".", "normal"),
        ],
    )

    add_diagram_block(
        doc,
        diagram_paths["levels"],
        "Рис. 4. Структура практичних завдань трьох рівнів складності",
    )

    # --- РІВЕНЬ 1 ---
    add_subheading(
        doc,
        "Рівень 1 (репродуктивний). Створення інтерактивного навчального плаката «Правила безпечної поведінки за комп’ютером» (2 клас)",
    )
    add_styled_table(
        doc,
        headers=["№ кроку", "Дія студента та інструменти середовища", "Очікуваний результат"],
        rows_data=[
            [
                "1",
                [
                    ("Увійдіть у вебсередовище ", "normal"),
                    ("Canva", "bold"),
                    (" або ", "normal"),
                    ("Genially", "bold"),
                    (", створіть новий проєкт горизонтальної орієнтації (", "normal"),
                    ("1920x1080 px", "code"),
                    (") зі світлим пастельним фоном.", "normal"),
                ],
                "Підготовлено робоче полотно плаката з високою контрастністю.",
            ],
            [
                "2",
                [
                    ("Розмістіть угорі заголовок «Правила безпечної поведінки за комп’ютером» шрифтом без засічок (кегль ", "normal"),
                    ("36–42 pt", "code"),
                    (") та центральну ілюстрацію робочого місця школяра.", "normal"),
                ],
                "Сформовано композиційний центр та читабельний заголовок плаката.",
            ],
            [
                "3",
                [
                    ("Додайте ", "normal"),
                    ("4 інтерактивні мітки (кнопки)", "bold"),
                    (" біля ключових зон: 1) постава і відстань до монітора (50–60 см); 2) сухі та чисті руки; 3) заборона їжі й напоїв; 4) гімнастика для очей.", "normal"),
                ],
                "На плакаті розміщено 4 нумеровані інтерактивні маркери.",
            ],
            [
                "4",
                "Для кожної мітки налаштуйте спливаюче вікно (Tooltip / Window) із коротким правилом для учнів 2 класу (2–3 речення, шрифт не менше 20 pt) та тематичною піктограмою.",
                "Під час наведення або кліку відкривається зрозуміла підказка для дитини.",
            ],
            [
                "5",
                [
                    ("Перевірте роботу інтерактивних елементів у режимі попереднього перегляду (", "normal"),
                    ("Preview", "code"),
                    ("), скопіюйте публічне посилання для перегляду.", "normal"),
                ],
                "Отримано робоче посилання на інтерактивний плакат.",
            ],
            [
                "6",
                [
                    ("Експортуйте статичну версію плаката у форматі ", "normal"),
                    ("PNG", "code"),
                    (" та збережіть у папку ", "normal"),
                    ("D:\\Multimedia_Lesson\\Poster\\plakat_bezpeka.png", "code"),
                    (".", "normal"),
                ],
                "Файл збережено у відповідному робочому каталозі.",
            ],
        ],
        col_widths_cm=[2.0, 9.8, 5.7],
    )

    # --- РІВЕНЬ 2 ---
    add_subheading(
        doc,
        "Рівень 2 (конструктивний). Запис та опрацювання навчального аудіодиктанту «Весняна природа» (3 клас)",
    )
    add_styled_table(
        doc,
        headers=["№ кроку", "Дія студента та інструменти середовища", "Очікуваний результат"],
        rows_data=[
            [
                "1",
                [
                    ("Запустіть аудіоредактор ", "normal"),
                    ("Audacity", "bold"),
                    (", створіть монофонічну доріжку (", "normal"),
                    ("Ctrl+Shift+N", "code"),
                    ("), перевірте рівень вхідного сигналу мікрофона (оптимально від ", "normal"),
                    ("-12 dB", "code"),
                    (" до ", "normal"),
                    ("-6 dB", "code"),
                    (").", "normal"),
                ],
                "Налаштовано звуковий тракт без перевантаження (кліпінгу).",
            ],
            [
                "2",
                "Запишіть вступну інструкцію для учнів 3 класу («Сядьте рівно, відкрийте зошити, запишіть число...») та прочитайте повністю текст диктанту (4–5 простих речень про весну) у виразному темпі.",
                "Отримано первинний голосовий запис ознайомлювального читання.",
            ],
            [
                "3",
                [
                    ("Виділіть ділянку тиші без голосу (2–3 с), відкрийте меню ", "normal"),
                    ("Effect -> Noise Reduction", "code"),
                    (", натисніть ", "normal"),
                    ("Get Noise Profile", "code"),
                    (", а потім застосуйте очищення до всієї доріжки (", "normal"),
                    ("Ctrl+A", "code"),
                    (").", "normal"),
                ],
                "Видалено фоновий шум комп’ютера та приміщення.",
            ],
            [
                "4",
                [
                    ("Запишіть диктування тексту по реченнях і вставте після кожного речення паузу для письма через меню ", "normal"),
                    ("Generate -> Silence", "code"),
                    (" тривалістю ", "normal"),
                    ("8–10 секунд", "bold"),
                    (", а в кінці — контрольне читання тексту.", "normal"),
                ],
                "Сформовано методично правильну структуру аудіодиктанту.",
            ],
            [
                "5",
                [
                    ("Імпортуйте коротку спокійну мелодію (", "normal"),
                    ("Ctrl+Shift+I", "code"),
                    (") на початку та в кінці запису, зменшіть її гучність (", "normal"),
                    ("Amplify: -14 dB", "code"),
                    (") і застосуйте плавне згасання (", "normal"),
                    ("Effect -> Fade Out", "code"),
                    (").", "normal"),
                ],
                "Додано естетичну музичну заставку, що не заглушає голос учителя.",
            ],
            [
                "6",
                [
                    ("Виконайте фінальну нормалізацію гучності (", "normal"),
                    ("Effect -> Normalize", "code"),
                    (") та експортуйте готовий файл (", "normal"),
                    ("Ctrl+Shift+E", "code"),
                    (") за шляхом ", "normal"),
                    ("D:\\Multimedia_Lesson\\Audio\\audiodiktant_3klas.mp3", "code"),
                    (".", "normal"),
                ],
                "Створено якісний аудіофайл формату MP3 для використання на уроці.",
            ],
        ],
        col_widths_cm=[2.0, 9.8, 5.7],
    )

    # --- РІВЕНЬ 3 ---
    add_subheading(
        doc,
        "Рівень 3 (творчий). Створення навчального відео-пояснення «Що таке алгоритм? Приклади з життя» (3–4 класи)",
    )
    add_body_p(
        doc,
        [
            ("Завдання: ", "bold"),
            (
                "самостійно розробити сценарій та змонтувати короткий навчальний відеоролик тривалістю 1,5–2 хвилини "
                "для учнів 3–4 класів на тему «Що таке алгоритм? Приклади з життя» у відеоредакторі ",
                "normal",
            ),
            ("Clipchamp", "bold"),
            (", ", "normal"),
            ("OpenShot", "bold"),
            (" або ", "normal"),
            ("Canva Video", "bold"),
            (
                ". Відео має поєднувати титульну заставку, слайди або анімацію з прикладами побутових алгоритмів "
                "(приготування чаю, перехід вулиці, ранкова зарядка), голосовий супровід учителя, текстові титри-підказки "
                "та підсумкове запитання для учнів.",
                "normal",
            ),
        ],
    )

    add_styled_table(
        doc,
        headers=["Етап роботи", "Вимоги до реалізації відеофрагмента", "Технічні параметри"],
        rows_data=[
            [
                [("1. Титульна заставка", "bold")],
                "Назва теми уроку, клас (3–4 клас), привітання вчителя та доброзичлива ілюстрація.",
                [("Тривалість ", "normal"), ("5–7 с", "code"), (", шрифт ", "normal"), ("≥ 24 pt", "code")],
            ],
            [
                [("2. Основний блок пояснення", "bold")],
                "Доступне визначення терміна «алгоритм» + 2–3 наочні приклади з покроковою нумерацією дій.",
                [("Тривалість ", "normal"), ("60–80 с", "code"), (", плавні переходи", "normal")],
            ],
            [
                [("3. Озвучення та титри", "bold")],
                "Чіткий авторський голосовий супровід без фонового шуму, дублювання ключових термінів великими титрами.",
                [("Синхронізація аудіо й відео, ", "normal"), ("1080p", "code")],
            ],
            [
                [("4. Інтерактивний фінал і рендеринг", "bold")],
                [
                    ("Фінальний кадр із мінізавданням для класу («Склади алгоритм поливу квітки») та збереження у файл ", "normal"),
                    ("D:\\Multimedia_Lesson\\Video\\videourok_algorytm.mp4", "code"),
                    (".", "normal"),
                ],
                [("Формат ", "normal"), ("MP4 (H.264)", "code"), (", ", "normal"), ("30 fps", "code")],
            ],
        ],
        col_widths_cm=[4.2, 8.8, 4.5],
    )

    # --------------------------------------------------------------------------
    # КРИТЕРІЇ ОЦІНЮВАННЯ
    # --------------------------------------------------------------------------
    add_section_heading(doc, "Критерії оцінювання", space_before=10, space_after=4)
    add_styled_table(
        doc,
        headers=["Рівень та завдання", "Показники якості виконання роботи", "Бали"],
        rows_data=[
            [
                [("Рівень 1.\nІнтерактивний плакат", "bold")],
                "Композиційна цілісність, наявність 4 робочих інтерактивних міток, вікова відповідність текстів для 2 класу, читабельний шрифт без засічок, коректний експорт PNG і посилання.",
                "0–4",
            ],
            [
                [("Рівень 2.\nНавчальний аудіодиктант", "bold")],
                "Чітка дикція та оптимальний темп читання для 3 класу, якісне шумозаглушення й нормалізація гучності, наявність пауз 8–10 с між реченнями, коректний експорт MP3.",
                "0–4",
            ],
            [
                [("Рівень 3.\nНавчальне відео-пояснення", "bold")],
                "Дидактична логіка викладу, дотримання хронометражу (1,5–2 хв), узгодженість відеоряду, титрів та голосового супроводу, відсутність орфографічних і технічних помилок, експорт MP4.",
                "0–4",
            ],
            [
                [("Разом за заняття", "primary_bold")],
                [("Максимальна сума балів за виконання всіх трьох рівнів практичної роботи", "bold")],
                [("12", "primary_bold")],
            ],
        ],
        col_widths_cm=[4.5, 11.0, 2.0],
    )

    # --------------------------------------------------------------------------
    # ФОРМА ЗВІТНОСТІ
    # --------------------------------------------------------------------------
    add_section_heading(doc, "Форма звітності", space_before=8, space_after=4)
    add_body_p(
        doc,
        [
            ("Після завершення роботи студент демонструє викладачеві створені мультимедійні продукти в каталозі ", "normal"),
            ("D:\\Multimedia_Lesson\\", "code"),
            (" та подає електронний звіт ", "normal"),
            ("Zvit_PZ24_Prizvyshche.docx", "code"),
            (", який містить:", "normal"),
        ],
        space_after=4,
    )
    add_list_bullet(
        doc,
        [
            ("титульну сторінку із зазначенням теми, мети практичного заняття та прізвища виконавця;", "normal"),
        ],
    )
    add_list_bullet(
        doc,
        [
            ("активне посилання на інтерактивний плакат та його зображення (", "normal"),
            ("plakat_bezpeka.png", "code"),
            (");", "normal"),
        ],
    )
    add_list_bullet(
        doc,
        [
            ("скріншот робочого вікна Audacity зі звуковою доріжкою аудіодиктанту та посилання/вкладення файлу ", "normal"),
            ("audiodiktant_3klas.mp3", "code"),
            (";", "normal"),
        ],
    )
    add_list_bullet(
        doc,
        [
            ("скріншот монтажної стрічки відеоредактора, короткий сценарій ролика та файл ", "normal"),
            ("videourok_algorytm.mp4", "code"),
            (";", "normal"),
        ],
    )
    add_list_bullet(
        doc,
        "короткий висновок щодо доцільності використання створених мультимедійних ресурсів на уроках у початковій школі.",
    )

    output_docx = "Praktychne_zanyattya_24_Multymediyni_resursy.docx"
    doc.save(output_docx)
    print(f"[OK] Документ успішно збережено: {output_docx}")
    print(f"[OK] Згенеровано 4 схеми у форматах .png та .svg у папці: {os.path.abspath(OUT_DIR)}")


if __name__ == "__main__":
    build_document()