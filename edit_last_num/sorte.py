# -*- coding: utf-8 -*-
# ترتيب الأسطر في ملف نصي حسب آخر ثلاث أرقام

# 1. نقرأ الملف
with open("data.txt", "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]

# 2. نرتب الأسطر حسب آخر ثلاث أرقام
sorted_lines = sorted(lines, key=lambda x: int(x[-3:]))  # تصاعدي

# لو تريد الترتيب تنازلي:
# sorted_lines = sorted(lines, key=lambda x: int(x[-3:]), reverse=True)

# 3. نكتب النتائج في ملف جديد
with open("sorted.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(sorted_lines))

print("✅ تم ترتيب الملف بنجاح!")
