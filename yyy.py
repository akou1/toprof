from typing import Dict

text = "kz\♫_♫_☼_►_+_◄_B_▬_♫♫KHELLOUT<<خلوط ↕☻☺☺_☼♀NADJAT<<نجاة_►↕119761278014000003_19760407_◄☼EL-OUED<<الوادي_B♂F<<أنثى<<O+_▬☻<<"
text="k\x81\x85\\\x0e_\x0e_\x0f_\x10_+_\x11_B_\x16_\x0e\x10BRAHMIA<<براهمية\xa0\x12\x02\x01\x01_\x0f\x0cKHALED<<خالد_\x10\x12109840389000800003_+\x0819840305_\x11\x19EL MALABIOD<<الماء الابيض_B"

alldg=text.split("<<")
frname=alldg[1].split("\xa0")
firstnamear=frname[0]
lastn=alldg[2].split("_")
lastnamear=lastn[0]
idn=lastn[1]
identifier=idn[2:]
bornin=alldg[3].split("_")
bornplace=bornin[0]
dateb=lastn[2]
datebirth=dateb[-8:]
dateby=datebirth[:4]
datebm=datebirth[4:6]
datebd=datebirth[6:]
print(f"{dateby}-{datebm}-{datebd}")


# # dd=allnamear.split("<<")
# print(dd)
# ispa=allnamear[1]
# lnarrr=ispa.index("_")
# lnar=ispa[:lnarrr]
# print(lnar)
# ddd=allnamear[1]
# fl=ddd.index("A")
# print(len(text))
# dd=ispa.index[" "]
# print(dd)
# print(ask[0])
# ss=ask[0].split("<<")
# print(ss[1])
