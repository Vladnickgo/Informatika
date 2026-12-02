# -*- coding: utf-8 -*-
"""
Генератор самостійної роботи: "Використання довідкової системи".
Дисципліна: Основи операційних систем.
"""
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

plt.rcParams["svg.fonttype"] = "none"
plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial", "Helvetica"]

OUTPUT_DIR = "output"
os.makedirs(OUTPUT_DIR, exist_ok=True)


# ============================================================
#                        СХЕМИ
# ============================================================
def save_fig(name):
    plt.savefig(os.path.join(OUTPUT_DIR, f"{name}.png"),
                dpi=220, bbox_inches="tight", pad_inches=0.15)
    plt.savefig(os.path.join(OUTPUT_DIR, f"{name}.svg"),
                bbox_inches="tight", pad_inches=0.15)
    plt.close()


def _card(ax, x, y, w, h, color, text, fs=15):
    box = FancyBboxPatch((x, y), w, h,
                         boxstyle="round,pad=0.02,rounding_size=0.2",
                         facecolor="#F5F5F7", edgecolor=color, linewidth=1.6)
    ax.add_patch(box)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            fontsize=fs, color="#1D1D1F")


def scheme_help_purpose():
    fig, ax = plt.subplots(figsize=(10, 3.8))
    ax.set_xlim(0, 10); ax.set_ylim(0, 3.8); ax.axis("off")
    ax.text(5, 3.5, "Навіщо потрібна довідкова система",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F")
    W, H, y = 2.8, 1.6, 1.0
    items = [
        (0.5, "Виникає питання", "#0071E3"),
        (3.7, "Довідкова система", "#248A3D"),
        (6.9, "Знайдене рішення", "#6E30A8"),
    ]
    for x, text, color in items:
        _card(ax, x, y, W, H, color, text)
    ax.annotate("", xy=(3.65, y + H / 2), xytext=(3.35, y + H / 2),
                arrowprops=dict(arrowstyle="->", lw=1.6, color="#86868B"))
    ax.annotate("", xy=(6.85, y + H / 2), xytext=(6.55, y + H / 2),
                arrowprops=dict(arrowstyle="->", lw=1.6, color="#86868B"))
    save_fig("help_purpose")


def scheme_help_access_ways():
    fig, ax = plt.subplots(figsize=(12, 3.8))
    ax.set_xlim(0, 12); ax.set_ylim(0, 3.8); ax.axis("off")
    ax.text(6, 3.5, "Способи виклику довідки",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F")
    W, H, y = 2.7, 1.6, 1.0
    items = [
        (0.15, "Клавіша F1", "#0071E3"),
        (3.15, "Кнопка «?»", "#248A3D"),
        (6.15, "Меню «Довідка»", "#C93400"),
        (9.15, "Пошук у провіднику", "#6E30A8"),
    ]
    for x, text, color in items:
        _card(ax, x, y, W, H, color, text)
    save_fig("help_access_ways")


def scheme_help_window_parts():
    fig, ax = plt.subplots(figsize=(11, 5.2))
    ax.set_xlim(0, 11); ax.set_ylim(0, 5.2); ax.axis("off")
    ax.text(5.5, 4.9, "Будова вікна довідки",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F")
    W, H = 4.8, 1.5
    items = [
        (0.7, 2.85, "Поле пошуку", "#0071E3"),
        (5.9, 2.85, "Список тем", "#248A3D"),
        (0.7, 0.95, "Вікно змісту", "#C93400"),
        (5.9, 0.95, "Кнопки навігації", "#6E30A8"),
    ]
    for x, y, text, color in items:
        _card(ax, x, y, W, H, color, text)
    save_fig("help_window_parts")


def scheme_help_search_strategy():
    fig, ax = plt.subplots(figsize=(12, 3.8))
    ax.set_xlim(0, 14); ax.set_ylim(0, 3.8); ax.axis("off")
    ax.text(7, 3.5, "Стратегія пошуку в довідці",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F")
    W, H, y = 2.9, 1.6, 1.0
    items = [
        (0.4, "Ключове слово", "#0071E3"),
        (3.8, "Результати пошуку", "#248A3D"),
        (7.2, "Уточнення запиту", "#C93400"),
        (10.6, "Читання теми", "#6E30A8"),
    ]
    for x, text, color in items:
        _card(ax, x, y, W, H, color, text)
    arrows = [(3.35, 3.75), (6.75, 7.15), (10.15, 10.55)]
    for xs, xe in arrows:
        ax.annotate("", xy=(xe, y + H / 2), xytext=(xs, y + H / 2),
                    arrowprops=dict(arrowstyle="->", lw=1.6, color="#86868B"))
    save_fig("help_search_strategy")


def scheme_help_flow():
    fig, ax = plt.subplots(figsize=(13, 3.8))
    ax.set_xlim(0, 15); ax.set_ylim(0, 3.8); ax.axis("off")
    ax.text(7.5, 3.5, "Етапи виконання самостійної роботи",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F")
    W, H, y, gap = 2.4, 1.6, 1.0, 0.5
    total = 5 * W + 4 * gap
    x0 = (15 - total) / 2
    items = [
        ("Ознайомлення", "#0071E3"),
        ("Пошук у довідці", "#248A3D"),
        ("Практика", "#C93400"),
        ("Оформлення", "#6E30A8"),
        ("Самоперевірка", "#C4001D"),
    ]
    for i, (text, color) in enumerate(items):
        x = x0 + i * (W + gap)
        _card(ax, x, y, W, H, color, text, fs=14)
    for i in range(4):
        xs = x0 + i * (W + gap) + W + 0.05
        xe = x0 + (i + 1) * (W + gap) - 0.05
        ax.annotate("", xy=(xe, y + H / 2), xytext=(xs, y + H / 2),
                    arrowprops=dict(arrowstyle="->", lw=1.5, color="#86868B"))
    save_fig("help_flow")


# ============================================================
#                     ДОПОМІЖНІ (docx)
# ============================================================
def set_run_font(run, name="Times New Roman", size=14, bold=False,
                 italic=False, color=None):
    run.font.name = name
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    if color:
        run.font.color.rgb = RGBColor.from_string(color)
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    for attr in ["w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"]:
        rFonts.set(qn(attr), name)


def set_default_style(doc):
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(14)
    rPr = style.element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    for attr in ["w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"]:
        rFonts.set(qn(attr), "Times New Roman")
    style.paragraph_format.line_spacing = 1.15
    style.paragraph_format.space_after = Pt(5)


def para(doc, text, size=14, bold=False, color=None, align=None,
         space_after=5):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    pf = p.paragraph_format
    pf.space_after = Pt(space_after)
    pf.line_spacing = 1.15
    if text:
        run = p.add_run(text)
        set_run_font(run, size=size, bold=bold, color=color)
    return p


def heading(doc, text, color="1F4E79", size=14):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(10)
    pf.space_after = Pt(5)
    pf.line_spacing = 1.15
    run = p.add_run(text)
    set_run_font(run, size=size, bold=True, color=color)
    return p


def bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    pf = p.paragraph_format
    pf.left_indent = Cm(1.0)
    pf.space_after = Pt(3)
    pf.line_spacing = 1.15
    set_run_font(p.add_run(text))


def numbered_paren(doc, idx, text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent = Cm(1.0)
    pf.space_after = Pt(3)
    pf.line_spacing = 1.15
    set_run_font(p.add_run(f"{idx}) {text}"))


def lit_item(doc, text):
    p = doc.add_paragraph(style="List Number")
    pf = p.paragraph_format
    pf.left_indent = Cm(1.0)
    pf.space_after = Pt(3)
    pf.line_spacing = 1.15
    set_run_font(p.add_run(text))


def callout(doc, text, fill="E8F1FB", border="0071E3"):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    cell.width = Cm(16.0)

    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)

    tcBorders = OxmlElement("w:tcBorders")
    for side in ["top", "bottom", "right"]:
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:val"), "nil")
        tcBorders.append(el)
    left = OxmlElement("w:left")
    left.set(qn("w:val"), "single")
    left.set(qn("w:sz"), "28")
    left.set(qn("w:space"), "0")
    left.set(qn("w:color"), border)
    tcBorders.append(left)
    tcPr.append(tcBorders)

    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    set_run_font(p.add_run(text), size=13)

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_after = Pt(4)


def make_table(doc, headers, rows, widths=None):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    hdr = table.rows[0]
    for i, h in enumerate(headers):
        cell = hdr.cells[i]
        cell.text = ""
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.15
        set_run_font(p.add_run(h), bold=True, color="FFFFFF")
        tcPr = cell._tc.get_or_add_tcPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), "1F4E79")
        tcPr.append(shd)

    trPr = hdr._tr.get_or_add_trPr()
    tblHeader = OxmlElement("w:tblHeader")
    tblHeader.set(qn("w:val"), "true")
    trPr.append(tblHeader)

    for r_idx, row_data in enumerate(rows, start=1):
        for c_idx, val in enumerate(row_data):
            cell = table.rows[r_idx].cells[c_idx]
            cell.text = ""
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.15
            set_run_font(p.add_run(str(val)))

    if widths:
        for i, w in enumerate(widths):
            table.columns[i].width = Cm(w)
            for row in table.rows:
                row.cells[i].width = Cm(w)

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_after = Pt(4)


def add_page_number_footer(section):
    footer = section.footer
    p = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run._r.append(fld_begin)
    run._r.append(instr)
    run._r.append(fld_end)
    set_run_font(run, size=11)


# ============================================================
#                     ЗБІРКА ДОКУМЕНТА
# ============================================================
def build_document():
    doc = Document()
    set_default_style(doc)

    section = doc.sections[0]
    section.left_margin = Cm(2.0)
    section.right_margin = Cm(2.0)
    section.top_margin = Cm(1.5)
    section.bottom_margin = Cm(1.5)
    add_page_number_footer(section)

    # ---------- Заголовок ----------
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(4)
    set_run_font(p.add_run("САМОСТІЙНА РОБОТА"),
                 size=16, bold=True, color="1F4E79")

    # ---------- Тема ----------
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(10)
    set_run_font(p.add_run("Тема: Використання довідкової системи"),
                 size=14, bold=True)

    # ---------- Мета ----------
    heading(doc, "Мета")
    para(doc, "Формувати вміння ефективно користуватися вбудованою довідковою "
              "системою Windows (F1, довідка провідника, пошук тем). Розвивати "
              "здатність до самонавчання через пошук необхідної інформації в "
              "довідкових матеріалах. Виховувати самостійність та ініціативність "
              "у вирішенні проблем без звернення до викладача.")

    # ---------- Обладнання ----------
    heading(doc, "Обладнання та програмне забезпечення")
    equipment = [
        "Персональний комп'ютер з операційною системою Windows 10/11.",
        "Вбудована довідкова система Windows (F1, «Довідка Windows», довідка провідника).",
        "Інструкційні картки.",
        "Засоби для оформлення звіту (MS Word або LibreOffice Writer).",
    ]
    for i, e in enumerate(equipment, 1):
        numbered_paren(doc, i, e)

    # ---------- Література ----------
    heading(doc, "Література")
    lit = [
        "Погребняк Б. І., Булаєнко М. В. Операційні системи : навч. посіб. "
        "Харків. нац. ун-т міськ. госп-ва ім. О. М. Бекетова. Харків : "
        "ХНУМГ ім. О. М. Бекетова, 2018.",
        "Сільвестр В., Гансен П. Основи операційних систем. Київ : Нова Книга, 2016.",
        "Таненбаум А., Бос Г. Операційні системи: проектування та реалізація. "
        "Київ : Вильямс, 2015.",
    ]
    for l in lit:
        lit_item(doc, l)

    # ---------- Завдання ----------
    heading(doc, "Завдання самостійної роботи")
    tasks = [
        "Опрацювати теоретичний матеріал про призначення та різновиди "
        "довідкової системи Windows.",
        "Навчитися викликати довідку трьома способами: клавішею F1, кнопкою "
        "«?» та через меню «Довідка».",
        "Виконати пошук п'яти тем у вбудованій довідці Windows за ключовими словами.",
        "Дослідити довідку провідника Windows та знайти відповіді на 3 проблемні питання.",
        "Скласти власну пам'ятку-інструкцію «Як швидко знайти довідку в Windows».",
        "Оформити звіт за результатами роботи та підготуватися до його захисту.",
    ]
    for t in tasks:
        lit_item(doc, t)

    # ---------- Терміни ----------
    heading(doc, "Терміни виконання")
    para(doc, "Робота виконується протягом двох академічних тижнів з моменту "
              "видачі завдання. Оформлений звіт подається на перевірку не "
              "пізніше ніж за три дні до проведення тематичного заліку з "
              "дисципліни.")

    # ---------- Очікувані результати ----------
    heading(doc, "Очікувані результати")
    results = [
        "знання призначення та складових довідкової системи Windows;",
        "уміння швидко викликати довідку клавішею F1, кнопкою «?» і через меню;",
        "уміння користуватися пошуком за ключовим словом та переглядати результати;",
        "здатність самостійно знаходити відповіді на проблемні питання;",
        "навичка оформлення результатів роботи у вигляді звіту.",
    ]
    for r in results:
        bullet(doc, r)

    # ---------- Перелік опрацьовуваних питань ----------
    heading(doc, "Перелік опрацьовуваних питань")
    topics = [
        "Поняття довідкової системи, її роль у самонавчанні користувача.",
        "Різновиди довідки в операційній системі Windows.",
        "Призначення клавіші F1 та її поведінка в різних програмах.",
        "Довідка провідника Windows: як її викликати та що в ній шукати.",
        "Вікно «Довідка Windows»: основні елементи.",
        "Пошук теми за ключовим словом.",
        "Навігація по довідці: назад, уперед, покажчик.",
        "Робота з результатами пошуку та читання теми.",
        "Контекстна довідка в діалогових вікнах.",
        "Самостійний пошук відповідей на проблемні питання.",
    ]
    for t in topics:
        lit_item(doc, t)

    # ---------- Теоретичні відомості ----------
    heading(doc, "Теоретичні відомості (стислий огляд)")

    heading(doc, "1. Призначення довідкової системи", color="2E75B6")
    para(doc, "Довідкова система — це вбудована в програму або операційну систему "
              "сукупність текстів, що містять інструкції, пояснення та відповіді "
              "на типові питання користувача. Її основне призначення — дати змогу "
              "людині самостійно знайти рішення без звернення до підручника чи "
              "викладача.")
    para(doc, "Для майбутнього вчителя інформатики вміння користуватися довідкою "
              "є особливо важливим: воно формує навичку самонавчання, яку згодом "
              "можна передати учням початкової школи.")

    doc.add_picture(os.path.join(OUTPUT_DIR, "help_purpose.png"), width=Cm(15.5))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

    heading(doc, "2. Способи виклику довідки в Windows", color="2E75B6")
    para(doc, "У більшості програм існує три основні способи викликати довідку. "
              "Перший — натиснути клавішу F1 на клавіатурі. Другий — скористатися "
              "кнопкою «?» у правому верхньому куті вікна програми. Третій — "
              "відкрити меню «Довідка» у рядку меню. У провіднику Windows довідку "
              "можна також викликати через пошук у рядку адреси.")

    doc.add_picture(os.path.join(OUTPUT_DIR, "help_access_ways.png"), width=Cm(15.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

    callout(doc,
            "Клавіша F1 не завжди працює: у деяких програмах її може бути "
            "перепризначено або програма може не мати вбудованої довідки. "
            "У такому разі слід скористатися кнопкою «?» або меню «Довідка».",
            fill="FFF4E5", border="C93400")

    heading(doc, "3. Будова вікна довідки та навігація", color="2E75B6")
    para(doc, "Вікно довідки Windows має типову структуру. У верхній частині "
              "розташоване поле пошуку, у яке вводять ключове слово або фразу. "
              "Нижче — список знайдених тем. Праворуч відкривається вікно змісту "
              "обраної теми. Для переміщення між сторінками використовують кнопки "
              "«Назад» і «Вперед», а також покажчик — впорядкований за алфавітом "
              "список усіх розділів довідки.")

    doc.add_picture(os.path.join(OUTPUT_DIR, "help_window_parts.png"), width=Cm(15.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

    make_table(doc,
        ["Елемент вікна", "Призначення"],
        [
            ["Поле пошуку", "Введення ключового слова або фрази для пошуку"],
            ["Список тем", "Перелік знайдених розділів довідки"],
            ["Вікно змісту", "Текст обраної теми з інструкціями"],
            ["Кнопки «Назад» / «Вперед»", "Переміщення між переглянутими темами"],
            ["Покажчик", "Алфавітний список усіх розділів довідки"],
        ],
        widths=[6.0, 10.0])

    heading(doc, "4. Пошук теми та робота з результатами", color="2E75B6")
    para(doc, "Ефективний пошук у довідці складається з чотирьох кроків. Спочатку "
              "формулюють запит: добирають одне-два ключові слова, що найточніше "
              "описують проблему. Далі переглядають результати й обирають тему, "
              "заголовок якої найкраще відповідає запиту. Якщо результатів надто "
              "багато або вони не відповідають очікуванням, запит уточнюють. "
              "Насамкінець читають обрану тему й застосовують знайдене рішення на "
              "практиці.")

    doc.add_picture(os.path.join(OUTPUT_DIR, "help_search_strategy.png"), width=Cm(15.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

    callout(doc,
            "Запит у довідці краще формулювати коротко: два-три ключові слова "
            "дають точніший результат, ніж довге речення. Наприклад, замість "
            "«як мені змінити тему оформлення у Windows» доцільно ввести "
            "«зміна теми».",
            fill="E8F6EE", border="248A3D")

    # ---------- Етапи ----------
    heading(doc, "Етапи виконання самостійної роботи")
    para(doc, "Самостійна робота складається з п'яти послідовних етапів. На "
              "першому студент ознайомлюється з теоретичним матеріалом. На "
              "другому — виконує пошук тем у довідці Windows. На третьому — "
              "практично застосовує знайдені інструкції. На четвертому — "
              "оформлює звіт. На п'ятому — перевіряє власні результати за "
              "теоретичними питаннями.")

    doc.add_picture(os.path.join(OUTPUT_DIR, "help_flow.png"), width=Cm(15.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

    # ---------- Інструкційна картка ----------
    heading(doc, "Інструкційна картка практичного завдання")
    para(doc, "Нижче наведено покрокові команди для виконання основної частини "
              "самостійної роботи. Результати кожного кроку слід фіксувати у звіті.")

    make_table(doc,
        ["№", "Дія", "Команда / шлях", "Очікуваний результат"],
        [
            ["1", "Відкрити провідник", "Win + E", "Відкривається вікно провідника"],
            ["2", "Викликати довідку", "F1", "Відкривається «Довідка Windows»"],
            ["3", "Ввести запит", "«зміна теми»", "Список знайдених тем"],
            ["4", "Обрати тему", "Клік по заголовку", "Відкривається текст теми"],
            ["5", "Скопіювати фрагмент", "Ctrl + C", "Фрагмент у буфері обміну"],
            ["6", "Вставити у звіт", "Ctrl + V", "Текст у документі звіту"],
            ["7", "Перевірити кнопку «?»", "Клік по «?» у провіднику", "Контекстна довідка"],
            ["8", "Повторити для 5 запитів", "—", "5 відповідей у звіті"],
            ["9", "Зберегти звіт", "Ctrl + S", "Файл звіту на диску"],
        ],
        widths=[1.2, 4.0, 5.0, 5.8])

    # ---------- Завдання на заповнення таблиці ----------
    heading(doc, "Завдання на заповнення таблиці")
    para(doc, "У звіті заповніть наведену таблицю за результатами пошуку в "
              "довідці Windows. Для кожного запиту вкажіть знайдену тему, "
              "ключове слово-підказку та коротку відповідь.")

    make_table(doc,
        ["№", "Запит", "Знайдена тема", "Ключове слово", "Відповідь"],
        [
            ["1", "Як змінити тему оформлення?", "", "", ""],
            ["2", "Як змінити роздільну здатність екрана?", "", "", ""],
            ["3", "Як змінити мову розкладки клавіатури?", "", "", ""],
            ["4", "Як видалити папку?", "", "", ""],
            ["5", "Як знайти файл у провіднику?", "", "", ""],
        ],
        widths=[1.0, 5.0, 3.5, 3.0, 3.5])

    # ---------- Теоретичні питання ----------
    heading(doc, "Теоретичні питання для самоперевірки")
    questions = [
        "Що називають довідковою системою?",
        "Які способи виклику довідки в Windows ви знаєте?",
        "Яке призначення клавіші F1?",
        "Як викликати довідку провідника Windows?",
        "Як скористатися пошуком у довідці?",
        "Що таке контекстна довідка?",
        "Як повернутися до попередньої переглянутої теми?",
        "Які елементи вікна довідки вам відомі?",
        "Як уточнити запит, якщо пошук не дає потрібного результату?",
        "Чому довідкова система важлива для самостійного навчання?",
    ]
    for q in questions:
        lit_item(doc, q)

    # ---------- Рекомендації до звіту ----------
    heading(doc, "Рекомендації до оформлення звіту")
    para(doc, "Звіт оформлюють у текстовому редакторі (MS Word або LibreOffice "
              "Writer) у форматі .docx. Обсяг — 3–5 сторінок. Шрифт — Times New "
              "Roman, 14 pt, інтервал 1,15, поля 2 см з усіх боків. Структура "
              "звіту: титульна сторінка (назва закладу, тема, ПІБ студента, курс, "
              "група), мета роботи, завдання, хід виконання зі скріншотами, "
              "заповнена таблиця, висновки, перелік використаних джерел. "
              "Скріншоти вікон довідки обов'язкові.")

    # ---------- Критерії оцінювання ----------
    heading(doc, "Критерії оцінювання")
    make_table(doc,
        ["Критерій", "Бали"],
        [
            ["Розуміння призначення довідкової системи", "2"],
            ["Володіння способами виклику довідки (F1, «?», меню)", "3"],
            ["Уміння користуватися пошуком у довідці", "3"],
            ["Правильність виконання практичних завдань", "3"],
            ["Якість оформлення звіту", "1"],
            ["Захист роботи (відповіді на питання)", "1"],
            ["Разом", "13"],
        ],
        widths=[12.0, 4.0])

    para(doc, "Шкала переведення балів: 12–13 — «відмінно»; 10–11 — «добре»; "
              "7–9 — «задовільно»; 1–6 — «незадовільно».")

    doc.save("Самостійна_робота_Довідкова_система.docx")
    print("✅ Готово: Самостійна_робота_Довідкова_система.docx")
    print(f"📁 Схеми збережено в папці '{OUTPUT_DIR}/'")


# ============================================================
#                         MAIN
# ============================================================
if __name__ == "__main__":
    print("→ Генерація схем...")
    scheme_help_purpose()
    scheme_help_access_ways()
    scheme_help_window_parts()
    scheme_help_search_strategy()
    scheme_help_flow()
    print("→ Схеми готові.")
    print("→ Збірка docx...")
    build_document()