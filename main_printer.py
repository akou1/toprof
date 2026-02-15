from PyPDF2 import PdfWriter, PdfReader
import win32api
import os
import time

# استيراد موديولاتك
from cv import fill_pdf_form
from readit import generate_ccp_page


def print_full_bundle(data):
    """تأخذ قاموس بيانات واحد وتخرج حزمة أوراق مرتبة للطابعة"""

    writer = PdfWriter()
    temp_files = []

    try:
        # 1. توليد الملفات المؤقتة
        # أ. النسخة الممتلئة (نكررها مرتين إذا أردت نسختين)
        f_full = "temp_full.pdf"
        fill_pdf_form("form.pdf", f_full, data, mode="full")
        temp_files.append(f_full)

        # ب. النسخة شبه الفارغة
        f_part = "temp_part.pdf"
        fill_pdf_form("form.pdf", f_part, data, mode="partial")
        temp_files.append(f_part)

        # ج. صفحة الصك CCP (تأخذ بياناتها من نفس الـ data)
        f_ccp = "temp_ccp.pdf"
        generate_ccp_page(data, output_path=f_ccp)
        temp_files.append(f_ccp)

        f_ccp_part = "temp_ccp_part.pdf"
        generate_ccp_page(data, output_path=f_ccp_part)
        temp_files.append(f_ccp_part)

        # --- ترتيب الصفحات في "مهمة طباعة" واحدة ---
        # الترتيب: 2 ممتلئ -> 1 فارغ -> 1 صك
        page_order = [f_full, f_part, f_ccp, f_ccp_part, f_ccp_part, f_ccp_part]

        for file_path in page_order:
            if os.path.exists(file_path):
                reader = PdfReader(file_path)
                for page in reader.pages:
                    writer.add_page(page)

        # 2. حفظ الملف النهائي المجمع
        final_bundle = "final_to_print.pdf"
        with open(final_bundle, "wb") as f:
            writer.write(f)

        # 3. إرسال أمر الطباعة (أمر واحد لـ 4 صفحات)
        win32api.ShellExecute(0, "print", final_bundle, None, ".", 0)
        print("✅ تم إرسال الملف الموحد للطابعة بنجاح.")

    except Exception as e:
        print(f"❌ حدث خطأ: {e}")

    finally:
        # تنظيف الجهاز من الملفات المؤقتة بعد قليل لضمان انتهاء الطباعة
        time.sleep(5)
        for f in temp_files + ["final_to_print.pdf"]:
            if os.path.exists(f):
                try:
                    os.remove(f)
                except:
                    pass


# --- التشغيل ---
# datar هو القاموس الشامل الذي يحتوي على (name, ccp, price_prim, etc.)
# print_full_bundle(datar)
