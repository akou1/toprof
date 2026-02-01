from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional, Dict
from PIL import Image
import base64
import io
from datetime import datetime
from putpdf import fill_pdf_form

app = FastAPI()


# ✅ نموذج البيانات المستقبلة من الهاتف
class MrzPayload(BaseModel):
    # DG1
    firstName: str
    lastName: str
    documentNumber: str
    dateOfBirth: str
    dateOfExpiry: str
    nationality: str
    gender: str

    # DG11
    firstNameArabic: Optional[str] = None
    lastNameArabic: Optional[str] = None
    fullNameArabic: Optional[str] = None
    nationalId: Optional[str] = None

    # DG12
    dg12Raw: Optional[str] = None

    dg11Raw: Optional[str] = None
    installmentStartDate: Optional[str] = None

    # DG2
    faceImageBase64: Optional[str] = None

    totalAmount: Optional[float] = None
    interestRate: Optional[float] = None
    months: Optional[int] = None
    downPayment: Optional[float] = None
    totalInterest: Optional[float] = None
    totalWithInterest: Optional[float] = None
    finalTotal: Optional[float] = None
    monthlyPayment: Optional[float] = None


# ✅ تنظيف وتحليل DG12
# def clean_dg12(text: str) -> str:
#     return "".join(
#         c for c in text if c.isalnum() or c.isspace() or c in ["<", "_", "↕"]
#     )

# date to real
def datetoreal(daret):
   raw_date = daret  # اليوم + الشهر + السنة
# تحويل إلى كائن تاريخ
   date_obj = datetime.strptime(raw_date, "%y%m%d")
# تنسيقه إلى شكل واضح
   return date_obj.strftime("%Y-%m-%d")


#


def parse_dg12(raw: str) -> Dict[str, str]:
    firstdat=raw.split("<<")
    result = {}

    try:
       
       
       datef=firstdat[1].split("_")
       
       daser=datef[1]
       alldf=f"{daser[1:6]}-{daser[6:8]}-{daser[8:10]}"

       result["cartintity birthday"] = alldf
        

    except Exception as e:
        result["error"] = f"خطأ في التحليل: {str(e)}"

    return result
def parse_dg11(text: str) -> Dict[str, str]:

    alldg = text.split("<<")
    result = {}
    try:
        frname=alldg[1].split("\xa0")
        result["firstname_ar"]=frname[0]
        
        # print(firstarname)
        lastn=alldg[2].split("_")
        result["lastname_ar"]=lastn[0]  
        # print(lastarname)
        idn=lastn[1]
        result["identifier"]=idn[2:]
        # porn place
        bornin=alldg[3].split("_")
        result["bornplace"]=bornin[0]
        # porndate
        dateb=lastn[2]
        datebirth=dateb[-8:]
        dateby=datebirth[:4]
        datebm=datebirth[4:6]
        datebd=datebirth[6:]
        result["datebornal"]=f"{dateby}-{datebm}-{datebd}"
    # print(nemb)
    except Exception as e:
        result["error"] = f"خطأ في التحليل: {str(e)}"

    return result


# ✅ نقطة استقبال البيانات من الهاتف
@app.post("/api/sendData")
async def receive_mrz_data(data: MrzPayload):
    print("📥 تم استلام البيانات من الهاتف:")
    print(f"first name {data.firstName}")
    print(f"first name {data.installmentStartDate}")
    print(f"last name {data.lastName}")
    print(f"last name {data.totalAmount}")
    print(f"last name {data.interestRate}")
    print(f"last name {data.months}")
    print(f"last name {data.monthlyPayment}")
    print(f"رقم الوثيقة: {data.documentNumber}")
    print(f"تاريخ الميلاد: {data.dateOfBirth}")
    print(len(data.dateOfBirth))
    print(f"تاريخ الانتهاء: {data.dateOfExpiry}")
    print(f"الجنسية: {data.nationality}")
    print(f"{data.dg12Raw}")
    parsed_dg12=parse_dg12(data.dg12Raw)
    for key, value in parsed_dg12.items():
        print(f"{key}: {value}")
    if data.dg11Raw:
        print("\n📄 المحتوى الأصلي لـ DG11:")
        print(data.dg11Raw)
    dt=datetoreal(data.dateOfBirth)    

    parsed_dg11 = parse_dg11(data.dg11Raw)
    print("\n📊 تحليل DG11:")
    for key, value in parsed_dg11.items():
        print(f"{key}: {value}")

    datar = {
        "name": parsed_dg11.get("firstname_ar", ""),
        "lastname": parsed_dg11.get("lastname_ar", ""),
        "place_necence": parsed_dg11.get("bornplace", ""),
        "date_necence": dt,
        "telephone": "0666228894",
        "ccp": "06662288 cle: 33",
        "numperiden": parsed_dg11.get("identifier", ""),
        "date_ident": parsed_dg12.get("cartintity birthday", ""),
        "adresse": " حي البياضة الشوايحة",
        "price_prim": "200000 دج",
        "perc": "10%",
        "allprice": "123456 دج",
        "numcute": "24",
        "montontperm": "12345678 دج",
        "datecute": data.installmentStartDate,
        "ncompte": "حساب رقم : 123455666 مفتاح : 33",
    }

    fill_pdf_form("form.pdf", "filled_form.pdf", datar)

    if data.faceImageBase64:
        try:
            image_data = base64.b64decode(data.faceImageBase64)
            image = Image.open(io.BytesIO(image_data))
            image.show()
            print("🖼️ تم عرض صورة الوجه مؤقتًا على الشاشة")
        except Exception as e:
            print(f"❌ خطأ أثناء عرض الصورة: {str(e)}")
    else:
        print("⚠️ لا توجد صورة faceImageBase64 مرسلة")

    return {"status": "success", "message": "✅ تم طباعة كل البيانات وتحليل الصورة"}
