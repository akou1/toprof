import re

with open("data.txt", "r", encoding="utf-8") as f:
    data_content = f.readlines()
base = [
    "0002016212M.GHEDEIR AMAR SAID        00000009216.00\\d{2}/\\d{2}/\\d{4}0021027518",
    "0028914994MME DAOUDI YAMINA          00000012150.00\\d{2}/\\d{2}/\\d{4}0021027518",
    "0020284184M.ZIN BACHIR BEN MOHA      00000011115.00\\d{2}/\\d{2}/\\d{4}0021027518",
    "0016019794M.OUANKARBI ABDELLAH       00000012122.00\\d{2}/\\d{2}/\\d{4}0021027518",
    "0014356815M.DJABALLAH MED LAKHDAR    00000002045.00\\d{2}/\\d{2}/\\d{4}0021027518",
    "0011206851MME GUEZEI NADJIA          00000004680.00\\d{2}/\\d{2}/\\d{4}0021027518",
    "0040074730M.BOUTERA TAKI EDDINE      00000012441.00\\d{2}/\\d{2}/\\d{4}0021027518",
    "0011280699M.MADOUI SALAH             00000037855.00\\d{2}/\\d{2}/\\d{4}0021027518",
    "0030018253MLLE ZERIG SALIHA          00000012352.00\\d{2}/\\d{2}/\\d{4}0021027518",
    "0002462010M.KENFOUD MAHMOUD          00000017650.00\\d{2}/\\d{2}/\\d{4}0021027518",
    "0004632251M.LADJALI LAZHAR           00000020000.00\\d{2}/\\d{2}/\\d{4}0021027518",
    "0026682010MME CHIHANI NAZIHA         00000039200.00\\d{2}/\\d{2}/\\d{4}0021027518",
    "0005998536M.ZEGHDI AHMED             00000008000.00\\d{2}/\\d{2}/\\d{4}0021027518",
    "0012456508MME AZEB ATHMANE OUANASSA  00000008550.00\\d{2}/\\d{2}/\\d{4}0021027518",
    "0017457663MLLE NEOUIOUA MERIEM       00000008558.00\\d{2}/\\d{2}/\\d{4}0021027518",
    "0023370250M.SLIMANI AYMEN            00000008300.00\\d{2}/\\d{2}/\\d{4}0021027518",
    "0011205208MLLE CHOKEUR HEDDI         00000032000.00\\d{2}/\\d{2}/\\d{4}0021027518",
]
x=0

for base_da in data_content:
    # delete last \n
    base_data = base_da.strip("\n")
    # show if len is none
    if len(base_da)>3:
       #delete last 6 digit 
       data = base_data[0:71]
    #    loop for base regex
       for  basenum in base:
        #    search with regex
           corectvalue = re.search(basenum, data)
        #    show if regex true or none
           if corectvalue:
            #    edit last 3 num
               lint = str(int(base_data[-3:]) + 200)
               base_data = base_data.replace(base_data[-3:], lint)
            #    add in text file
            #    with open("lastdadd.txt", "a") as akou:
            #        akou.write(f"{base_data}\n")
               x+=1
               break
       for basenum in base:
           corectvalue = re.search(basenum, data)
           if corectvalue == None:
               with open("afteredit.txt", "a") as akou:
                # base data is the old + 200
                akou.write(f"{base_data}\n")
               break
    else:
        break
print(x)    