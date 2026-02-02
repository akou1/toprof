# import  readit ,putpdf


# sample = {
#     "first_name": "MOHAjjjjjjjjjj",
#     "last_name": "MOHAOOjjjjjjjjjjjjjjjjjjjj",
#     "nin": "10293847561029",
#     "ccp_no": "12345678914444",
#     "cle": "224444",
#     "jour": "224444",
#     "month": "67444",
#     "year": "6799444",
#     "montant": "2299999999999",
#     "foit": "229999944444",
# }
# sample2 = {
#     "first_name": "MOH",
#     "last_name": "MOHAOOjjjjjjjjjjjjjjjjjjjj",
#     "nin": "10293847561029",
#     "ccp_no": "12345678914444",
#     "cle": "224444",
#     "jour": "224444",
#     "month": "67444",
#     "year": "6799444",
#     "montant": "2299999999999",
#     "foit": "229999944444",
# }

# gc = readit.generate_ccp_page(sample)

# datar = {
#     "name": " ا تاسب",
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

# putpdf.fill_pdf_form("form.pdf", "filled_form.pdf", datar)

# gc = readit.generate_ccp_page(sample2)


sample = {
    "first_name": "MOHAOOEDjjjjjjj88888",
    "last_name": "MOHAOOEDGGGGGGhhhhhhhhhhhhhhhh",
    "nin": "1029384756102938499888888",
    "ccp_no": "12345678914444",
    "cle": "224444",
    "jour": "224444",
    "month": "67444",
    "year": "6799444",
    "montant": "2299999999999",
    "foit": "229999944444",
}

print(sample.get("jour"))
