# -*- coding: utf-8 -*-
"""
Генератор самостійної роботи:
"Використання інтерфейсу для установки програм, налаштування системи,
роботи з файлами та каталогами".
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


def _card(ax, x, y, w, h, color, text, fs=14):
    box = FancyBboxPatch((x, y), w, h,
                         boxstyle="round,pad=0.02,rounding_size=0.2",
                         facecolor="#F5F5F7", edgecolor=color, linewidth=1.6)
    ax.add_patch(box)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            fontsize=fs, color="#1D1D1F")


def scheme_pkg_managers():
    fig, ax = plt.subplots(figsize=(12, 4.0))
    ax.set_xlim(0, 14); ax.set_ylim(0, 4.0); ax.axis("off")
    ax.text(7, 3.7, "Графічні менеджери пакетів Linux",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F")
    W, H, y = 3.8, 2.0, 0.9
    items = [
        (0.6, "GNOME Software\n(Ubuntu, Fedora)", "#0071E3"),
        (5.1, "KDE Discover\n(Kubuntu, openSUSE)", "#248A3D"),
        (9.6, "Synaptic\n(класичний GUI)", "#C93400"),
    ]
    for x, text, color in items:
        _card(ax, x, y, W, H, color, text, fs=13)
    save_fig("gui_pkg_managers")


def scheme_settings_categories():
    fig, ax = plt.subplots(figsize=(11, 4.8))
    ax.set_xlim(0, 11); ax.set_ylim(0, 4.8); ax.axis("off")
    ax.text(5.5, 4.5, "Основні категорії налаштувань Linux",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F")
    W, H = 2.8, 1.4
    row1 = [("Дисплей", "#0071E3"), ("Звук", "#248A3D"), ("Мережа", "#C93400")]
    row2 = [("Користувачі", "#6E30A8"), ("Дата й час", "#C4001D"), ("Живлення", "#0071E3")]
    for i, (text, color) in enumerate(row1):
        _card(ax, 0.7 + i * 3.3, 2.5, W, H, color, text, fs=14)
    for i, (text, color) in enumerate(row2):
        _card(ax, 0.7 + i * 3.3, 0.7, W, H, color, text, fs=14)
    save_fig("gui_settings_categories")


def scheme_windows_linux_settings():
    fig, ax = plt.subplots(figsize=(13, 4.4))
    ax.set_xlim(0, 14); ax.set_ylim(0, 4.4); ax.axis("off")
    ax.text(7, 4.1, "Аналогія Windows → Linux",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F")
    W, H = 4.8, 1.1
    pairs = [
        (3.0, "Параметри Windows", "Параметри системи", "#0071E3"),
        (1.7, "Центр оновлення", "Оновлення ПЗ", "#248A3D"),
        (0.4, "Програми й засоби", "Менеджер пакетів", "#C93400"),
    ]
    for y, left, right, color in pairs:
        _card(ax, 0.5, y, W, H, color, left, fs=14)
        _card(ax, 8.7, y, W, H, color, right, fs=14)
        ax.annotate("", xy=(8.6, y + H / 2), xytext=(5.5, y + H / 2),
                    arrowprops=dict(arrowstyle="->", lw=1.6, color="#86868B"))
    save_fig("gui_windows_linux_settings")


def scheme_file_operations():
    fig, ax = plt.subplots(figsize=(12, 3.8))
    ax.set_xlim(0, 14); ax.set_ylim(0, 3.8); ax.axis("off")
    ax.text(7, 3.5, "Основні операції з файлами й каталогами",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F")
    W, H, y = 2.7, 1.6, 1.0
    items = [
        (0.6, "Копіювання", "#0071E3"),
        (3.9, "Переміщення", "#248A3D"),
        (7.2, "Перейменування", "#C93400"),
        (10.5, "Видалення", "#C4001D"),
    ]
    for x, text, color in items:
        _card(ax, x, y, W, H, color, text, fs=14)
    save_fig("gui_file_operations")


def scheme_selfwork_flow():
    fig, ax = plt.subplots(figsize=(14, 3.8))
    ax.set_xlim(0, 14); ax.set_ylim(0, 3.8); ax.axis("off")
    ax.text(7, 3.5, "Етапи виконання самостійної роботи",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F")
    W, H, y, gap = 2.35, 1.6, 1.0, 0.4
    total = 5 * W + 4 * gap
    x0 = (14 - total) / 2
    items = [
        ("Ознайомлення", "#0071E3"),
        ("Встановлення ПЗ", "#248A3D"),
        ("Налаштування", "#C93400"),
        ("Робота з файлами", "#6E30A8"),
        ("Звіт", "#C4001D"),
    ]
    for i, (text, color) in enumerate(items):
        x = x0 + i * (W + gap)
        _card(ax, x, y, W, H, color, text, fs=13)
    for i in range(4):
        xs = x0 + i * (W + gap) + W + 0.03
        xe = x0 + (i + 1) * (W + gap) - 0.03
        ax.annotate("", xy=(xe, y + H / 2), xytext=(xs, y + H / 2),
                    arrowprops=dict(arrowstyle="->", lw=1.5, color="#86868B"))
    save_fig("gui_selfwork_flow")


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


def make_table(doc, headers, rows, widths=None, mono_cols=None):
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
            if val is None or val == "":
                continue
            if mono_cols and c_idx in mono_cols:
                set_run_font(p.add_run(str(val)),
                             name="Consolas", size=12, color="C0392B")
            else:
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
    set_run_font(p.add_run("Тема: Використання інтерфейсу для установки програм, "
                           "налаштування системи, роботи з файлами та каталогами"),
                 size=14, bold=True)

    # ---------- Мета ----------
    heading(doc, "Мета")
    para(doc, "Досліджувати способи встановлення/видалення програм через "
              "графічні менеджери пакетів Linux та налаштування системи через "
              "GUI-інструменти. Розвивати навички перенесення знань з однієї "
              "ОС на іншу через аналогію (налаштування Windows і Linux). "
              "Виховувати відповідальність при внесенні змін до системних "
              "налаштувань та встановленні ПЗ.")

    # ---------- Обладнання ----------
    heading(doc, "Обладнання та програмне забезпечення")
    equipment = [
        "Персональний комп'ютер з ОС Linux (Ubuntu 22.04 LTS або новіша).",
        "Графічний менеджер пакетів GNOME Software (Ubuntu Software) або KDE Discover.",
        "Системна утиліта «Параметри» (Settings) та файловий менеджер Nautilus.",
        "Інструкційні картки.",
        "Засоби оформлення звіту (LibreOffice Writer або MS Word) та скріншотів.",
    ]
    for i, e in enumerate(equipment, 1):
        numbered_paren(doc, i, e)

    # ---------- Література ----------
    heading(doc, "Література")
    lit = [
        "Таненбаум А., Бос Г. Операційні системи: проектування та реалізація. "
        "Київ : Вильямс, 2015.",
        "Томпсон Д., Черніченко В. Операційні системи. Київ : Кондор, 2017.",
        "Загорулько М. І., Сідоров О. М. Операційні системи: практикум. "
        "Київ : Наукова думка, 2019.",
    ]
    for l in lit:
        lit_item(doc, l)

    # ---------- Завдання ----------
    heading(doc, "Завдання самостійної роботи")
    tasks = [
        "Опрацювати теоретичний матеріал щодо способів встановлення та "
        "видалення програм через графічні менеджери пакетів.",
        "Дослідити основні категорії налаштувань системи через GUI-утиліту "
        "«Параметри» та змінити три параметри (тема, роздільна здатність, мова).",
        "Виконати базові операції з файлами й каталогами у файловому "
        "менеджері Nautilus (створення, копіювання, переміщення, видалення).",
        "Заповнити таблицю порівняння двох програм з менеджера пакетів.",
        "Скласти коротку пам'ятку «Безпечне внесення змін до системи».",
        "Оформити звіт і підготуватися до його захисту.",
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
        "знання основних графічних менеджерів пакетів Linux та їхніх можливостей;",
        "уміння встановлювати та видаляти програми через GUI без терміналу;",
        "навички роботи з утилітою «Параметри» та зміни системних налаштувань;",
        "уміння виконувати базові файлові операції у графічному менеджері;",
        "здатність переносити навички Windows на Linux через аналогію;",
        "усвідомлення відповідальності при зміні системних параметрів.",
    ]
    for r in results:
        bullet(doc, r)

    # ---------- Перелік опрацьовуваних питань ----------
    heading(doc, "Перелік опрацьовуваних питань")
    topics = [
        "Поняття пакета та менеджера пакетів у Linux.",
        "Графічні менеджери пакетів: GNOME Software, KDE Discover, Synaptic.",
        "Встановлення та видалення програм через GUI.",
        "Оновлення програм і системи через графічні засоби.",
        "Утиліта «Параметри»: основні категорії.",
        "Зміна системних налаштувань без ризику (тема, звук, мова).",
        "Файловий менеджер Nautilus: базові операції.",
        "Робота з каталогами та шляхами у GUI.",
        "Аналогія налаштувань Windows → Linux.",
        "Правила безпечного внесення змін до системи.",
    ]
    for t in topics:
        lit_item(doc, t)

    # ---------- Теоретичні відомості ----------
    heading(doc, "Теоретичні відомості (стислий огляд)")

    heading(doc, "1. Менеджери пакетів і способи встановлення програм",
            color="2E75B6")
    para(doc, "У Linux програми розповсюджуються у вигляді пакетів — "
              "спеціальним чином упакованих архівів з кодом, бібліотеками та "
              "описом залежностей. Керує встановленням і видаленням пакетів "
              "менеджер пакетів. Він автоматично завантажує залежності й "
              "перевіряє цілісність. У більшості дистрибутивів існує два "
              "інтерфейси до менеджера пакетів: командний (apt, dnf, pacman) "
              "та графічний (GNOME Software, KDE Discover, Synaptic).")
    para(doc, "У цій роботі ми досліджуємо саме графічні засоби — вони "
              "наочніші та зрозуміліші для користувача-початківця.")

    doc.add_picture(os.path.join(OUTPUT_DIR, "gui_pkg_managers.png"),
                    width=Cm(15.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

    heading(doc, "2. Налаштування системи через графічну утиліту",
            color="2E75B6")
    para(doc, "Утиліта «Параметри» (Settings) — централізоване місце для "
              "зміни системних параметрів. У ній зібрані практично всі "
              "категорії, з якими працює користувач: відображення, звук, "
              "мережа, користувачі, дата й час, живлення. Зміна параметрів "
              "у цій утиліті не потребує прав адміністратора для більшості "
              "пунктів, окрім тих, що стосуються облікових записів і "
              "системних оновлень.")

    doc.add_picture(os.path.join(OUTPUT_DIR, "gui_settings_categories.png"),
                    width=Cm(15.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

    callout(doc,
            "Перед зміною будь-якого системного параметра слід "
            "зафіксувати його початкове значення у звіті. Це дає змогу "
            "повернути систему до попереднього стану, якщо новий параметр "
            "виявиться невдалим.",
            fill="FFF4E5", border="C93400")

    heading(doc, "3. Аналогія Windows → Linux для налаштувань", color="2E75B6")
    para(doc, "Для студента, який звик до Windows, перехід на Linux "
              "полегшується, якщо зіставити знайомі елементи з їхніми "
              "аналогами. Більшість функцій у Linux є, але вони можуть "
              "мати інші назви або розташування. Головне — зрозуміти "
              "принцип: будь-яке налаштування шукають у відповідній "
              "категорії, а не «десь у глибині системи».")

    doc.add_picture(os.path.join(OUTPUT_DIR, "gui_windows_linux_settings.png"),
                    width=Cm(15.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

    heading(doc, "4. Робота з файлами та каталогами у GUI", color="2E75B6")
    para(doc, "Файловий менеджер Nautilus — стандартний засіб перегляду "
              "файлів у GNOME. Він надає ті ж самі операції, що й провідник "
              "Windows: створення папок, копіювання, переміщення, "
              "перейменування, видалення. Ключова відмінність — "
              "використання гарячих клавіш: створення папки — "
              "Ctrl + Shift + N, копіювання — Ctrl + C, вставлення — "
              "Ctrl + V, перейменування — F2, видалення — Delete або "
              "Shift + Delete.")

    doc.add_picture(os.path.join(OUTPUT_DIR, "gui_file_operations.png"),
                    width=Cm(15.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

    heading(doc, "5. Відповідальність при внесенні змін", color="2E75B6")
    para(doc, "Деякі дії можуть призвести до втрати даних або "
              "непрацездатності системи: видалення системних файлів, "
              "встановлення неперевірених програм зі сторонніх джерел, "
              "зміна параметрів ядра, використання команди sudo без "
              "розуміння її наслідків. Перед будь-якою суттєвою зміною "
              "слід переконатися, що ви розумієте, що саме змінюєте, і "
              "маєте резервну копію важливих даних.")

    # ---------- Етапи ----------
    heading(doc, "Етапи виконання самостійної роботи")
    para(doc, "Самостійна робота складається з п'яти послідовних етапів: "
              "ознайомлення з теоретичним матеріалом, встановлення програм "
              "через менеджер пакетів, зміна системних налаштувань, робота з "
              "файлами й каталогами, оформлення звіту.")

    doc.add_picture(os.path.join(OUTPUT_DIR, "gui_selfwork_flow.png"),
                    width=Cm(15.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

    # ---------- Інструкційна картка ----------
    heading(doc, "Інструкційна картка практичного завдання")
    para(doc, "Нижче наведено покрокові інструкції для основної частини "
              "роботи. У колонці «Альтернатива» подано команду терміналу, "
              "яка виконує ту саму дію — її використання не є обов'язковим, "
              "але допоможе зрозуміти, що саме відбувається «за лаштунками» "
              "графічного інтерфейсу.")

    make_table(doc,
        ["№", "Дія (графічний інтерфейс)", "Альтернатива (термінал)",
         "Очікуваний результат"],
        [
            ["1", "Відкрити GNOME Software через Огляд програм",
             "gnome-software", "Запущено менеджер пакетів"],
            ["2", "У пошуку ввести «GIMP»", "apt search gimp",
             "Список знайдених програм"],
            ["3", "Натиснути «Встановити» на картці GIMP",
             "sudo apt install gimp", "GIMP встановлено"],
            ["4", "Перевірити наявність програми у меню",
             "which gimp", "Знайдено шлях до програми"],
            ["5", "Відкрити «Параметри» через Огляд програм",
             "gnome-control-center", "Вікно налаштувань"],
            ["6", "Змінити тему оформлення у розділі «Вигляд»",
             "gsettings set org.gnome.desktop.interface color-scheme "
             "'prefer-dark'", "Активовано темну тему"],
            ["7", "Відкрити файловий менеджер Nautilus",
             "nautilus", "Вікно з файлами"],
            ["8", "Створити папку «Звіт» (Ctrl + Shift + N)",
             "mkdir ~/Звіт", "Створено папку"],
            ["9", "Скопіювати файл у папку (Ctrl + C, Ctrl + V)",
             "cp file1 ~/Звіт/", "Копію створено"],
            ["10", "Перейменувати файл (F2)",
             "mv file1 file1_new", "Файл перейменовано"],
            ["11", "Видалити програму GIMP у GNOME Software",
             "sudo apt remove gimp", "GIMP видалено"],
        ],
        widths=[1.0, 5.5, 4.5, 4.8],
        mono_cols=[2])

    # ---------- Завдання на заповнення таблиці ----------
    heading(doc, "Завдання на заповнення таблиці")

    para(doc, "Таблиця 1. Порівняйте дві програми з менеджера пакетів "
              "(наприклад, GIMP і Inkscape або VLC і Audacity). Заповніть "
              "усі клітинки на основі інформації, що відображається у "
              "GNOME Software.")

    make_table(doc,
        ["Критерій", "Програма 1", "Програма 2"],
        [
            ["Назва програми", "", ""],
            ["Призначення", "", ""],
            ["Розмір (МБ)", "", ""],
            ["Версія", "", ""],
            ["Розробник", "", ""],
            ["Ліцензія", "", ""],
            ["Чи встановлена зараз", "", ""],
        ],
        widths=[5.5, 5.5, 5.5])

    para(doc, "Таблиця 2. Зафіксуйте зміни, які ви внесли до системних "
              "налаштувань, та їхні початкові значення.")

    make_table(doc,
        ["Параметр", "Значення до зміни", "Значення після зміни",
         "Призначення параметра"],
        [
            ["Тема оформлення", "", "", ""],
            ["Роздільна здатність екрана", "", "", ""],
            ["Мова системи / розкладка", "", "", ""],
            ["Фон робочого столу", "", "", ""],
            ["Гучність системи", "", "", ""],
        ],
        widths=[4.0, 3.8, 3.8, 4.4])

    # ---------- Теоретичні питання ----------
    heading(doc, "Теоретичні питання для самоперевірки")
    questions = [
        "Що таке пакет і менеджер пакетів у Linux?",
        "Які графічні менеджери пакетів ви знаєте?",
        "Як встановити програму через GNOME Software?",
        "Як видалити програму через GUI?",
        "Які категорії налаштувань доступні в утиліті «Параметри»?",
        "Як змінити тему оформлення системи?",
        "Які базові операції з файлами виконує Nautilus?",
        "Яка гаряча клавіша створює нову папку у Nautilus?",
        "Чому перед зміною системних параметрів слід фіксувати початкові значення?",
        "Які дії можуть призвести до втрати даних або порушення роботи системи?",
    ]
    for q in questions:
        lit_item(doc, q)

    # ---------- Рекомендації до звіту ----------
    heading(doc, "Рекомендації до оформлення звіту")
    para(doc, "Звіт оформлюють у текстовому редакторі (LibreOffice Writer або "
              "MS Word) у форматі .docx. Обсяг — 4–6 сторінок. Шрифт — "
              "Times New Roman, 14 pt, інтервал 1,15, поля 2 см з усіх боків. "
              "Обов'язкові елементи звіту: титульна сторінка, мета й завдання "
              "роботи, короткий опис виконаних кроків зі скріншотами, "
              "заповнені таблиці 1 і 2, пам'ятка «Безпечне внесення змін до "
              "системи», висновки, перелік використаних джерел. "
              "Скріншоти вікон менеджера пакетів, налаштувань і файлового "
              "менеджера — обов'язкові.")

    # ---------- Критерії оцінювання ----------
    heading(doc, "Критерії оцінювання")
    make_table(doc,
        ["Критерій", "Бали"],
        [
            ["Розуміння способів встановлення ПЗ через GUI", "2"],
            ["Володіння навичками роботи з «Параметрами» системи", "2"],
            ["Вміння працювати з файлами й каталогами у GUI", "2"],
            ["Правильність виконання практичних завдань", "3"],
            ["Якість оформлення звіту та наявність скріншотів", "2"],
            ["Захист роботи (відповіді на питання)", "2"],
            ["Разом", "13"],
        ],
        widths=[12.0, 4.0])

    para(doc, "Шкала переведення балів: 12–13 — «відмінно»; 10–11 — «добре»; "
              "7–9 — «задовільно»; 1–6 — «незадовільно».")

    doc.save("Самостійна_робота_Інтерфейс_установка_програм.docx")
    print("✅ Готово: Самостійна_робота_Інтерфейс_установка_програм.docx")
    print(f"📁 Схеми збережено в папці '{OUTPUT_DIR}/'")


# ============================================================
#                         MAIN
# ============================================================
if __name__ == "__main__":
    print("→ Генерація схем...")
    scheme_pkg_managers()
    scheme_settings_categories()
    scheme_windows_linux_settings()
    scheme_file_operations()
    scheme_selfwork_flow()
    print("→ Схеми готові.")
    print("→ Збірка docx...")
    build_document()