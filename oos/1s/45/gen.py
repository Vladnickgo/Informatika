# -*- coding: utf-8 -*-
"""
Генератор практичного заняття:
"Використання графічних інструментів для адміністрування операційної системи".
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


def scheme_admin_tools_comparison():
    fig, ax = plt.subplots(figsize=(13, 4.8))
    ax.set_xlim(0, 14); ax.set_ylim(0, 4.8); ax.axis("off")
    ax.text(7, 4.5, "Адміністративні інструменти: Windows ↔ Linux",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F")
    W, H = 5.0, 1.15
    pairs = [
        (3.0, "Керування комп'ютером", "Налаштування системи", "#0071E3"),
        (1.7, "Панель керування", "GNOME Settings", "#248A3D"),
        (0.4, "Керування дисками", "GParted", "#C93400"),
    ]
    # header labels
    ax.text(3.0, 4.15, "Windows", ha="center", va="center",
            fontsize=13, fontweight="bold", color="#86868B")
    ax.text(11.0, 4.15, "Linux", ha="center", va="center",
            fontsize=13, fontweight="bold", color="#86868B")
    for y, left, right, color in pairs:
        _card(ax, 0.5, y, W, H, color, left, fs=14)
        _card(ax, 8.5, y, W, H, color, right, fs=14)
        ax.annotate("", xy=(8.4, y + H / 2), xytext=(5.6, y + H / 2),
                    arrowprops=dict(arrowstyle="->", lw=1.6, color="#86868B"))
    save_fig("adm_tools_comparison")


def scheme_admin_user_accounts():
    fig, ax = plt.subplots(figsize=(12, 3.8))
    ax.set_xlim(0, 14); ax.set_ylim(0, 3.8); ax.axis("off")
    ax.text(7, 3.5, "Керування обліковими записами",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F")
    W, H, y = 2.7, 1.6, 1.0
    items = [
        (0.4, "Створення", "#0071E3"),
        (3.6, "Тип запису", "#248A3D"),
        (6.8, "Пароль", "#C93400"),
        (10.0, "Видалення", "#6E30A8"),
    ]
    for x, text, color in items:
        _card(ax, x, y, W, H, color, text, fs=14)
    save_fig("adm_user_accounts")


def scheme_admin_disk_management():
    fig, ax = plt.subplots(figsize=(14, 3.8))
    ax.set_xlim(0, 15); ax.set_ylim(0, 3.8); ax.axis("off")
    ax.text(7.5, 3.5, "Робота з дисками (GParted / Керування дисками)",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F")
    W, H, y, gap = 2.5, 1.6, 1.0, 0.5
    total = 4 * W + 3 * gap
    x0 = (15 - total) / 2
    items = [
        ("Перегляд", "#0071E3"),
        ("Створення розділу", "#248A3D"),
        ("Форматування", "#C93400"),
        ("Перевірка", "#6E30A8"),
    ]
    for i, (text, color) in enumerate(items):
        x = x0 + i * (W + gap)
        _card(ax, x, y, W, H, color, text, fs=13)
    for i in range(3):
        xs = x0 + i * (W + gap) + W + 0.03
        xe = x0 + (i + 1) * (W + gap) - 0.03
        ax.annotate("", xy=(xe, y + H / 2), xytext=(xs, y + H / 2),
                    arrowprops=dict(arrowstyle="->", lw=1.5, color="#86868B"))
    save_fig("adm_disk_management")


def scheme_admin_services():
    fig, ax = plt.subplots(figsize=(12, 3.8))
    ax.set_xlim(0, 14); ax.set_ylim(0, 3.8); ax.axis("off")
    ax.text(7, 3.5, "Керування службами",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F")
    W, H, y = 2.9, 1.6, 1.0
    items = [
        (0.5, "Перегляд служб", "#0071E3"),
        (3.7, "Запуск / зупинка", "#248A3D"),
        (6.9, "Автозапуск", "#C93400"),
        (10.1, "Журнал подій", "#6E30A8"),
    ]
    for x, text, color in items:
        _card(ax, x, y, W, H, color, text, fs=13)
    save_fig("adm_services")


def scheme_three_levels():
    fig, ax = plt.subplots(figsize=(12, 3.8))
    ax.set_xlim(0, 14); ax.set_ylim(0, 3.8); ax.axis("off")
    ax.text(7, 3.5, "Три рівні практичних завдань",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F")
    W, H, y = 3.7, 1.7, 1.0
    items = [
        (0.7, "Рівень 1\nРепродуктивний\n≈ 7 хв", "#0071E3"),
        (5.1, "Рівень 2\nПродуктивний\n≈ 10 хв", "#248A3D"),
        (9.5, "Рівень 3\nТворчий\n≈ 10 хв", "#C93400"),
    ]
    for x, text, color in items:
        _card(ax, x, y, W, H, color, text, fs=13)
    save_fig("adm_three_levels")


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
    set_run_font(p.add_run("ПРАКТИЧНЕ ЗАНЯТТЯ"),
                 size=16, bold=True, color="1F4E79")

    # ---------- Тема ----------
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(10)
    set_run_font(p.add_run("Тема: Використання графічних інструментів для "
                           "адміністрування операційної системи"),
                 size=14, bold=True)

    # ---------- Мета ----------
    heading(doc, "Мета")
    para(doc, "узагальнити базові адміністративні засоби Windows (Панель "
              "керування, Керування комп'ютером) та Linux (GParted, Synaptic, "
              "Налаштування системи). Розвивати системне мислення через "
              "управління обліковими записами, дисками, пристроями, службами. "
              "Виховувати обережність та передбачливість при виконанні дій, "
              "що потребують прав адміністратора.")

    # ---------- Обладнання ----------
    heading(doc, "Обладнання та програмне забезпечення")
    equipment = [
        "Персональний комп'ютер з ОС Windows 10/11 та Linux (Ubuntu 22.04 LTS).",
        "Утиліта «Керування комп'ютером» та «Панель керування» (Windows).",
        "Утиліта GParted, менеджер пакетів Synaptic, GNOME Settings (Linux).",
        "Інструкційні картки.",
        "Засоби оформлення звіту (MS Word, LibreOffice Writer) та скріншотів.",
    ]
    for i, e in enumerate(equipment, 1):
        numbered_paren(doc, i, e)

    # ---------- Література ----------
    heading(doc, "Література")
    lit = [
        "Томпсон Д., Черніченко В. Операційні системи. Київ : Кондор, 2017.",
        "Загорулько М. І., Сідоров О. М. Операційні системи: практикум. "
        "Київ : Наукова думка, 2019.",
        "Іванов О. В., Петрова Н. М. Основи операційних систем : навч. посіб. "
        "Київ : Основи, 2020.",
    ]
    for l in lit:
        lit_item(doc, l)

    # ---------- Теоретичні відомості ----------
    heading(doc, "Теоретичні відомості")

    heading(doc, "1. Адміністративні інструменти: Windows та Linux",
            color="2E75B6")
    para(doc, "Адміністрування операційної системи — це сукупність дій з "
              "керування обліковими записами, дисками, пристроями, службами "
              "та системними параметрами. У Windows більшість цих засобів "
              "згруповано в «Панелі керування» та оснастці «Керування "
              "комп'ютером». У Linux відповідні функції виконують графічні "
              "утиліти: «Налаштування системи» (GNOME Settings), GParted для "
              "роботи з дисками, Synaptic для керування пакетами.")
    para(doc, "Попри різні назви й розташування, логіка адміністрування "
              "є спільною: спочатку слід знайти відповідний розділ у "
              "графічному інструменті, ознайомитися з поточними "
              "параметрами й лише після цього вносити зміни.")

    doc.add_picture(os.path.join(OUTPUT_DIR, "adm_tools_comparison.png"),
                    width=Cm(15.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

    make_table(doc,
        ["Завдання", "Інструмент Windows", "Інструмент Linux"],
        [
            ["Облікові записи", "Керування комп'ютером → Локальні "
             "користувачі", "Налаштування → Користувачі"],
            ["Робота з дисками", "Керування дисками", "GParted"],
            ["Встановлення програм", "Програми й засоби", "Synaptic / GNOME Software"],
            ["Служби", "Служби (services.msc)", "systemctl (термінал)"],
            ["Пристрої", "Диспетчер пристроїв", "Налаштування → Про систему"],
        ],
        widths=[4.5, 5.5, 6.0],
        mono_cols=[1])

    heading(doc, "2. Керування обліковими записами", color="2E75B6")
    para(doc, "Обліковий запис визначає, які дії може виконувати користувач "
              "і до яких ресурсів має доступ. У домашніх системах зазвичай "
              "використовують два типи записів: адміністратор (має повний "
              "доступ) та стандартний користувач (обмежений). Створення, "
              "зміна пароля та видалення записів — базові адміністративні "
              "операції.")

    doc.add_picture(os.path.join(OUTPUT_DIR, "adm_user_accounts.png"),
                    width=Cm(15.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

    callout(doc,
            "Видалення облікового запису адміністратора без створення "
            "резервного призводить до втрати доступу до системи. Перед "
            "будь-якими змінами слід переконатися, що існує хоча б один "
            "активний обліковий запис адміністратора.",
            fill="FFF4E5", border="C93400")

    heading(doc, "3. Робота з дисками та розділами", color="2E75B6")
    para(doc, "У Windows керування дисками доступне через оснастку "
              "«Керування дисками». У Linux для цього використовують "
              "GParted — графічний редактор розділів. Обидва інструменти "
              "дозволяють переглядати структуру дисків, створювати, "
              "форматувати та видаляти розділи. Операції з розділами "
              "належать до найризикованіших: помилка може призвести до "
              "втрати всіх даних на диску.")

    doc.add_picture(os.path.join(OUTPUT_DIR, "adm_disk_management.png"),
                    width=Cm(15.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

    heading(doc, "4. Керування службами та пристроями", color="2E75B6")
    para(doc, "Служба — це фоновий процес, що виконує системні функції без "
              "участі користувача: друк, мережеві підключення, оновлення. "
              "У Windows служби переглядають через оснастку "
              "«Служби» (команда services.msc). У Linux керування "
              "службами найзручніше виконувати командою systemctl у "
              "терміналі, хоча деякі дистрибутиви мають і графічні "
              "обгортки.")

    doc.add_picture(os.path.join(OUTPUT_DIR, "adm_services.png"),
                    width=Cm(15.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

    heading(doc, "5. Безпека та обережність під час адміністрування",
            color="2E75B6")
    para(doc, "Дії, що потребують прав адміністратора, виконуються з "
              "підвищеними привілеями й можуть завдати шкоди системі. "
              "Основні правила: перевіряти, який саме пристрій або розділ "
              "обрано; робити резервні копії перед форматуванням; не "
              "запускати невідомі команди з інтернету; фіксувати зміни "
              "у звіті; використовувати стандартний обліковий запис для "
              "повсякденної роботи, а адміністративний — лише для "
              "конкретних завдань.")

    # ---------- Покроковий алгоритм ----------
    heading(doc, "Покроковий алгоритм виконання різнорівневих завдань")
    para(doc, "Практична частина складається з трьох рівнів складності. "
              "Загальна тривалість — 25–30 хвилин. Кожен наступний рівень "
              "спирається на результати попереднього.")

    doc.add_picture(os.path.join(OUTPUT_DIR, "adm_three_levels.png"),
                    width=Cm(15.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

    # ---------- Рівень 1 ----------
    heading(doc, "Рівень 1. Репродуктивний (≈ 7 хв)", color="2E75B6")
    para(doc, "Мета рівня — навчитися відкривати базові адміністративні "
              "інструменти та переглядати поточний стан системи без "
              "внесення змін.")

    make_table(doc,
        ["№", "Крок", "Інструмент / команда", "Очікуваний результат"],
        [
            ["1", "Відкрити Панель керування", "Win → Панель керування",
             "Вікно з категоріями"],
            ["2", "Відкрити Керування комп'ютером", "Win + X → Керування "
             "комп'ютером", "Оснастка з розділами"],
            ["3", "Переглянути облікові записи", "Локальні користувачі",
             "Список наявних записів"],
            ["4", "Переглянути диски", "Керування дисками",
             "Структура розділів"],
            ["5", "Переглянути служби", "services.msc",
             "Список служб зі статусами"],
            ["6", "У Linux відкрити GParted", "gparted",
             "Структура дисків Linux"],
            ["7", "У Linux відкрити Synaptic", "synaptic",
             "Менеджер пакетів"],
        ],
        widths=[1.0, 4.5, 5.0, 5.3],
        mono_cols=[2])

    # ---------- Рівень 2 ----------
    heading(doc, "Рівень 2. Продуктивний (≈ 10 хв)", color="2E75B6")
    para(doc, "Мета рівня — виконати типові адміністративні дії під "
              "керівництвом інструкційної картки та зафіксувати результат "
              "у звіті.")

    make_table(doc,
        ["№", "Крок", "Інструмент / команда", "Що зафіксувати"],
        [
            ["1", "Створити стандартний обліковий запис",
             "Керування → Користувачі → Створити",
             "Скріншот до/після"],
            ["2", "Змінити тип запису на адміністратора",
             "Правий клік → Властивості → Групи",
             "Початкові й нові групи"],
            ["3", "Переглянути вільне місце на дисках", "GParted → інформація",
             "Загальний обсяг і вільно"],
            ["4", "Перевірити статус ключових служб", "services.msc → Друк",
             "Назва й статус служби"],
            ["5", "Запустити перевірку системного розділу",
             "sudo fsck /dev/sda1", "Результат перевірки"],
            ["6", "Оновити список пакетів у Synaptic",
             "sudo apt update", "Кількість оновлень"],
        ],
        widths=[1.0, 4.5, 5.0, 5.3],
        mono_cols=[2])

    # ---------- Рівень 3 ----------
    heading(doc, "Рівень 3. Творчий (≈ 10 хв)", color="2E75B6")
    para(doc, "Завдання рівня — самостійно розробити короткий план "
              "адміністрування навчального комп'ютерного класу та "
              "обґрунтувати вибір інструментів і послідовність дій.")

    para(doc, "Опис завдання. Уявіть, що ви адмініструєте клас на 10 "
              "комп'ютерів. Складіть план типових дій на тиждень: "
              "створення облікових записів для нових учнів, оновлення "
              "програм, перевірка вільного місця на дисках, перевірка "
              "журналу помилок. Для кожної дії вкажіть інструмент "
              "(Windows або Linux), частоту виконання та спосіб перевірки "
              "результату. Заповніть таблицю нижче.")

    make_table(doc,
        ["Дія", "Інструмент", "Частота", "Спосіб перевірки"],
        [
            ["Створення облікових записів", "", "", ""],
            ["Оновлення програм", "", "", ""],
            ["Перевірка дисків", "", "", ""],
            ["Резервне копіювання", "", "", ""],
            ["Перевірка служб", "", "", ""],
        ],
        widths=[5.0, 4.0, 3.0, 4.0])

    # ---------- Критерії оцінювання ----------
    heading(doc, "Критерії оцінювання")
    make_table(doc,
        ["Критерій", "Бали"],
        [
            ["Виконання завдань рівня 1 (репродуктивний)", "3"],
            ["Виконання завдань рівня 2 (продуктивний)", "4"],
            ["Виконання завдань рівня 3 (творчий)", "3"],
            ["Якість звіту та наявність скріншотів", "2"],
            ["Захист роботи (відповіді на питання)", "1"],
            ["Разом", "13"],
        ],
        widths=[12.0, 4.0])

    para(doc, "Шкала переведення: 12–13 — «відмінно»; 10–11 — «добре»; "
              "7–9 — «задовільно»; 1–6 — «незадовільно».")

    # ---------- Форма звітності ----------
    heading(doc, "Форма звітності")
    para(doc, "За результатами заняття студент подає звіт у форматі .docx "
              "обсягом 3–5 сторінок. Структура звіту обов'язково містить:")
    report_items = [
        "тему й мету практичного заняття;",
        "короткий опис виконаних кроків рівня 1 зі скріншотами;",
        "таблицю «Завдання → Інструмент Windows / Linux» (рівень 2);",
        "план адміністрування класу (рівень 3);",
        "висновок про відмінності адміністрування в Windows і Linux;",
        "перелік використаних джерел.",
    ]
    for i, item in enumerate(report_items, 1):
        lit_item(doc, item)

    doc.save("Практичне_заняття_Адміністрування_ОС.docx")
    print("✅ Готово: Практичне_заняття_Адміністрування_ОС.docx")
    print(f"📁 Схеми збережено в папці '{OUTPUT_DIR}/'")


# ============================================================
#                         MAIN
# ============================================================
if __name__ == "__main__":
    print("→ Генерація схем...")
    scheme_admin_tools_comparison()
    scheme_admin_user_accounts()
    scheme_admin_disk_management()
    scheme_admin_services()
    scheme_three_levels()
    print("→ Схеми готові.")
    print("→ Збірка docx...")
    build_document()