from cv import fill_pdf_form
from readit import generate_ccp_page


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

personelinfo =  {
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
        "datecute":"2022-2-2"
    }


fill_pdf_form("form.pdf", "filledform.pdf", personelinfo, monthlypay, mode="full")
fill_pdf_form("form.pdf", "filledform5.pdf", personelinfo, monthlypay, mode="particullair")
generate_ccp_page(personelinfo, monthlypay, mode="full")
generate_ccp_page(personelinfo, monthlypay, mode="particullair")

# sample = {
#     "first_name": "MOHAOOEDjjjjjjj88888",
#     "last_name": "MOHAOOEDGGGGGGhhhhhhhhhhhhhhhh",
#     "nin": "1029384756102938499888888",
#     "ccp_no": "12345678914444",
#     "cle": "224444",
#     "jour": "224444",
#     "month": "67444",
#     "year": "6799444",
#     "montant": "2299999999999",
#     "foit": "229999944444",
# }
# generate_ccp_page(sample ,  mode = "full")
# generate_ccp_page(sample , mode = "particullair")
