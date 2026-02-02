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
import os

# تسجيل الخطوط
pdfmetrics.registerFont(TTFont("ArabicFont", "Calibri.ttf"))
pdfmetrics.registerFont(TTFont("ArabicFontb", "Calibrib.ttf"))


# class genratebaladia:

#     def __init__(self, data: dict):

#         self.data = data

#     def reshape(self, text):
#         if not text:
#             return ""
#         return get_display(arabic_reshaper.reshape(str(text)))

#     def generate_installments(self, start_date, duration, amount, account_number):
#         base_date = datetime.strptime(start_date, "%Y-%m-%d")
#         arabic_months = [
#             "الأول",
#             "الثاني",
#             "الثالث",
#             "الرابع",
#             "الخامس",
#             "السادس",
#             "السابع",
#             "الثامن",
#             "التاسع",
#             "العاشر",
#             "الحادي عشر",
#             "الثاني عشر",
#         ]
#         rows = [["ملاحظة", "رقم الحساب", "تاريخ الاقتطاع", "المبلغ", "الشهر"]]
#         for i in range(min(duration, 12)):
#             month_name = arabic_months[i]
#             date = base_date.replace(
#                 month=((base_date.month + i - 1) % 12 + 1),
#                 year=base_date.year + ((base_date.month + i - 1) // 12),
#             )
#             date_str = date.strftime("%d/%m/%Y")
#             rows.append(["", account_number, date_str, amount, month_name])

#             if duration > 12:
#                 remaining = duration - 12
#                 last_date = base_date.replace(
#                     month=((base_date.month + 11 - 1) % 12 + 1),
#                     year=base_date.year + ((base_date.month + 11 - 1) // 12),
#                 )
#                 last_date_str = last_date.strftime("%d/%m/%Y")
#                 rows.append(
#                     [
#                         "",
#                         account_number,
#                         last_date_str,
#                         amount,
#                         f"باقي - {remaining} أشهر",
#                     ]
#                 )

#                 reshaped_rows = [[self.reshape(cell) for cell in row] for row in rows]
#                 return reshaped_rows

#     def draw_installment_table(self, can, table_data, x, y):
#         table = Table(table_data, colWidths=[80, 110, 70, 65, 70], hAlign="RIGHT")
#         style = TableStyle(
#             [
#                 ("BOX", (0, 0), (-1, -1), 2, colors.black),
#                 ("INNERGRID", (0, 1), (-1, -1), 1, colors.black),
#                 ("BOX", (0, 0), (-1, 0), 2, colors.black),
#                 ("INNERGRID", (0, 0), (-1, 0), 2, colors.black),
#                 ("ALIGN", (0, 0), (-1, -1), "CENTER"),
#                 ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
#                 ("TOPPADDING", (0, 0), (-1, -1), 1),
#                 ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
#                 ("FONTNAME", (0, 0), (-1, -1), "ArabicFont"),
#                 ("FONTSIZE", (0, 0), (-1, -1), 10),
#                 ("FONTSIZE", (0, 0), (-1, 0), 11),
#                 ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
#                 ("BACKGROUND", (0, 0), (-1, 0), colors.white),
#             ]
#         )
#         table.setStyle(style)
#         table.wrapOn(can, x, y)
#         table.drawOn(can, x, y - len(table_data) * 15)

#     def fill_pdf_form(self, template_path: str, output_path: str):
#         packet = io.BytesIO()
#         can = canvas.Canvas(packet, pagesize=A4)

#         # قائمة الحقول التي نريد إخفاءها في النسخة "شبه الفارغة"
#         sensitive_fields = ["allprice", "montontperm", "ncompte"]

#         def draw(x, y, field_name, mode="full"):
#             # إذا كنا في الوضع الجزئي والحقل حساس، لا ترسم شيئاً
#             if mode == "partial" and field_name in sensitive_fields:
#                 return

#             val = self.data.get(field_name, "")
#             can.drawRightString(x, y, self.reshape(val))

#         # --- منطقة التعبئة ---
#         can.setFont("ArabicFont", 8)

#         # تعبئة البيانات الشخصية
#         draw(440, 614, "name")
#         draw(440, 599, "lastname")
#         draw(440, 585, "date_necence")
#         draw(440, 569, "place_necence")
#         draw(440, 555, "telephone")
#         draw(440, 540, "numperiden")
#         draw(440, 526, "date_ident")
#         draw(440, 512, "adresse")
#         draw(173, 614, "price_prim")
#         draw(173, 599, "perc")
#         draw(173, 584, "allprice")
#         draw(173, 569, "numcute")
#         draw(173, 555, "montontperm")
#         draw(173, 541, "datecute")
#         can.setFont("ArabicFont", 8)
#         draw(246, 523, "ncompte")

#         table_data = self.generate_installments(
#         self.data.get("datecute", ""),
#         int(self.data.get("numcute", "")),
#         self.data.get("montontperm", ""),
#         self.data.get("ccp", ""),
#         )
#         self.draw_installment_table(can, table_data, x=100, y=440)
#         # draw_installment_table(can, table_data, x=100, y=255)

#         can.save()
#         packet.seek(0)

#         new_pdf = PdfReader(packet)
#         existing_pdf = PdfReader(open("form.pdf", "rb"))
#         output = PdfWriter()

