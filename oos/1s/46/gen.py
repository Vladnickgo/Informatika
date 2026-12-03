# -*- coding: utf-8 -*-
"""
Генератор тематичного заліку:
"Графічний інтерфейс Windows та Linux. Адміністрування через GUI".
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


def scheme_exam_structure():
    fig, ax = plt.subplots(figsize=(13, 4.4))
    ax.set_xlim(0, 14); ax.set_ylim(0, 4.4); ax.axis("off")
    ax.text(7, 4.1, "Загальна структура тематичного заліку",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F")
    W, H, y = 3.7, 2.0, 1.0
    items = [
        (0.5, "Рівень 1\nТестові завдання\n15 + 1 завдання\n20 балів", "#0071E3"),
        (4.9, "Рівень 2\nПрактичні завдання\n3 завдання\n15 балів", "#248A3D"),
        (9.3, "Рівень 3\nТворче завдання\n1 завдання\n5 балів", "#C93400"),
    ]
    for x, text, color in items:
        _card(ax, x, y, W, H, color, text, fs=12)
    ax.text(7, 0.35, "Разом: 40 балів",
            ha="center", va="center", fontsize=15,
            fontweight="bold", color="#1F4E79")
    save_fig("exam_structure")


def scheme_exam_scoring():
    fig, ax = plt.subplots(figsize=(13, 3.8))
    ax.set_xlim(0, 14); ax.set_ylim(0, 3.8); ax.axis("off")
    ax.text(7, 3.5, "Шкала переведення балів",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F")
    W, H, y = 3.0, 1.7, 1.0
    items = [
        (0.4, "36–40\nВідмінно", "#248A3D"),
        (3.7, "28–35\nДобре", "#0071E3"),
        (7.0, "20–27\nЗадовільно", "#C93400"),
        (10.3, "0–19\nНезадовільно", "#C4001D"),
    ]
    for x, text, color in items:
        _card(ax, x, y, W, H, color, text, fs=13)
    save_fig("exam_scoring")


def scheme_exam_logic():
    fig, ax = plt.subplots(figsize=(12, 4.0))
    ax.set_xlim(0, 14); ax.set_ylim(0, 4.0); ax.axis("off")
    ax.text(7, 3.7, "Логіка оцінювання рівнів",
            ha="center", va="center", fontsize=15, fontweight="bold", color="#1D1D1F")
    W, H = 4.8, 1.2
    pairs = [
        (2.5, "Знання фактів і понять", "Рівень 1 · тести й співставлення", "#0071E3"),
        (1.3, "Уміння застосовувати", "Рівень 2 · практичні задачі", "#248A3D"),
        (0.1, "Творче мислення", "Рівень 3 · комплексне завдання", "#C93400"),
    ]
    for y, left, right, color in pairs:
        _card(ax, 0.5, y, W, H, color, left, fs=13)
        _card(ax, 8.7, y, W, H, color, right, fs=12)
        ax.annotate("", xy=(8.6, y + H / 2), xytext=(5.5, y + H / 2),
                    arrowprops=dict(arrowstyle="->", lw=1.6, color="#86868B"))
    save_fig("exam_logic")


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
    set_run_font(p.add_run("ТЕМАТИЧНИЙ ЗАЛІК"),
                 size=16, bold=True, color="1F4E79")

    # ---------- Тема ----------
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(10)
    set_run_font(p.add_run("Тема: Тематичний залік. Самостійна робота"),
                 size=14, bold=True)

    # ---------- Мета ----------
    heading(doc, "Мета")
    para(doc, "оцінити знання з розділів «Графічний інтерфейс Windows та "
              "Linux», «Адміністрування через GUI». Розвивати навички "
              "самоорганізації та планування часу при підготовці до "
              "підсумкового контролю. Виховувати почуття відповідальності "
              "за кінцевий результат вивчення дисципліни та прагнення до "
              "безперервного професійного розвитку.")

    # ---------- Обладнання ----------
    heading(doc, "Обладнання та програмне забезпечення")
    equipment = [
        "Персональний комп'ютер з ОС Windows 10/11 та Linux (Ubuntu 22.04 LTS).",
        "Інструкційні картки.",
        "Засоби оформлення відповідей (MS Word або LibreOffice Writer).",
        "Доступ до графічних адміністративних інструментів Windows і Linux.",
    ]
    for i, e in enumerate(equipment, 1):
        numbered_paren(doc, i, e)

    # ---------- Література ----------
    heading(doc, "Література")
    lit = [
        "Загорулько М. І., Сідоров О. М. Операційні системи: практикум. "
        "Київ : Наукова думка, 2019.",
        "Зайцев В. Г., Дробязко І. П. Операційні системи : навч. посіб. для "
        "студ. спец. 123 «Комп'ютерна інженерія». Київ : КПІ ім. Ігоря "
        "Сікорського, 2019.",
        "Микитишин А. Г., Чихіра І. В. Операційні системи : консп. лекц. "
        "Тернопіль : ТНТУ імені Івана Пулюя, 2016.",
    ]
    for l in lit:
        lit_item(doc, l)

    # ---------- Загальна структура ----------
    heading(doc, "Загальна структура роботи")
    para(doc, "Тематичний залік складається з трьох рівнів. Перший рівень "
              "перевіряє знання фактів і понять, другий — уміння "
              "застосовувати їх на практиці, третій — творче мислення. "
              "Максимальна сума балів — 40.")

    doc.add_picture(os.path.join(OUTPUT_DIR, "exam_structure.png"),
                    width=Cm(15.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

    # =========================================================
    # Рівень 1 — тести
    # =========================================================
    heading(doc, "Рівень 1. Тестові завдання (20 балів)")
    para(doc, "Оберіть одну правильну відповідь із чотирьох запропонованих. "
              "Кожне тестове завдання оцінюється в 1 бал. Завдання на "
              "співставлення оцінюється в 5 балів (по 1 за кожну правильну "
              "пару).")

    questions = [
        ("Який графічний менеджер пакетів є стандартним у GNOME?",
         ["Synaptic", "GNOME Software (Ubuntu Software)",
          "KDE Discover", "YaST"]),
        ("Якою комбінацією клавіш у більшості дистрибутивів Linux "
         "відкривається термінал?",
         ["Ctrl + Alt + T", "Ctrl + T", "Super + T", "Alt + T"]),
        ("Який файловий менеджер є стандартним у середовищі GNOME?",
         ["Dolphin", "Thunar", "Nautilus", "PCManFM"]),
        ("Який інструмент Windows використовують для роботи з розділами "
         "дисків?",
         ["Диспетчер пристроїв", "Керування дисками",
          "Панель керування", "Програми й засоби"]),
        ("Яка графічна утиліта Linux є аналогом «Керування дисками» Windows?",
         ["Synaptic", "GParted", "Nautilus", "GNOME Software"]),
        ("Що таке пакет у Linux?",
         ["Файл з налаштуваннями системи",
          "Архів із кодом, бібліотеками та описом залежностей",
          "Ярлик на робочому столі",
          "Команда для запуску програми"]),
        ("Яка клавіша у Windows викликає вбудовану довідку?",
         ["F1", "F2", "F5", "F12"]),
        ("Яке призначення утиліти services.msc у Windows?",
         ["Керування обліковими записами", "Керування службами",
          "Робота з розділами", "Оновлення системи"]),
        ("Який тип облікового запису має повний доступ до системи?",
         ["Стандартний користувач", "Гість",
          "Адміністратор", "Обмежений"]),
        ("Яке середовище Linux орієнтоване на мінімальне споживання ресурсів?",
         ["GNOME", "KDE Plasma", "XFCE", "Cinnamon"]),
        ("Яка гаряча клавіша створює нову папку у Nautilus?",
         ["Ctrl + N", "Ctrl + Shift + N", "Ctrl + F",
          "Ctrl + Alt + N"]),
        ("Яка утиліта Linux дозволяє встановлювати та видаляти програми "
         "через графічний інтерфейс?",
         ["GParted", "Synaptic", "Nautilus", "systemctl"]),
        ("Яке призначення команди sudo?",
         ["Запустити програму від імені адміністратора",
          "Вийти з системи",
          "Створити новий файл",
          "Переглянути список файлів"]),
        ("Що таке робочі області (workspaces) у Linux?",
         ["Розділи диска", "Віртуальні робочі столи для групування вікон",
          "Служби системи", "Ярлики програм"]),
        ("Яка утиліта Windows дозволяє переглядати список підключених "
         "пристроїв?",
         ["Керування дисками", "Диспетчер пристроїв",
          "Служби", "Локальні користувачі"]),
    ]

    for i, (q, options) in enumerate(questions, 1):
        para(doc, f"{i}. {q}", bold=True, space_after=2)
        for j, opt in enumerate(options):
            letter = ["А", "Б", "В", "Г"][j]
            p = doc.add_paragraph()
            pf = p.paragraph_format
            pf.left_indent = Cm(1.5)
            pf.space_after = Pt(1)
            pf.line_spacing = 1.15
            set_run_font(p.add_run(f"{letter}) {opt}"))
        doc.add_paragraph().paragraph_format.space_after = Pt(2)

    # ---------- Завдання на співставлення ----------
    heading(doc, "Завдання на співставлення (5 балів)")
    para(doc, "Установіть відповідність між інструментом Windows (1–5) та "
              "його аналогом у Linux (А–Д). Запишіть відповідь у вигляді "
              "послідовності: 1–?, 2–?, 3–?, 4–?, 5–?.")

    make_table(doc,
        ["№", "Інструмент Windows", "Літера", "Інструмент Linux"],
        [
            ["1", "Пуск", "А", "systemctl"],
            ["2", "Провідник", "Б", "GParted"],
            ["3", "Керування дисками", "В", "Огляд програм (Activities)"],
            ["4", "Програми й засоби", "Г", "Nautilus"],
            ["5", "Служби", "Д", "Synaptic"],
        ],
        widths=[1.0, 6.0, 1.5, 7.5])

    # =========================================================
    # Рівень 2 — практичні
    # =========================================================
    heading(doc, "Рівень 2. Практичні завдання (15 балів)")
    para(doc, "Дайте письмову відповідь на кожне завдання. Відповідь має "
              "містити послідовність дій, назви інструментів та "
              "очікуваний результат. Кожне завдання оцінюється в 5 балів.")

    heading(doc, "Завдання 1 (5 балів)", color="2E75B6")
    para(doc, "Опишіть послідовність дій для створення стандартного "
              "облікового запису користувача в Windows 10/11 через "
              "графічні інструменти. Укажіть, які інструменти слід "
              "використати, які поля заповнити та як перевірити "
              "результат.")

    heading(doc, "Завдання 2 (5 балів)", color="2E75B6")
    para(doc, "Опишіть, як у Linux через графічні інструменти встановити "
              "нову програму та згодом видалити її. Назвіть інструмент, "
              "наведіть послідовність кроків і поясніть, як "
              "переконатися, що програму встановлено або видалено.")

    heading(doc, "Завдання 3 (5 балів)", color="2E75B6")
    para(doc, "Порівняйте процес зміни системних налаштувань у Windows і "
              "Linux на прикладі зміни теми оформлення або роздільної "
              "здатності екрана. Укажіть назви інструментів, розташування "
              "параметрів і зазначте, які спільні принципи можна "
              "простежити в обох системах.")

    # =========================================================
    # Рівень 3 — творче
    # =========================================================
    heading(doc, "Рівень 3. Творче завдання (5 балів)")
    para(doc, "Комплексне завдання. Уявіть, що ви адмініструєте "
              "навчальний комп'ютерний клас на 10 робочих місць. "
              "Складіть короткий план першого тижня роботи, який "
              "охоплює такі напрями:")
    plan_items = [
        "створення облікових записів для учнів та вчителів;",
        "встановлення необхідного програмного забезпечення для уроків;",
        "перевірка вільного місця на дисках і планування резервного копіювання;",
        "перевірка ключових системних служб;",
        "інструктаж для користувачів щодо безпечного внесення змін.",
    ]
    for item in plan_items:
        bullet(doc, item)

    para(doc, "Для кожного напряму вкажіть: обрану операційну систему "
              "(Windows або Linux), інструмент для виконання, послідовність "
              "дій та спосіб перевірки результату. Оформіть відповідь у "
              "вигляді таблиці.")

    make_table(doc,
        ["Напрям", "ОС та інструмент", "Послідовність дій", "Перевірка"],
        [
            ["Облікові записи", "", "", ""],
            ["Встановлення ПЗ", "", "", ""],
            ["Диски та резервні копії", "", "", ""],
            ["Системні служби", "", "", ""],
            ["Інструктаж", "", "", ""],
        ],
        widths=[4.0, 3.5, 4.5, 4.0])

    # ---------- Критерії оцінювання ----------
    heading(doc, "Критерії оцінювання")
    make_table(doc,
        ["Рівень / критерій", "Максимум балів"],
        [
            ["Рівень 1. Тестові завдання (15 × 1 бал)", "15"],
            ["Рівень 1. Завдання на співставлення (5 × 1 бал)", "5"],
            ["Рівень 2. Практичне завдання 1", "5"],
            ["Рівень 2. Практичне завдання 2", "5"],
            ["Рівень 2. Практичне завдання 3", "5"],
            ["Рівень 3. Творче завдання", "5"],
            ["Разом", "40"],
        ],
        widths=[12.0, 4.0])

    heading(doc, "Шкала переведення балів", color="2E75B6")
    para(doc, "Переведення суми набраних балів у підсумкову оцінку "
              "здійснюється за наведеною нижче шкалою.")

    doc.add_picture(os.path.join(OUTPUT_DIR, "exam_scoring.png"),
                    width=Cm(15.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

    make_table(doc,
        ["Сума балів", "Оцінка"],
        [
            ["36–40", "Відмінно"],
            ["28–35", "Добре"],
            ["20–27", "Задовільно"],
            ["0–19", "Незадовільно"],
        ],
        widths=[7.0, 7.0])

    doc.add_picture(os.path.join(OUTPUT_DIR, "exam_logic.png"),
                    width=Cm(15.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

    # ---------- Правильні відповіді (співставлення) ----------
    callout(doc,
            "Правильні відповіді до завдання на співставлення: "
            "1–В, 2–Г, 3–Б, 4–Д, 5–А.",
            fill="E8F6EE", border="248A3D")

    doc.save("Тематичний_залік_Графічний_інтерфейс_та_адміністрування.docx")
    print("✅ Готово: Тематичний_залік_Графічний_інтерфейс_та_адміністрування.docx")
    print(f"📁 Схеми збережено в папці '{OUTPUT_DIR}/'")


# ============================================================
#                         MAIN
# ============================================================
if __name__ == "__main__":
    print("→ Генерація схем...")
    scheme_exam_structure()
    scheme_exam_scoring()
    scheme_exam_logic()
    print("→ Схеми готові.")
    print("→ Збірка docx...")
    build_document()