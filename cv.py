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
            year=base_date.year + ((base_date.month + 11 - 1) // 12),
        )
        last_date_str = last_date.strftime("%d/%m/%Y")
        rows.append(
            ["", account_number, last_date_str, amount, f"باقي - {remaining} أشهر"]
        )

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


def fill_pdf_form(
    template_path: str, output_path: str, personelinfo: dict , monthlypay : dict, mode="full"
):
    packet = io.BytesIO()
    can = canvas.Canvas(packet, pagesize=A4)
    can.setFont("ArabicFont", 8)
    cle = personelinfo.get("cle", "")
    ccp=personelinfo.get("ccp", "")
    ncompte = f"  حساب رقم : {ccp} مفتاح : {cle}"
    ccpp = f"{personelinfo.get("ccp", "")} cle: {personelinfo.get("cle", "")}"
    if mode == "full":
        # تعبئة البيانات الشخصية
        can.drawRightString(440, 614, reshape(personelinfo.get("first_name", "")))
        can.drawRightString(440, 599, reshape(personelinfo.get("last_name", "")))
        can.drawRightString(440, 585, reshape(personelinfo.get("birth_date", "")))
        can.drawRightString(440, 569, reshape(personelinfo.get("birth_place", "")))
        can.drawRightString(440, 555, reshape(personelinfo.get("phone", "")))
        can.drawRightString(440, 540, reshape(personelinfo.get("national_id", "")))
        can.drawRightString(440, 526, reshape(personelinfo.get("id_issue_date", "")))
        can.drawRightString(440, 512, reshape(personelinfo.get("address", "")))
        can.drawRightString(173, 614, reshape(monthlypay.get("total_raw", "")))
        can.drawRightString(173, 599, reshape(monthlypay.get("rate_1", "")))
        can.drawRightString(173, 584, reshape(monthlypay.get("final_total", "")))
        can.drawRightString(173, 569, reshape(monthlypay.get("months", "")))
        can.drawRightString(173, 555, reshape(monthlypay.get("monthly_cut", "")))
        can.drawRightString(173, 541, reshape(monthlypay.get("datecute", "")))
        can.setFont("ArabicFontb", 8)
        can.drawRightString(246, 523, reshape(ncompte))

        # توليد وطباعة جدول الأقساط في الموضعين
        table_data = generate_installments(
            monthlypay.get("datecute", ""),
            int(monthlypay.get("months", "")),
            monthlypay.get("monthly_cut", ""),
            ccpp,
        )
        draw_installment_table(can, table_data, x=100, y=440)
    # draw_installment_table(can, table_data, x=100, y=255)
    elif mode == "particullair":
        can.drawRightString(440, 614, reshape(personelinfo.get("first_name", "")))
        can.drawRightString(440, 599, reshape(personelinfo.get("last_name", "")))
        can.drawRightString(440, 585, reshape(personelinfo.get("birth_date", "")))
        can.drawRightString(440, 569, reshape(personelinfo.get("birth_place", "")))
        can.drawRightString(440, 555, reshape(personelinfo.get("phone", "")))
        can.drawRightString(440, 540, reshape(personelinfo.get("national_id", "")))
        can.drawRightString(440, 526, reshape(personelinfo.get("id_issue_date", "")))
        can.drawRightString(440, 512, reshape(personelinfo.get("address", "")))
        #   can.drawRightString(173, 614, reshape(datar.get("price_prim", "")))
        can.drawRightString(173, 599, reshape(monthlypay.get("rate_1", "")))
        #   can.drawRightString(173, 584, reshape(datar.get("allprice", "")))
        #   can.drawRightString(173, 569, reshape(datar.get("numcute", "")))
        #   can.drawRightString(173, 555, reshape(datar.get("montontperm", "")))
        can.drawRightString(173, 541, reshape(monthlypay.get("datecute", "")))
        can.setFont("ArabicFontb", 8)
        can.drawRightString(246, 523, reshape(ncompte))

        # توليد وطباعة جدول الأقساط في الموضعين
        table_data = generate_installments(
            monthlypay.get("datecute", ""),
            12,
            monthlypay.get("montontpermj", ""),
            (ccpp),
        )
        draw_installment_table(can, table_data, x=100, y=440)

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
# personelinfo = {
#     "ccp": "444444",
#     "cle": "69",
#     "first_name": "تالاتلات",
#     "last_name": "تالاتلات",
#     "birth_date": "25-20-3838",
#     "birth_place": "تالاتلات",
#     "address": "تالاتلات",
#     "national_id": "34567890567890-",
#     "id_issue_date": "888888-880-888",
#     "phone": "23456789989",
# }

# monthlypay = {
#     "amount_1": "2777",
#     "rate_1": "2222",
#     "amount_2": "222",
#     "rate_2": "222",
#     "months": "27",
#     "discount": "222",
#     "total_raw": "222",
#     "final_total": "222",
#     "monthly_cut": "222",
#     "datecute": "2022-2-2",
# }
# fill_pdf_form(
#     "form.pdf",
#     "filledform.pdf",
#     personelinfo , monthlypay , mode="full"
# )
