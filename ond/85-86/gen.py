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
    # СХЕМА 1: Екосистема хмарних офісних застосунків у роботі вчителя
    # --------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(16, 6.2))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 6.2)
    ax.axis("off")

    ax.text(
        8.0, 5.75,
        "Хмарні офісні сервіси у роботі вчителя початкової школи",
        ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F"
    )
    ax.text(
        8.0, 5.33,
        "Єдине онлайн-середовище Google Workspace / Microsoft 365 без прив'язки до одного ПК",
        ha="center", va="center", fontsize=11.5, color="#86868B"
    )

    cards_1 = [
        {
            "tag": "ДОКУМЕНТИ",
            "color": "#0071E3",
            "title": "Google Документи / Word",
            "lines": [
                "• Конспекти уроків",
                "• Робочі аркуші учнів",
                "• Спільні пам'ятки класу",
                "• Експорт у DOCX та PDF",
            ],
            "footer": "Текстові матеріали",
        },
        {
            "tag": "ТАБЛИЦІ",
            "color": "#248A3D",
            "title": "Google Таблиці / Excel",
            "lines": [
                "• Облік досягнень учнів",
                "• Автопідрахунок балів",
                "• Графік чергувань класу",
                "• Умовне форматування",
            ],
            "footer": "Дані та аналітика",
        },
        {
            "tag": "ПРЕЗЕНТАЦІЇ",
            "color": "#C93400",
            "title": "Google Презентації / PPT",
            "lines": [
                "• Наочний супровід уроку",
                "• Інтерактивні вікторини",
                "• Командні проєкти учнів",
                "• Вбудоване відео та звук",
            ],
            "footer": "Візуалізація та гра",
        },
        {
            "tag": "СХОВИЩЕ",
            "color": "#6E30A8",
            "title": "Google Диск / OneDrive",
            "lines": [
                "• Папки за класами й темами",
                "• Доступ за посиланням",
                "• Автозбереження змін",
                "• Історія попередніх версій",
            ],
            "footer": "Зберігання та обмін",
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

        ax.text(
            cx + card_w / 2.0, badge_y - 0.38,
            c["title"], ha="center", va="center", fontsize=12.5, fontweight="bold", color="#1D1D1F", zorder=3
        )

        ax.plot(
            [cx + 0.22, cx + card_w - 0.22],
            [badge_y - 0.68, badge_y - 0.68],
            color="#E5E5EA", linewidth=1.2, zorder=3
        )

        start_y = badge_y - 1.05
        for line_idx, line_text in enumerate(c["lines"]):
            ax.text(
                cx + 0.24, start_y - line_idx * 0.44,
                line_text, ha="left", va="center", fontsize=11.5, color="#1D1D1F", zorder=3
            )

        ax.text(
            cx + card_w / 2.0, card_y + 0.32,
            c["footer"], ha="center", va="center", fontsize=11, color="#86868B", zorder=3
        )

    paths["ecosystem"] = save_diagram(fig, "schema_1_cloud_ecosystem")

    # --------------------------------------------------------------------------
    # СХЕМА 2: Рівні прав доступу під час спільного використання файлів
    # --------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(16, 5.4))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 5.4)
    ax.axis("off")

    ax.text(
        8.0, 4.95,
        "Рівні прав доступу до навчальних матеріалів у хмарі",
        ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F"
    )
    ax.text(
        8.0, 4.53,
        "Розмежування повноважень між учнями, колегами та викладачем для захисту контенту",
        ha="center", va="center", fontsize=11.5, color="#86868B"
    )

    roles = [
        {
            "tag": "РІВЕНЬ 1 • ПЕРЕГЛЯД (VIEWER)",
            "color": "#248A3D",
            "title": "Читач (лише перегляд)",
            "sub": "Учні класу, батьки",
            "bullets": [
                "• Можна читати та переглядати",
                "• Можна створити власну копію",
                "• Заборонено змінювати оригінал",
            ],
            "footer": "Для роздаткових матеріалів і правил",
        },
        {
            "tag": "РІВЕНЬ 2 • КОМЕНТУВАННЯ (COMMENTER)",
            "color": "#0071E3",
            "title": "Коментатор (рецензування)",
            "sub": "Викладач, методист",
            "bullets": [
                "• Перегляд без прямих правок",
                "• Примітки на полях документа",
                "• Правки у режимі «Пропозиції»",
            ],
            "footer": "Для перевірки та рецензування робіт",
        },
        {
            "tag": "РІВЕНЬ 3 • РЕДАГУВАННЯ (EDITOR)",
            "color": "#C93400",
            "title": "Редактор (повний доступ)",
            "sub": "Учасники проєктної групи",
            "bullets": [
                "• Спільне введення й зміна тексту",
                "• Додавання слайдів і формул",
                "• Доступ до історії версій файлу",
            ],
            "footer": "Для командної розробки презентацій",
        },
    ]

    m2 = 0.35
    g2 = 0.42
    w2 = (16.0 - 2 * m2 - 2 * g2) / 3.0
    y2 = 0.40
    h2 = 3.70

    for idx, rl in enumerate(roles):
        rx = m2 + idx * (w2 + g2)
        draw_rounded_card(ax, rx, y2, w2, h2)

        bw2 = w2 - 0.44
        bh2 = 0.36
        bx2 = rx + 0.22
        by2 = y2 + h2 - 0.54
        draw_rounded_card(ax, bx2, by2, bw2, bh2, facecolor=rl["color"], edgecolor=rl["color"], lw=0, rounding=0.14)
        ax.text(
            rx + w2 / 2.0, by2 + bh2 / 2.0,
            rl["tag"], ha="center", va="center", fontsize=11, fontweight="bold", color="#FFFFFF", zorder=3
        )

        ax.text(
            rx + w2 / 2.0, by2 - 0.38,
            rl["title"], ha="center", va="center", fontsize=13.5, fontweight="bold", color="#1D1D1F", zorder=3
        )
        ax.text(
            rx + w2 / 2.0, by2 - 0.72,
            rl["sub"], ha="center", va="center", fontsize=11.5, color="#86868B", zorder=3
        )

        ax.plot(
            [rx + 0.22, rx + w2 - 0.22],
            [by2 - 0.96, by2 - 0.96],
            color="#E5E5EA", linewidth=1.2, zorder=3
        )

        for b_i, b_txt in enumerate(rl["bullets"]):
            ax.text(
                rx + 0.26, by2 - 1.32 - b_i * 0.44,
                b_txt, ha="left", va="center", fontsize=11.5, color="#1D1D1F", zorder=3
            )

        ax.text(
            rx + w2 / 2.0, y2 + 0.32,
            rl["footer"], ha="center", va="center", fontsize=11, fontweight="bold", color=rl["color"], zorder=3
        )

    paths["access"] = save_diagram(fig, "schema_2_access_roles")

    # --------------------------------------------------------------------------
    # СХЕМА 3: Алгоритм спільної роботи та контролю версій у хмарі
    # --------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(16, 4.6))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 4.6)
    ax.axis("off")

    ax.text(
        8.0, 4.15,
        "Алгоритм спільної роботи та контролю версій у хмарі",
        ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F"
    )
    ax.text(
        8.0, 3.73,
        "Послідовність командної взаємодії студентів і викладача над навчальним матеріалом",
        ha="center", va="center", fontsize=11.5, color="#86868B"
    )

    steps = [
        ("Крок 1", "#0071E3", "Створення", "Папка на Диску,\nшаблон документа\nабо презентації"),
        ("Крок 2", "#248A3D", "Доступ", "Надання прав\nколегам за e-mail\nабо посиланням"),
        ("Крок 3", "#C93400", "Співпраця", "Одночасне\nредагування в\nреальному часі"),
        ("Крок 4", "#6E30A8", "Перевірка", "Коментарі, теги\n@ім'я та режим\nпропозицій"),
        ("Крок 5", "#C4001D", "Версії", "Фіксація імен\nверсій та відкат\nневдалих змін"),
    ]

    m3 = 0.30
    g3 = 0.44
    w3 = (16.0 - 2 * m3 - 4 * g3) / 5.0
    y3 = 0.40
    h3 = 2.90

    for i, (badge, col, title, body) in enumerate(steps):
        sx = m3 + i * (w3 + g3)
        draw_rounded_card(ax, sx, y3, w3, h3)

        bw3 = w3 - 0.36
        bh3 = 0.34
        bx3 = sx + 0.18
        by3 = y3 + h3 - 0.48
        draw_rounded_card(ax, bx3, by3, bw3, bh3, facecolor=col, edgecolor=col, lw=0, rounding=0.12)
        ax.text(
            sx + w3 / 2.0, by3 + bh3 / 2.0,
            badge, ha="center", va="center", fontsize=11.5, fontweight="bold", color="#FFFFFF", zorder=3
        )

        ax.text(
            sx + w3 / 2.0, by3 - 0.36,
            title, ha="center", va="center", fontsize=13, fontweight="bold", color="#1D1D1F", zorder=3
        )

        ax.text(
            sx + w3 / 2.0, y3 + 0.92,
            body, ha="center", va="center", fontsize=11.5, color="#1D1D1F", linespacing=1.35, zorder=3
        )

        if i < len(steps) - 1:
            ax.annotate(
                "",
                xy=(sx + w3 + g3 - 0.05, y3 + h3 / 2.0),
                xytext=(sx + w3 + 0.05, y3 + h3 / 2.0),
                arrowprops=dict(arrowstyle="->", color="#86868B", lw=2.2, mutation_scale=16),
                zorder=4,
            )

    paths["workflow"] = save_diagram(fig, "schema_3_collaboration_workflow")

    # --------------------------------------------------------------------------
    # СХЕМА 4: Структура практичної роботи (три рівні завдань)
    # --------------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(16, 5.2))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 5.2)
    ax.axis("off")

    ax.text(
        8.0, 4.75,
        "Різнорівневі практичні завдання у хмарному офісі (25–30 хв)",
        ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F"
    )
    ax.text(
        8.0, 4.33,
        "Від індивідуального робочого аркуша до спільної презентації та контролю версій",
        ha="center", va="center", fontsize=11.5, color="#86868B"
    )

    levels = [
        {
            "tag": "РІВЕНЬ 1 • РЕПРОДУКТИВНИЙ",
            "color": "#248A3D",
            "title": "Робочий аркуш уроку",
            "sub": "Google Документи (2 клас)",
            "bullets": [
                "• Папка «Хмарний_портфель»",
                "• Дидактична картка «Пристрої ПК»",
                "• Доступ: Перегляд + Коментування",
            ],
            "score": "Максимальна оцінка: 4 бали",
        },
        {
            "tag": "РІВЕНЬ 2 • КОНСТРУКТИВНИЙ",
            "color": "#0071E3",
            "title": "Хмарний журнал класу",
            "sub": "Google Таблиці (3 клас)",
            "bullets": [
                "• Таблиця досягнень з формулами",
                "• Випадаючі списки рівнів оцінки",
                "• Обговорення в примітках комірок",
            ],
            "score": "Максимальна оцінка: 4 бали",
        },
        {
            "tag": "РІВЕНЬ 3 • ТВОРЧИЙ",
            "color": "#C93400",
            "title": "Командна вікторина",
            "sub": "Google Презентації (4 клас)",
            "bullets": [
                "• Робота в парі у реальному часі",
                "• Гіперпосилання між слайдами",
                "• Іменована фіксація історії версій",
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

    paths["levels"] = save_diagram(fig, "schema_4_pz25_levels")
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
# 3. ФОРМУВАННЯ ДОКУМЕНТА ПРАКТИЧНОГО ЗАНЯТТЯ № 25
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
    add_section_heading(doc, "ПРАКТИЧНЕ ЗАНЯТТЯ № 25", align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=4)

    p_tema = doc.add_paragraph()
    p_tema.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_tema.paragraph_format.line_spacing = 1.15
    p_tema.paragraph_format.space_before = Pt(0)
    p_tema.paragraph_format.space_after = Pt(8)
    r_tema = p_tema.add_run(
        "Тема: Створення та обмін навчальними матеріалами в хмарному середовищі. "
        "Практична робота з створення та редагування навчальних презентацій, документів та таблиць "
        "у хмарних офісних програмах. Обмін навчальними матеріалами між студентами та викладачами через хмарні сервіси."
    )
    set_run_font(r_tema, "Times New Roman", 14, bold=True, color=COLOR_DARK)

    add_body_p(
        doc,
        [
            ("Мета: ", "primary_bold"),
            (
                "опанувати створення, редагування та спільний доступ до презентацій, документів, таблиць у хмарних "
                "офісах, налаштовувати права доступу. Розвивати навички колаборації, вміння працювати в команді в "
                "реальному часі, хмарну грамотність. Виховувати корпоративну культуру, повагу до спільної роботи, "
                "розуміння важливості контролю версій.",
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
            "Персональні комп’ютери або ноутбуки з підключенням до мережі Інтернет, веббраузер (Google Chrome / Microsoft Edge).",
            [
                ("Обліковий запис освітнього хмарного середовища ", "normal"),
                ("Google Workspace for Education", "bold"),
                (" (Google Диск, Google Документи, Google Таблиці, Google Презентації) або ", "normal"),
                ("Microsoft 365", "bold"),
                (" (OneDrive, Word, Excel, PowerPoint Online).", "normal"),
            ],
        ],
    )

    add_section_heading(doc, "Література", space_before=6, space_after=4)
    add_list_number(
        doc,
        "Холод О. М. Комунікаційні технології : навч. посіб. Київ : Центр навчальної літератури, 2019. 211 с.",
    )
    add_list_number(
        doc,
        "Шумілова І. Ф. Новітні технології викладання освітніх галузей у початковій школі : навч. посіб. Київ : Олді, 2023. 248 с.",
    )
    add_list_number(
        doc,
        "Юнчик В. Л. Системне, прикладне програмне забезпечення та хмарні технології в освіті : конспект лекцій для студентів спеціальності 014.09 Середня освіта (Інформатика) першого (бакалаврського) рівня. Волин. нац. ун-т ім. Лесі Українки. Луцьк : ВНУ імені Лесі Українки, 2024. 162 с.",
    )

    # --------------------------------------------------------------------------
    # ПИТАННЯ ДЛЯ ОБГОВОРЕННЯ
    # --------------------------------------------------------------------------
    add_section_heading(doc, "Питання для обговорення", space_before=8, space_after=4)
    discussion_questions = [
        "Якими хмарними сервісами ви вже користуєтесь у навчанні або роботі?",
        "Які переваги має спільне редагування документів перед обміном файлами електронною поштою?",
        "Як ви вважаєте, чи безпечно зберігати навчальні матеріали в хмарі?",
        "Які права доступу можна налаштувати для спільної роботи над документом?",
        "Чи можуть хмарні технології замінити традиційні офісні програми на комп'ютері?",
    ]
    for q in discussion_questions:
        add_list_number(doc, q)

    # --------------------------------------------------------------------------
    # ТЕОРЕТИЧНІ ВІДОМОСТІ
    # --------------------------------------------------------------------------
    add_section_heading(doc, "Теоретичні відомості", space_before=10, space_after=4)

    # Підрозділ 1
    add_subheading(doc, "1. Хмарні офісні застосунки та їх переваги в освітньому процесі")
    add_body_p(
        doc,
        [
            ("Хмарні офісні програми", "bold"),
            (
                " — це вебзастосунки для створення й опрацювання текстових документів, електронних таблиць і "
                "презентацій, які працюють безпосередньо у вікні браузера, а всі файли зберігаються на віддалених "
                "серверах хмарного сховища (Google Диск, Microsoft OneDrive). Для вчителя інформатики початкової школи "
                "це усуває проблему несумісності версій програм на шкільному та домашньому комп’ютерах і дозволяє "
                "миттєво оновлювати дидактичні матеріали.",
                "normal",
            ),
        ],
    )
    add_diagram_block(
        doc,
        diagram_paths["ecosystem"],
        "Рис. 1. Екосистема хмарних офісних сервісів у роботі вчителя початкової школи",
    )

    # Підрозділ 2
    add_subheading(doc, "2. Порівняння хмарних та локальних офісних пакетів")
    add_body_p(
        doc,
        "Хмарні та локальні (настільні) офісні пакети не виключають, а взаємно доповнюють один одного. Хмарні "
        "інструменти незамінні для командної підготовки проєктів, швидкого обміну посиланнями та автоматичного "
        "збереження змін, тоді як локальні версії надають розширені інструменти складної верстки й працюють без Інтернету.",
    )
    add_styled_table(
        doc,
        headers=["Критерій порівняння", "Хмарні офісні програми", "Традиційні (локальні) програми"],
        rows_data=[
            [
                [("Збереження змін", "bold")],
                "Автоматичне кожні кілька секунд у хмарі; ризик втрати даних мінімальний.",
                [("Ручне (", "normal"), ("Ctrl+S", "code"), (") або за таймером на локальному диску.", "normal")],
            ],
            [
                [("Спільна робота", "bold")],
                "Одночасне редагування десятками користувачів у реальному часі з видимими курсорами.",
                "Послідовне пересилання копій файлу та ручне зведення правок.",
            ],
            [
                [("Контроль версій", "bold")],
                [("Вбудована історія змін (", "normal"), ("Ctrl+Alt+Shift+H", "code"), (") із зазначенням автора й часу.", "normal")],
                "Потрібно вручну зберігати копії під різними іменами файлу.",
            ],
            [
                [("Доступність", "bold")],
                "З будь-якого пристрою (ПК, планшет, смартфон) за наявності Інтернету.",
                "Лише на комп’ютері, де встановлено ліцензійний пакет.",
            ],
        ],
        col_widths_cm=[4.2, 6.8, 6.5],
    )

    # Підрозділ 3
    add_subheading(doc, "3. Налаштування прав доступу та безпека обміну матеріалами")
    add_body_p(
        doc,
        "Ключовим елементом хмарної культури педагога є правильний вибір рівня доступу перед надсиланням "
        "посилання учням, батькам або колегам. Необережне надання прав редагування для всього класу може призвести "
        "до випадкового видалення завдання або порушення структури шаблону.",
    )
    add_diagram_block(
        doc,
        diagram_paths["access"],
        "Рис. 2. Три рівні прав доступу до навчальних матеріалів у хмарному сховищі",
    )
    add_callout(
        doc,
        [
            ("Корисний прийом поширення шаблонів для учнів: ", "bold"),
            (
                "якщо вчителю потрібно, щоб кожен учень або студент заповнив власний примірник хмарного документа "
                "чи презентації без зміни оригіналу, у кінці посилання на перегляд замініть частину адреси ",
                "normal",
            ),
            ("/edit?usp=sharing", "code"),
            (" на ", "normal"),
            ("/copy", "code"),
            (". Під час відкриття такого посилання система автоматично запропонує створити особисту копію файлу на Диску користувача.", "normal"),
        ],
        bg_hex="EEF5FC",
        border_hex="0071E3",
    )

    # Підрозділ 4
    add_subheading(doc, "4. Спільне редагування, коментування та контроль версій")
    add_body_p(
        doc,
        [
            ("Під час командної роботи над навчальним матеріалом важливо дотримуватися етикету співпраці: не видаляти "
             "фрагменти тексту колеги без обговорення, використовувати режим ", "normal"),
            ("«Пропозиції» (Suggesting)", "bold"),
            (" для редагування чужих абзаців та залишати адресні примітки за допомогою символу ", "normal"),
            ("@", "code"),
            (" (наприклад, ", "normal"),
            ("@ivanenko@college.edu.ua", "code"),
            ("), щоб виконавець отримав миттєве сповіщення.", "normal"),
        ],
    )
    add_diagram_block(
        doc,
        diagram_paths["workflow"],
        "Рис. 3. Послідовність командної роботи та контролю версій у хмарному середовищі",
    )
    add_callout(
        doc,
        [
            ("Іменування контрольних версій документа: ", "bold"),
            (
                "перед внесенням суттєвих змін або після завершення етапу командної роботи відкрийте ",
                "normal",
            ),
            ("Файл -> Історія версій -> Назвати поточну версію", "code"),
            (" (або натисніть ", "normal"),
            ("Ctrl+Alt+Shift+H", "code"),
            (") і зафіксуйте етап, наприклад: ", "normal"),
            ("Версія 1.0 — Структура уроку", "code"),
            (". Це дозволяє у будь-який момент переглянути внесок кожного учасника й відновити попередній стан.", "normal"),
        ],
        bg_hex="F2F8F4",
        border_hex="248A3D",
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
            ("25–30 хвилин. Усі файли практичної роботи створюються у спільній структурі хмарних папок на Google Диску "
             "(або OneDrive) та мають єдиний формат іменування з зазначенням прізвища студента.", "normal"),
        ],
    )

    add_diagram_block(
        doc,
        diagram_paths["levels"],
        "Рис. 4. Структура різнорівневих практичних завдань у хмарному офісі",
    )

    # --- РІВЕНЬ 1 ---
    add_subheading(
        doc,
        "Рівень 1 (репродуктивний). Створення дидактичного робочого аркуша в Google Документах та налаштування прав доступу (2 клас)",
    )
    add_styled_table(
        doc,
        headers=["№ кроку", "Дія студента та команди середовища", "Очікуваний результат"],
        rows_data=[
            [
                "1",
                [
                    ("Відкрийте ", "normal"),
                    ("Google Диск", "bold"),
                    (", створіть папку ", "normal"),
                    ("Хмарний_портфель_Прізвище", "code"),
                    (", а всередині неї — три підпапки: ", "normal"),
                    ("Документи", "code"),
                    (", ", "normal"),
                    ("Таблиці", "code"),
                    (", ", "normal"),
                    ("Презентації", "code"),
                    (".", "normal"),
                ],
                "Сформовано впорядковану структуру хмарного сховища вчителя.",
            ],
            [
                "2",
                [
                    ("У підпапці ", "normal"),
                    ("Документи", "code"),
                    (" створіть новий ", "normal"),
                    ("Google Документ", "bold"),
                    (" із назвою ", "normal"),
                    ("Робочий_аркуш_Пристрої_ПК_Прізвище", "code"),
                    (".", "normal"),
                ],
                "Створено хмарний текстовий документ із коректним ім’ям.",
            ],
            [
                "3",
                "Оформіть робочий аркуш для учнів 2 класу з теми «Основні пристрої комп’ютера»: заголовок, поле для імені учня, таблицю (4×2) з назвами пристроїв та їх призначенням, 2 ігрові запитання для самоперевірки.",
                "Розроблено структурований дидактичний матеріал, адаптований для 2 класу.",
            ],
            [
                "4",
                [
                    ("Натисніть кнопку ", "normal"),
                    ("Поділитися (Share)", "code"),
                    (", відкрийте загальний доступ за посиланням з роллю ", "normal"),
                    ("Читач (Viewer)", "bold"),
                    (" для учнів та скопіюйте посилання.", "normal"),
                ],
                "Отримано безпечне посилання для перегляду без ризику псування оригіналу.",
            ],
            [
                "5",
                [
                    ("Додайте електронну адресу викладача або одногрупника з правом ", "normal"),
                    ("Коментатор (Commenter)", "bold"),
                    (" та залиште один пояснювальний коментар (", "normal"),
                    ("Ctrl+Alt+M", "code"),
                    (") до таблиці завдань.", "normal"),
                ],
                "Налаштовано режим рецензування документа викладачем.",
            ],
        ],
        col_widths_cm=[2.0, 9.8, 5.7],
    )

    # --- РІВЕНЬ 2 ---
    add_subheading(
        doc,
        "Рівень 2 (конструктивний). Створення та спільне адміністрування хмарної таблиці обліку навчальних досягнень (3 клас)",
    )
    add_styled_table(
        doc,
        headers=["№ кроку", "Дія студента та команди середовища", "Очікуваний результат"],
        rows_data=[
            [
                "1",
                [
                    ("У підпапці ", "normal"),
                    ("Таблиці", "code"),
                    (" створіть нову ", "normal"),
                    ("Google Таблицю", "bold"),
                    (" з назвою ", "normal"),
                    ("Журнал_досягнень_3клас_Прізвище", "code"),
                    (".", "normal"),
                ],
                "Створено хмарну електронну таблицю для обліку результатів.",
            ],
            [
                "2",
                "Сформуйте таблицю на 8 умовних учнів зі стовпцями: № з/п, Прізвище та ім’я учня, 4 тематичні завдання (по 3 бали кожне), Сума балів, Рівень навчальних досягнень.",
                "Підготовлено макет журналу з інформатики для 3 класу.",
            ],
            [
                "3",
                [
                    ("У стовпці «Сума балів» введіть формулу ", "normal"),
                    ("=SUM(C2:F2)", "code"),
                    (", а в стовпці «Рівень» — формулу автоматичного визначення рівня: ", "normal"),
                    ('=IF(G2>=10;"Високий";IF(G2>=7;"Достатній";"Середній"))', "code"),
                    (".", "normal"),
                ],
                "Налаштовано автоматичний підрахунок балів та визначення рівня.",
            ],
            [
                "4",
                [
                    ("Застосуйте ", "normal"),
                    ("Форматування -> Умовне форматування", "code"),
                    (" для стовпця рівнів (зелена заливка — Високий, синя — Достатній, жовта — Середній) та закріпіть рядок заголовків (", "normal"),
                    ("Вигляд -> Закріпити -> 1 рядок", "code"),
                    (").", "normal"),
                ],
                "Підвищено наочність та зручність навігації таблицею.",
            ],
            [
                "5",
                [
                    ("Надайте доступ колезі з правом ", "normal"),
                    ("Редактор (Editor)", "bold"),
                    (", вставте у дві комірки примітки-рекомендації для учнів (", "normal"),
                    ("Shift+F2", "code"),
                    (") та захистіть діапазон заголовків від випадкових змін (", "normal"),
                    ("Дані -> Захистити аркуші та діапазони", "code"),
                    (").", "normal"),
                ],
                "Організовано безпечну спільну роботу з таблицею в реальному часі.",
            ],
        ],
        col_widths_cm=[2.0, 9.8, 5.7],
    )

    # --- РІВЕНЬ 3 ---
    add_subheading(
        doc,
        "Рівень 3 (творчий). Командне створення інтерактивної презентації-вікторини «Безпечний Інтернет» та контроль версій (4 клас)",
    )
    add_body_p(
        doc,
        [
            ("Завдання: ", "bold"),
            (
                "об’єднайтеся в мікрогрупу (2–3 студенти), створіть у підпапці ",
                "normal",
            ),
            ("Презентації", "code"),
            (" спільну ", "normal"),
            ("Google Презентацію", "bold"),
            (" з назвою ", "normal"),
            ("Вікторина_Безпечний_Інтернет_ГрупаN", "code"),
            (
                " (6–7 слайдів) для учнів 4 класу. Налаштуйте одночасне редагування в реальному часі, розподіліть "
                "слайди між учасниками через адресні коментарі, реалізуйте інтерактивні переходи між слайдами "
                "запитань і відповідей та зафіксуйте іменовані версії проєкту.",
                "normal",
            ),
        ],
    )

    add_styled_table(
        doc,
        headers=["Етап командної роботи", "Вимоги до змісту та налаштувань", "Контроль співпраці"],
        rows_data=[
            [
                [("1. Розподіл ролей", "bold")],
                "Один учасник створює файл, надає права Редактора партнерам і призначає завдання кожному через коментарі з тегом @e-mail.",
                "Наявність гілки коментарів із призначенням виконавців.",
            ],
            [
                [("2. Структура слайдів", "bold")],
                "Слайд 1 — титульний; слайди 2–4 — ситуаційні запитання з 3 варіантами відповіді; слайд 5 — «Молодець!»; слайд 6 — «Спробуй ще раз!».",
                "Єдиний дизайн, шрифт без засічок ≥ 22 pt.",
            ],
            [
                [("3. Інтерактивна навігація", "bold")],
                [
                    ("Налаштуйте гіперпосилання (", "normal"),
                    ("Ctrl+K", "code"),
                    (") на кнопках відповідей: правильний варіант веде на слайд «Молодець!», хибний — на «Спробуй ще раз!» із кнопкою повернення.", "normal"),
                ],
                "Перевірено в режимі «Слайд-шоу».",
            ],
            [
                [("4. Історія версій та обмін", "bold")],
                [
                    ("Відкрийте ", "normal"),
                    ("Ctrl+Alt+Shift+H", "code"),
                    (", переконайтеся у відображенні внеску всіх учасників, назвіть фінальну версію ", "normal"),
                    ("Фінал_Вікторина_4клас", "code"),
                    (" та сформуйте посилання з параметром ", "normal"),
                    ("/copy", "code"),
                    (" для поширення.", "normal"),
                ],
                "Зафіксовано іменовану версію та робоче посилання.",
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
                [("Рівень 1.\nРобочий аркуш у Google Документах", "bold")],
                "Правильна структура папок на Диску, змістовність і вікова адаптація робочого аркуша для 2 класу, коректне налаштування ролей «Читач» і «Коментатор».",
                "0–4",
            ],
            [
                [("Рівень 2.\nХмарний журнал у Google Таблицях", "bold")],
                "Коректна робота формул SUM та IF, застосування умовного форматування, закріплення заголовків, захист діапазонів і спільне коментування з роллю «Редактор».",
                "0–4",
            ],
            [
                [("Рівень 3.\nКомандна презентація-вікторина", "bold")],
                "Злагоджена робота в реальному часі, робочі інтерактивні гіперпосилання між слайдами, наявність іменованої версії в історії змін і коректного посилання для обміну.",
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
            ("Після завершення практичної роботи студент надає викладачеві доступ до папки ", "normal"),
            ("Хмарний_портфель_Прізвище", "code"),
            (" та подає електронний звіт ", "normal"),
            ("Zvit_PZ25_Prizvyshche.docx", "code"),
            (", який містить:", "normal"),
        ],
        space_after=4,
    )
    add_list_bullet(
        doc,
        "титульну сторінку із зазначенням теми, мети практичного заняття та складу мікрогрупи;",
    )
    add_list_bullet(
        doc,
        [
            ("активне посилання на папку ", "normal"),
            ("Хмарний_портфель_Прізвище", "code"),
            (" та скріншот вікна налаштування прав доступу до робочого аркуша;", "normal"),
        ],
    )
    add_list_bullet(
        doc,
        "активне посилання на хмарний журнал успішності та скріншот умовного форматування й захисту діапазону;",
    )
    add_list_bullet(
        doc,
        [
            ("посилання на спільну інтерактивну презентацію (у звичайному режимі та з параметром ", "normal"),
            ("/copy", "code"),
            (") і скріншот панелі історії версій із зафіксованим внеском учасників;", "normal"),
        ],
    )
    add_list_bullet(
        doc,
        "короткий методичний висновок про переваги та правила безпечного обміну навчальними матеріалами в хмарному середовищі.",
    )

    output_docx = "Praktychne_zanyattya_25_Khmarni_resursy.docx"
    doc.save(output_docx)
    print(f"[OK] Документ успішно збережено: {output_docx}")
    print(f"[OK] Згенеровано 4 схеми у форматах .png та .svg у папці: {os.path.abspath(OUT_DIR)}")


if __name__ == "__main__":
    build_document()