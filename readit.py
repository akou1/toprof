import io
import os
from reportlab.lib.pagesizes import landscape, A4
from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

try:
    pdfmetrics.registerFont(TTFont("ArabicFontb", "Calibrib.ttf"))
except:
    pass


def draw_fixed_grid(can, text, start_x, y, box_width, font_size=11):
    """
    هذه الدالة ترسم كل حرف في مركز الخانة الخاص به بدقة متناهية
    start_x: إحداثيات بداية أول مربع من اليسار
    box_width: المسافة من منتصف المربع الأول إلى منتصف المربع الثاني
    """
    try:
        can.setFont("ArabicFontb", font_size)
    except:
        can.setFont("Helvetica-Bold", font_size)

    for i, char in enumerate(str(text)):
        # حساب موقع المركز لكل حرف بشكل مستقل
        # التمركز (Centering) يضمن أن الحرف النحيف والعريض كلاهما في الوسط
        char_x = start_x + (i * box_width)
        can.drawCentredString(char_x, y, char)


def generate_ccp_page(personelinfo: dict, monthlypay: dict, output_path, mode="full"):
    template_path = "ccp.pdf"
    # output_path = "print_ready_ccp.pdf"
    packet = io.BytesIO()
    # can = canvas.Canvas(packet, pagesize=A4)
    can = canvas.Canvas(packet, pagesize=landscape(A4))

    first_name = personelinfo.get("first_name", "")[:8]
    ccp_no = personelinfo.get("ccp", "")[:9]
    nin = personelinfo.get("national_id", "")[:19]
    last_name = personelinfo.get("last_name", "")[:10]
    cle = personelinfo.get("cle", "")[:2]
    jour = monthlypay.get("monthly_cut", "")[:2]
    montant = monthlypay.get("amount_1", "")[:7]
    foit = monthlypay.get("months", "")[:2]
    month = monthlypay.get("monthly_cut", "")[:2]
    year = monthlypay.get("datecute", "")[:4]
    if mode == "full":
        draw_fixed_grid(can, first_name , start_x=80, y=495, box_width=14.3)

        draw_fixed_grid(can, last_name, start_x=209, y=495, box_width=14.3)
        # 2. رقم التعريف (NIN) - جرب box_width مناسب للمربعات الصغيرة
        draw_fixed_grid(can, nin, start_x=80, y=450, box_width=14.3)
        # 3. رقم الحساب (CCP) - المربعات عادة تكون حوالي 18-19 نقطة
        draw_fixed_grid(can, ccp_no, start_x=80, y=410, box_width=14.3)

        draw_fixed_grid(can, jour, start_x=80, y=333, box_width=14.3)
        draw_fixed_grid(can, jour, start_x=80, y=291, box_width=14.3)
        draw_fixed_grid(can, jour, start_x=80, y=255, box_width=14.3)
        draw_fixed_grid(can, month, start_x=123, y=291, box_width=14.3)
        draw_fixed_grid(can, month, start_x=123, y=255, box_width=14.3)
        draw_fixed_grid(can, year, start_x=165, y=291, box_width=14.3)
        draw_fixed_grid(can, year, start_x=165, y=255, box_width=14.3)

        draw_fixed_grid(can, montant, start_x=80, y=224, box_width=14.3)
        draw_fixed_grid(can, foit, start_x=83, y=190, box_width=8)

        # 4. المفتاح (CLE)
        draw_fixed_grid(can, cle , start_x=237.5, y=410, box_width=14.3)
        first_name = personelinfo.get("first_name", "")[:16]
        draw_fixed_grid(can, first_name or "", start_x=456, y=495, box_width=14.3)
        last_name = personelinfo.get("last_name", "")[:16]
        draw_fixed_grid(can, last_name, start_x=456, y=458, box_width=14.3)
        draw_fixed_grid(can, cle , start_x=613.5, y=410, box_width=14.3)
        draw_fixed_grid(can, ccp_no, start_x=455, y=410, box_width=14.3)
        draw_fixed_grid(can, jour, start_x=456, y=333, box_width=14.3)
        draw_fixed_grid(can, jour, start_x=455, y=291, box_width=14.3)
        draw_fixed_grid(can, jour, start_x=455, y=255, box_width=14.3)
        draw_fixed_grid(can, month, start_x=500, y=291, box_width=14.3)
        draw_fixed_grid(can, month, start_x=500, y=255, box_width=14.3)
        draw_fixed_grid(can, year, start_x=542, y=291, box_width=14.3)
        draw_fixed_grid(can, year, start_x=542, y=255, box_width=14.3)
        draw_fixed_grid(can, montant, start_x=455, y=224, box_width=14.3)
        draw_fixed_grid(can, foit, start_x=458, y=190, box_width=8)
    elif mode == "particullair":
        draw_fixed_grid(can, first_name , start_x=80, y=495, box_width=14.3)

        draw_fixed_grid(can, last_name, start_x=209, y=495, box_width=14.3)
        # 2. رقم التعريف (NIN) - جرب box_width مناسب للمربعات الصغيرة
        draw_fixed_grid(can, nin, start_x=80, y=450, box_width=14.3)
        # 3. رقم الحساب (CCP) - المربعات عادة تكون حوالي 18-19 نقطة
        draw_fixed_grid(can, ccp_no, start_x=80, y=410, box_width=14.3)

        draw_fixed_grid(can, jour, start_x=80, y=333, box_width=14.3)
        draw_fixed_grid(can, jour, start_x=80, y=291, box_width=14.3)
        draw_fixed_grid(can, jour, start_x=80, y=255, box_width=14.3)
        #    draw_fixed_grid(can, month, start_x=123, y=291, box_width=14.3)
        #    draw_fixed_grid(can, month, start_x=123, y=255, box_width=14.3)
        #    draw_fixed_grid(can, year, start_x=165, y=291, box_width=14.3)
        #    draw_fixed_grid(can, year, start_x=165, y=255, box_width=14.3)

        #    draw_fixed_grid(can, montant, start_x=80, y=224, box_width=14.3)
        #    draw_fixed_grid(can, foit, start_x=83, y=190, box_width=8)

        # 4. المفتاح (CLE)
        draw_fixed_grid(can, cle , start_x=237.5, y=410, box_width=14.3)
        first_name = personelinfo.get("first_name", "")[:16]
        draw_fixed_grid(can, first_name or "", start_x=456, y=495, box_width=14.3)
        last_name = personelinfo.get("last_name", "")[:16]
        draw_fixed_grid(can, last_name, start_x=456, y=458, box_width=14.3)
        draw_fixed_grid(can, cle , start_x=613.5, y=410, box_width=14.3)
        draw_fixed_grid(can, ccp_no, start_x=455, y=410, box_width=14.3)
        draw_fixed_grid(can, jour, start_x=456, y=333, box_width=14.3)
        draw_fixed_grid(can, jour, start_x=455, y=291, box_width=14.3)
        draw_fixed_grid(can, jour, start_x=455, y=255, box_width=14.3)
    #    draw_fixed_grid(can, month, start_x=500, y=291, box_width=14.3)
    #    draw_fixed_grid(can, month, start_x=500, y=255, box_width=14.3)
    #    draw_fixed_grid(can, year, start_x=542, y=291, box_width=14.3)
    #    draw_fixed_grid(can, year, start_x=542, y=255, box_width=14.3)
    #    draw_fixed_grid(can, montant, start_x=455, y=224, box_width=14.3)
    #    draw_fixed_grid(can, foit, start_x=458, y=190, box_width=8)

    can.save()
    # ... باقي الكود الخاص بالدمج والحفظ ...
    packet.seek(0)

    # دمج الطبقة مع القالب
    if os.path.exists(template_path):
        reader = PdfReader(open(template_path, "rb"))
        writer = PdfWriter()

        # بما أن الملف يحتوي صفحة واحدة، نأخذ الصفحة [0]
        page = reader.pages[0]
        overlay = PdfReader(packet).pages[0]
        page.merge_page(overlay)
        writer.add_page(page)

        with open(output_path, "wb") as f:
            writer.write(f)

        # الطباعة الفورية
        os.startfile(output_path)
        print(f"✅ تم إرسال ورقة الـ CCP للطابعة: {output_path}")
    else:
        print(f"❌ خطأ: ملف القالب {template_path} غير موجود!")


# للتجربة الفردية لهذا الملف
# if __name__ == "__main__":
# sample = {
#         "first_name": "MOHAOOEDjjjjjjj88888",
#         "last_name": "MOHAOOEDGGGGGGhhhhhhhhhhhhhhhh",
#         "nin": "1029384756102938499888888",
#         "ccp_no": "12345678914444",
#         "cle": "224444",
#         "jour": "224444",
#         "month": "67444",
#         "year": "6799444",
#         "montant": "2299999999999",
#         "foit": "229999944444",
#     }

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

# generate_ccp_page(personelinfo ,monthlypay , mode="full")