#         page = existing_pdf.pages[0]
#         page.merge_page(new_pdf.pages[0])
#         output.add_page(page)

#         with open("akou.pdf", "wb") as outputStream:
#             output.write(outputStream)
#         os.startfile("akou.pdf")
#         print(f"✅ تم إنشاء PDF جديد في: {output_path}")


data = {
    "name": " ابتسا تاسب تات عكّو",
    "lastname": "بن يوسف",
    "place_necence": "غرداية، الجزائر",
    "date_necence": "13/02/1996",
    "telephone": "0666228894",
    "ccp": "06662288 cle: 33",
    "numperiden": "234567890098765",
    "date_ident": "13/02/1998",
    "adresse": " حي البياضة الشوايحة",
    "price_prim": "200000 دج",
    "perc": "10%",
    "allprice": "123456 دج",
    "numcute": "24",
    "montontperm": "12345678 دج",
    "datecute": "2026-01-12",
    "ncompte": "حساب رقم : 123455666 مفتاح : 33",
}

# meka = genratebaladia(data)
# print(meka)
# print(meka)


class genratebaladia:
    def __init__(self, data: dict):
        self.data = data

    def reshape(self, text):
        if not text:
            return ""
        return get_display(arabic_reshaper.reshape(str(text)))

    def generate_installments(
        self, start_date, duration, amount, account_number, mode="full"
    ):
        # إذا كان الوضع جزئي، نعود بجدول يحتوي العناوين فقط أو بيانات محدودة
        if mode == "partial":
            return [
                [
                    self.reshape(cell)
                    for cell in [
                        "ملاحظة",
                        "رقم الحساب",
                        "تاريخ الاقتطاع",
                        "المبلغ",
                        "الشهر",
                    ]
                ]
            ]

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
            month_idx = (base_date.month + i - 1) % 12
            year_inc = (base_date.month + i - 1) // 12
            date = base_date.replace(
                month=month_idx + 1, year=base_date.year + year_inc
            )
            rows.append(
                [
                    "",
                    account_number,
                    date.strftime("%d/%m/%Y"),
                    amount,
                    arabic_months[i],
                ]
            )

        # إضافة سطر الباقي إذا وجد
        if duration > 12:
            remaining = duration - 12
            rows.append(["", account_number, "---", amount, f"باقي - {remaining} أشهر"])

        return [[self.reshape(cell) for cell in row] for row in rows]

    def draw_installment_table(self, can, table_data, x, y):
        table = Table(table_data, colWidths=[80, 110, 70, 65, 70], hAlign="RIGHT")
        style = TableStyle(
            [
                ("BOX", (0, 0), (-1, -1), 1, colors.black),
                ("INNERGRID", (0, 0), (-1, -1), 0.5, colors.black),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("FONTNAME", (0, 0), (-1, -1), "ArabicFont"),
                ("FONTSIZE", (0, 0), (-1, -1), 9),
            ]
        )
        table.setStyle(style)
        table.wrapOn(can, x, y)
        table.drawOn(can, x, y - len(table_data) * 15)

    def fill_pdf_form(self, template_path: str, output_path: str, mode="full"):
        packet = io.BytesIO()
        can = canvas.Canvas(packet, pagesize=A4)

        # الحقول الحساسة التي ستختفي في الوضع الجزئي
        sensitive_fields = ["allprice", "montontperm", "ncompte", "price_prim"]

        def draw(x, y, field_name):
            # التحقق من الوضع والحقل
            if mode == "partial" and field_name in sensitive_fields:
                return
            val = self.data.get(field_name, "")
            can.drawRightString(x, y, self.reshape(val))

        can.setFont("ArabicFont", 8)
        # تعبئة البيانات
        draw(440, 614, "name")
        draw(440, 599, "lastname")
        draw(440, 585, "date_necence")
        draw(440, 569, "place_necence")
        draw(440, 555, "telephone")
        draw(440, 540, "numperiden")
        draw(440, 526, "date_ident")
        draw(440, 512, "adresse")
        draw(173, 614, "price_prim")
        draw(173, 599, "perc")
        draw(173, 584, "allprice")
        draw(173, 569, "numcute")
        draw(173, 555, "montontperm")
        draw(173, 541, "datecute")
        can.setFont("ArabicFont", 8)
        draw(246, 523, "ncompte")
        # ... بقية الحقول ...

        # رسم الجدول بناءً على المود
        table_data = self.generate_installments(
            self.data.get("datecute", "2026-01-01"),
            int(self.data.get("numcute", "12")),
            self.data.get("montontperm", ""),
            self.data.get("ccp", ""),
            mode=mode,
        )
        self.draw_installment_table(can, table_data, x=100, y=440)

        can.save()
        packet.seek(0)

        # دمج وحفظ
        reader = PdfReader(template_path)
        writer = PdfWriter()
        page = reader.pages[0]
        page.merge_page(PdfReader(packet).pages[0])
        writer.add_page(page)

        with open(output_path, "wb") as f:
            writer.write(f)

        os.startfile(output_path)


meka = genratebaladia(data)

# 1. النسخة المملوءة بالكامل
meka.fill_pdf_form("form.pdf", "full_report.pdf", mode="full")

# 2. النسخة شبه الفارغة (المعلومات الشخصية فقط بدون مبالغ)
meka.fill_pdf_form("form.pdf", "empty_prices.pdf", mode="partial")
