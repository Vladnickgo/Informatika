# -*- coding: utf-8 -*-
"""
Генератор практичного заняття: "Графічний інтерфейс Linux".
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


def scheme_de_comparison():
    fig, ax = plt.subplots(figsize=(12, 4.2))
    ax.set_xlim(0, 14); ax.set_ylim(0, 4.2); ax.axis("off")
    ax.text(7, 3.9, "Три популярні графічні середовища Linux",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F")
    W, H, y = 3.6, 2.0, 0.9
    items = [
        (0.6, "GNOME", "#0071E3"),
        (5.2, "KDE Plasma", "#248A3D"),
        (9.8, "XFCE", "#C93400"),
    ]
    for x, text, color in items:
        _card(ax, x, y, W, H, color, text, fs=16)
    save_fig("linux_de_comparison")


def scheme_desktop_elements():
    fig, ax = plt.subplots(figsize=(11, 5.2))
    ax.set_xlim(0, 11); ax.set_ylim(0, 5.2); ax.axis("off")
    ax.text(5.5, 4.9, "Основні елементи робочого столу Linux",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F")
    W, H = 4.8, 1.5
    items = [
        (0.7, 2.85, "Панель (верхня або нижня)", "#0071E3"),
        (5.9, 2.85, "Головне меню «Оглядач»", "#248A3D"),
        (0.7, 0.95, "Робочі області (workspaces)", "#C93400"),
        (5.9, 0.95, "Іконки ярликів і тек", "#6E30A8"),
    ]
    for x, y, text, color in items:
        _card(ax, x, y, W, H, color, text)
    save_fig("linux_desktop_elements")


def scheme_windows_linux_mapping():
    fig, ax = plt.subplots(figsize=(12, 4.5))
    ax.set_xlim(0, 14); ax.set_ylim(0, 4.5); ax.axis("off")
    ax.text(7, 4.2, "Відповідність елементів Windows → Linux",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F")
    W, H = 5.0, 1.3
    pairs = [
        (2.9, "Пуск", "Оглядач / Activities", "#0071E3"),
        (1.7, "Провідник", "Файловий менеджер Nautilus", "#248A3D"),
        (0.5, "Панель завдань", "Панель GNOME Shell", "#C93400"),
    ]
    for y, left, right, color in pairs:
        _card(ax, 0.6, y, W, H, color, left, fs=14)
        _card(ax, 8.4, y, W, H, color, right, fs=13)
        ax.annotate("", xy=(8.4, y + H / 2), xytext=(5.6, y + H / 2),
                    arrowprops=dict(arrowstyle="->", lw=1.6, color="#86868B"))
    save_fig("linux_windows_mapping")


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
    save_fig("linux_three_levels")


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
    set_run_font(p.add_run("ПРАКТИЧНЕ ЗАНЯТТЯ"),
                 size=16, bold=True, color="1F4E79")

    # ---------- Тема ----------
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(10)
    set_run_font(p.add_run("Тема: Графічний інтерфейс Linux. Огляд різних "
                           "графічних оболонок Linux, таких як GNOME, KDE тощо. "
                           "Використання основних елементів інтерфейсу в Linux"),
                 size=14, bold=True)

    # ---------- Мета ----------
    heading(doc, "Мета")
    para(doc, "ознайомити з основними графічними середовищами Linux (GNOME, KDE, "
              "XFCE) та їх базовими елементами (панель, меню, робочі області). "
              "Розвивати здатність до адаптації при переході між різними графічними "
              "інтерфейсами (Windows → Linux). Виховувати повагу до вільного "
              "програмного забезпечення та розуміння цінності відкритих стандартів.")

    # ---------- Обладнання ----------
    heading(doc, "Обладнання та програмне забезпечення")
    equipment = [
        "Персональний комп'ютер з встановленою ОС Linux (Ubuntu 22.04 LTS або новіша).",
        "Графічні середовища GNOME, KDE Plasma, XFCE (встановлені або у віртуальній машині).",
        "Інструкційні картки.",
        "Засоби для оформлення звіту (LibreOffice Writer або MS Word).",
        "Засоби створення скріншотів (Print Screen або вбудована утиліта).",
    ]
    for i, e in enumerate(equipment, 1):
        numbered_paren(doc, i, e)

    # ---------- Література ----------
    heading(doc, "Література")
    lit = [
        "Сільвестр В., Гансен П. Основи операційних систем. Київ : Нова Книга, 2016.",
        "Таненбаум А., Бос Г. Операційні системи: проектування та реалізація. "
        "Київ : Вильямс, 2015.",
        "Томпсон Д., Черніченко В. Операційні системи. Київ : Кондор, 2017.",
    ]
    for l in lit:
        lit_item(doc, l)

    # ---------- Теоретичні відомості ----------
    heading(doc, "Теоретичні відомості")

    heading(doc, "1. Що таке графічний інтерфейс у Linux", color="2E75B6")
    para(doc, "Графічний інтерфейс користувача (GUI) — це сукупність вікон, "
              "меню, піктограм і панелей, за допомогою яких людина взаємодіє з "
              "комп'ютером за допомогою мишки та клавіатури. У Linux графічна "
              "підсистема побудована на базі X11 або сучаснішого Wayland, а "
              "зовнішній вигляд і поведінку робочого столу визначає графічне "
              "середовище (desktop environment).")
    para(doc, "На відміну від Windows, де графічна оболонка одна, у Linux "
              "користувач може обрати з-поміж багатьох середовищ. Це одна з "
              "ключових переваг вільного програмного забезпечення — свобода вибору.")

    heading(doc, "2. Огляд графічних середовищ GNOME, KDE, XFCE", color="2E75B6")
    para(doc, "GNOME — сучасне середовище з мінімалістичним дизайном, орієнтоване "
              "на простоту й зручність. Воно є типовим у дистрибутиві Ubuntu. "
              "KDE Plasma — гнучке й потужне середовище з широкими можливостями "
              "налаштування, схоже за концепцією на Windows. XFCE — легке "
              "середовище, що споживає мало ресурсів і добре працює на старому "
              "обладнанні.")

    doc.add_picture(os.path.join(OUTPUT_DIR, "linux_de_comparison.png"),
                    width=Cm(15.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

    make_table(doc,
        ["Середовище", "Стиль", "Ресурси", "Типовий дистрибутив"],
        [
            ["GNOME", "мінімалістичний, сучасний", "середні", "Ubuntu, Fedora"],
            ["KDE Plasma", "гнучкий, налаштовуваний", "вище середніх", "Kubuntu, openSUSE"],
            ["XFCE", "класичний, легкий", "низькі", "Xubuntu, MX Linux"],
        ],
        widths=[3.5, 5.0, 3.0, 4.5])

    heading(doc, "3. Основні елементи інтерфейсу", color="2E75B6")
    para(doc, "Робочий стіл у будь-якому середовищі Linux містить кілька базових "
              "елементів. Панель розташовується вгорі або внизу екрана й містить "
              "системні індикатори, годинник, перемикач робочих областей. Головне "
              "меню (у GNOME — «Оглядач» або Activities) відкриває доступ до "
              "встановлених програм. Робочі області (workspaces) дозволяють "
              "організувати простір для кількох одночасно відкритих програм. "
              "Іконки ярликів і тек — це ярлики програм і файлів.")

    doc.add_picture(os.path.join(OUTPUT_DIR, "linux_desktop_elements.png"),
                    width=Cm(15.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

    callout(doc,
            "У GNOME робочі області перемикаються комбінацією Super + Page Up / "
            "Page Down. У KDE й XFCE — через панель знизу або гарячі клавіші "
            "Ctrl + F1…F4. Це базовий елемент організації робочого простору.",
            fill="E8F1FB", border="0071E3")

    heading(doc, "4. Адаптація після Windows: таблиця відповідностей", color="2E75B6")
    para(doc, "Студенти, які звикли до Windows, швидко адаптуються, якщо "
              "зіставити знайомі елементи з їхніми аналогами в Linux. Головне — "
              "зрозуміти логіку: більшість звичних функцій у Linux є, але вони "
              "можуть мати інші назви або розташування.")

    doc.add_picture(os.path.join(OUTPUT_DIR, "linux_windows_mapping.png"),
                    width=Cm(15.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

    make_table(doc,
        ["Windows", "Linux (GNOME)", "Призначення"],
        [
            ["Пуск", "Оглядач (Activities)", "Запуск програм і пошук"],
            ["Провідник", "Файловий менеджер (Nautilus)", "Перегляд файлів і папок"],
            ["Панель завдань", "Панель GNOME Shell", "Відкриті програми та індикатори"],
            ["Параметри", "Налаштування (Settings)", "Системні налаштування"],
            ["Диспетчер завдань", "Системний монітор", "Керування процесами"],
        ],
        widths=[3.5, 6.0, 6.5])

    heading(doc, "5. Ключові комбінації клавіш", color="2E75B6")
    para(doc, "Швидка робота з інтерфейсом неможлива без гарячих клавіш. "
              "Нижче — основні комбінації, спільні для більшості середовищ Linux.")

    make_table(doc,
        ["Комбінація", "Дія"],
        [
            ["Super (Win)", "Відкрити огляд програм"],
            ["Super + Page Up / Down", "Перемкнути робочу область"],
            ["Alt + Tab", "Перемкнути між вікнами"],
            ["Super + D", "Показати робочий стіл"],
            ["Ctrl + Alt + T", "Відкрити термінал (у більшості дистрибутивів)"],
            ["Print Screen", "Зробити скріншот екрана"],
        ],
        widths=[6.0, 10.0])

    # ---------- Покроковий алгоритм ----------
    heading(doc, "Покроковий алгоритм виконання різнорівневих завдань")
    para(doc, "Практична частина складається з трьох рівнів складності. "
              "Загальна тривалість — 25–30 хвилин. Кожен наступний рівень "
              "спирається на результати попереднього.")

    doc.add_picture(os.path.join(OUTPUT_DIR, "linux_three_levels.png"),
                    width=Cm(15.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

    # ---------- Рівень 1 ----------
    heading(doc, "Рівень 1. Репродуктивний (≈ 7 хв)", color="2E75B6")
    para(doc, "Мета рівня — засвоїти базові елементи інтерфейсу та навчитися "
              "виконувати прості дії без підказок. Виконайте наведені кроки у "
              "середовищі GNOME.")

    make_table(doc,
        ["№", "Крок", "Команда / дія", "Очікуваний результат"],
        [
            ["1", "Увійти в систему", "Ввести пароль", "З'являється робочий стіл"],
            ["2", "Відкрити огляд програм", "Клавіша Super", "Огляд усіх програм"],
            ["3", "Запустити файловий менеджер", "Клік на Nautilus", "Вікно з файлами"],
            ["4", "Відкрити нову робочу область", "Super + Page Down", "Порожня область"],
            ["5", "Повернутися на першу область", "Super + Page Up", "Попередня область"],
            ["6", "Відкрити налаштування", "Клік на шестерню", "Вікно Settings"],
            ["7", "Зробити скріншот", "Print Screen", "Файл зображення"],
        ],
        widths=[1.2, 4.5, 4.5, 5.8])

    # ---------- Рівень 2 ----------
    heading(doc, "Рівень 2. Продуктивний (≈ 10 хв)", color="2E75B6")
    para(doc, "Мета рівня — навчитися порівнювати графічні середовища та "
              "адаптувати навички після Windows. Виконайте завдання в середовищі "
              "KDE Plasma (або XFCE) та порівняйте результати з GNOME.")

    make_table(doc,
        ["№", "Крок", "Дія", "Що зафіксувати у звіті"],
        [
            ["1", "Увійти в KDE Plasma", "Перемкнути сеанс", "Скріншот робочого столу"],
            ["2", "Знайти головне меню", "Клік на логотип", "Назва меню та розташування"],
            ["3", "Відкрити файловий менеджер", "Dolphin", "Порівняти з Nautilus"],
            ["4", "Змінити тему", "Параметри → Оформлення", "Скріншот до/після"],
            ["5", "Перемкнути робочу область", "Ctrl + F2", "Чи є відмінність від GNOME?"],
            ["6", "Відкрити термінал", "Ctrl + Alt + T", "Чи працює комбінація?"],
        ],
        widths=[1.2, 4.5, 4.5, 5.8])

    # ---------- Рівень 3 ----------
    heading(doc, "Рівень 3. Творчий (≈ 10 хв)", color="2E75B6")
    para(doc, "Завдання рівня — самостійно створити коротку порівняльну "
              "характеристику двох графічних середовищ та обґрунтувати вибір "
              "для навчального класу інформатики початкової школи.")

    para(doc, "Опис завдання. Оберіть два середовища (наприклад, GNOME і XFCE "
              "або KDE і XFCE). Заповніть порівняльну таблицю за наведеними "
              "критеріями. Сформулюйте висновок: яке середовище доцільніше "
              "використовувати в навчальному класі та чому. Підготуйте "
              "коротку презентацію на 3–4 слайди або усне повідомлення.")

    make_table(doc,
        ["Критерій", "Середовище 1", "Середовище 2"],
        [
            ["Назва середовища", "", ""],
            ["Зовнішній вигляд (скріншот)", "", ""],
            ["Розташування панелі", "", ""],
            ["Спосіб відкриття програм", "", ""],
            ["Робочі області", "", ""],
            ["Гнучкість налаштувань", "", ""],
            ["Висновок для навчального класу", "", ""],
        ],
        widths=[6.0, 5.0, 5.0])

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
              "обсягом 3–4 сторінки. Структура звіту обов'язково містить:")
    report_items = [
        "тему та мету практичного заняття;",
        "короткий опис виконаних кроків рівня 1;",
        "скріншоти робочого столу GNOME і KDE Plasma (або XFCE);",
        "заповнену таблицю порівняння середовищ (рівень 3);",
        "висновок про доцільність вибору середовища для навчального класу;",
        "перелік використаних джерел.",
    ]
    for i, item in enumerate(report_items, 1):
        lit_item(doc, item)

    doc.save("Практичне_заняття_Графічний_інтерфейс_Linux.docx")
    print("✅ Готово: Практичне_заняття_Графічний_інтерфейс_Linux.docx")
    print(f"📁 Схеми збережено в папці '{OUTPUT_DIR}/'")


# ============================================================
#                         MAIN
# ============================================================
if __name__ == "__main__":
    print("→ Генерація схем...")
    scheme_de_comparison()
    scheme_desktop_elements()
    scheme_windows_linux_mapping()
    scheme_three_levels()
    print("→ Схеми готові.")
    print("→ Збірка docx...")
    build_document()