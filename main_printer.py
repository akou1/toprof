from PyPDF2 import PdfWriter, PdfReader
import win32api
import os
import time
import datetime

# استيراد موديولاتك
from cv import fill_pdf_form
from readit import generate_ccp_page


def print_full_bundle(personelinfo, monthlypay):
    """تأخذ قاموس بيانات واحد وتخرج حزمة أوراق مرتبة للطابعة"""

    writer = PdfWriter()
    temp_files = []
    temp_dir = "printing_archive"
    if not os.path.exists(temp_dir):
        os.makedirs(temp_dir)
    # timestamp = datetime.().strftime("%Y%m%d_%H%M%S")
    # timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    # إذا كتبت: import datetime
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    client_name = personelinfo.get("last_name", "client")
    bundle_name = f"bundle_{client_name}_{timestamp}.pdf"
    final_bundle_path = os.path.join(temp_dir, bundle_name)

    try:
        f_full = os.path.join(temp_dir, f"full_{timestamp}.pdf")
        f_part = os.path.join(temp_dir, f"part_{timestamp}.pdf")
        f_ccp = os.path.join(temp_dir, f"ccp_{timestamp}.pdf")
        f_ccp_part = os.path.join(temp_dir, f"ccp_part{timestamp}.pdf")
        # 1. توليد الملفات المؤقتة
        # أ. النسخة الممتلئة (نكررها مرتين إذا أردت نسختين)
        # f_full = "temp_full.pdf"
        fill_pdf_form("form.pdf", f_full, personelinfo, monthlypay, mode="full")
        temp_files.append(f_full)

        # ب. النسخة شبه الفارغة
        # f_part = "temp_part.pdf"
        fill_pdf_form("form.pdf", f_part, personelinfo, monthlypay, mode="particullair")
        temp_files.append(f_part)

        # ج. صفحة الصك CCP (تأخذ بياناتها من نفس الـ data)
        # f_ccp = "temp_ccp.pdf"
        generate_ccp_page(personelinfo, monthlypay, output_path=f_ccp , mode="full")
        temp_files.append(f_ccp)

        # f_ccp_part = "temp_ccp_part.pdf"
        generate_ccp_page(
            personelinfo, monthlypay, output_path=f_ccp_part, mode="particullair"
        )
        temp_files.append(f_ccp_part)

        # --- ترتيب الصفحات في "مهمة طباعة" واحدة ---
        # الترتيب: 2 ممتلئ -> 1 فارغ -> 1 صك
        page_order = [f_full, f_part, f_ccp, f_ccp_part, f_ccp_part, f_ccp_part]

        for file_path in page_order:
            if os.path.exists(file_path):
                reader = PdfReader(file_path)
                for page in reader.pages:
                    writer.add_page(page)

        with open(final_bundle_path, "wb") as f:
            writer.write(f)

        # 3. إرسال أمر الطباعة
        # نستخدم os.path.abspath لضمان أن الويندوز يجد الملف بالمسار الكامل
        win32api.ShellExecute(
            0, "print", os.path.abspath(final_bundle_path), None, ".", 0
        )

        print(f"✅ تمت العملية. الملف محفوظ في: {final_bundle_path}")

    except Exception as e:
        print(f"❌ حدث خطأ: {e}")

        # 2. حفظ الملف النهائي المجمع
    #     final_bundle = f"{time.time()}final_to_print.pdf"
    #     with open(final_bundle, "wb") as f:
    #         writer.write(f)

    #     # 3. إرسال أمر الطباعة (أمر واحد لـ 4 صفحات)
    #     win32api.ShellExecute(0, "print", final_bundle, None, ".", 0)
    #     print("✅ تم إرسال الملف الموحد للطابعة بنجاح.")

    # except Exception as e:
    #     print(f"❌ حدث خطأ: {e}")

    # finally:
    #     # تنظيف الجهاز من الملفات المؤقتة بعد قليل لضمان انتهاء الطباعة
    #     time.sleep(5)
    #     for f in temp_files + [final_bundle]:
    #         if os.path.exists(f):
    #             try:
    #                 os.remove(f)
    #             except:
    #                 pass


personelinfo = {
    "ccp": "444444",
    "cle": "69",
    "first_name": "تالاتلات",
    "last_name": "تالاتلات",
    "birth_date": "25-20-3838",
    "birth_place": "تالاتلات",
    "address": "تالاتلات",
    "national_id": "34567890567890-",
    "id_issue_date": "888888-880-888",
    "phone": "23456789989",
}

monthlypay = {
    "amount_1": "2777",
    "rate_1": "2222",
    "amount_2": "222",
    "rate_2": "222",
    "months": "27",
    "discount": "222",
    "total_raw": "222",
    "final_total": "222",
    "monthly_cut": "222",
    "datecute": "2022-2-2",
}
print_full_bundle(personelinfo , monthlypay)
# --- التشغيل ---
# datar هو القاموس الشامل الذي يحتوي على (name, ccp, price_prim, etc.)
# print_full_bundle(datar)
