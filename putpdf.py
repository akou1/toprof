from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.platypus import Table, TableStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import arabic_reshaper
from bidi.algorithm import get_display
from datetime import datetime
import io

# تسجيل الخطوط
pdfmetrics.registerFont(TTFont("ArabicFont", "Calibri.ttf"))
pdfmetrics.registerFont(TTFont("ArabicFontb", "Calibrib.ttf"))


def reshape(text):
    return get_display(arabic_reshaper.reshape(text))


def generate_installments(start_date, duration, amount, account_number):
    base_date = datetime.strptime(start_date, "%Y-%m-%d")
    arabic_months = [
        "الأول",
        "الثاني",
        "الثالث",
        "الرابع",
        "الخامس",
        "السادس",
        "السابع",
        "الثامن",
        "التاسع",
        "العاشر",
        "الحادي عشر",
        "الثاني عشر",
    ]
    rows = [["ملاحظة", "رقم الحساب", "تاريخ الاقتطاع", "المبلغ", "الشهر"]]
    for i in range(min(duration, 12)):
         month_name = arabic_months[i]
         date = base_date.replace(
             month=((base_date.month + i - 1) % 12 + 1),
             year=base_date.year + ((base_date.month + i - 1) // 12),
         )
         date_str = date.strftime("%d/%m/%Y")
         rows.append(["", account_number, date_str, amount, month_name])


    if duration > 12:
           remaining = duration - 12
           last_date = base_date.replace(
           month=((base_date.month + 11 - 1) % 12 + 1),
           year=base_date.year + ((base_date.month + 11 - 1) // 12),)
           last_date_str = last_date.strftime("%d/%m/%Y")
           rows.append(["", account_number, last_date_str, amount, f"باقي - {remaining} أشهر"])

    reshaped_rows = [[reshape(cell) for cell in row] for row in rows]
    return reshaped_rows


def draw_installment_table(can, table_data, x, y):
    table = Table(table_data, colWidths=[80, 110, 70, 65, 70], hAlign="RIGHT")
    style = TableStyle(
        [
            ("BOX", (0, 0), (-1, -1), 2, colors.black),
            ("INNERGRID", (0, 1), (-1, -1), 1, colors.black),
            ("BOX", (0, 0), (-1, 0), 2, colors.black),
            ("INNERGRID", (0, 0), (-1, 0), 2, colors.black),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), 1),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
            ("FONTNAME", (0, 0), (-1, -1), "ArabicFont"),
            ("FONTSIZE", (0, 0), (-1, -1), 10),
            ("FONTSIZE", (0, 0), (-1, 0), 11),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
            ("BACKGROUND", (0, 0), (-1, 0), colors.white),
        ]
    )
    table.setStyle(style)
    table.wrapOn(can, x, y)
    table.drawOn(can, x, y - len(table_data) * 15)


def fill_pdf_form(template_path: str, output_path: str, datar: dict):
    packet = io.BytesIO()
    can = canvas.Canvas(packet, pagesize=A4)
    can.setFont("ArabicFont", 8)

    # تعبئة البيانات الشخصية
    can.drawRightString(440, 614, reshape(datar.get("name", "")))
    can.drawRightString(440, 599, reshape(datar.get("lastname", "")))
    can.drawRightString(440, 585, reshape(datar.get("date_necence", "")))
    can.drawRightString(440, 569, reshape(datar.get("place_necence", "")))
    can.drawRightString(440, 555, reshape(datar.get("telephone", "")))
    can.drawRightString(440, 540, reshape(datar.get("numperiden", "")))
    can.drawRightString(440, 526, reshape(datar.get("date_ident", "")))
    can.drawRightString(440, 512, reshape(datar.get("adresse", "")))
    can.drawRightString(173, 614, reshape(datar.get("price_prim", "")))
    can.drawRightString(173, 599, reshape(datar.get("perc", "")))
    can.drawRightString(173, 584, reshape(datar.get("allprice", "")))
    can.drawRightString(173, 569, reshape(datar.get("numcute", "")))
    can.drawRightString(173, 555, reshape(datar.get("montontperm", "")))
    can.drawRightString(173, 541, reshape(datar.get("datecute", "")))
    can.setFont("ArabicFontb", 8)
    can.drawRightString(246, 523, reshape(datar.get("ncompte", "")))

    # توليد وطباعة جدول الأقساط في الموضعين
    table_data = generate_installments(
        datar.get("datecute", ""),
        int(datar.get("numcute", "")),
        datar.get("montontperm", ""),
        datar.get("ccp", ""),
    )
    draw_installment_table(can, table_data, x=100, y=440)
    # draw_installment_table(can, table_data, x=100, y=255)


    
      
    can.save()
    packet.seek(0)

    new_pdf = PdfReader(packet)
    existing_pdf = PdfReader(open(template_path, "rb"))
    output = PdfWriter()

    page = existing_pdf.pages[0]
    page.merge_page(new_pdf.pages[0])
    output.add_page(page)

    with open(output_path, "wb") as outputStream:
        output.write(outputStream)

    print(f"✅ تم إنشاء PDF جديد في: {output_path}")


# بيانات الإدخال
# datar = {
#     "name": " ابتسا تاسب تات عكّو",
#     "lastname": "بن يوسف",
#     "place_necence": "غرداية، الجزائر",
#     "date_necence": "13/02/1996",
#     "telephone": "0666228894",
#     "ccp": "06662288 cle: 33",
#     "numperiden": "234567890098765",
#     "date_ident": "13/02/1998",
#     "adresse": " حي البياضة الشوايحة",
#     "price_prim": "200000 دج",
#     "perc": "10%",
#     "allprice": "123456 دج",
#     "numcute": "24",
#     "montontperm": "12345678 دج",
#     "datecute": "2026-01-12",
#     "ncompte": "حساب رقم : 123455666 مفتاح : 33",
# }

# fill_pdf_form("form.pdf", "filled_form.pdf", datar)