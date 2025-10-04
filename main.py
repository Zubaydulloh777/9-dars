#1.1 dan 20 gacha bo‘lgan toq sonlarni ekranga chiqarish.
for qol in range(1, 21, 2):
    print(qol)

#2.Foydalanuvchidan 5 ta son olib, ularning yig‘indisini topish.
yigindi=0
for qol in range(1,6):
    son=int(input(f"{qol}-sonni kiriting: "))
    yigindi=yigindi+son
print(f"Yig'indi: {yigindi}")

#3.Matndagi faqat unli harflarni chiqarish (for va if).
matn = input("Matn kiriting: ")
for harf in matn:
    if harf in "aeiou":
        print(harf)
#4.Foydalanuvchidan son olib, uning faktorialini hisoblash (for).
son = int(input("Sonni kiriting: "))
faktorial = 1
for i in range(1, son + 1):
    faktorial *= i
print(f"Faktoriali: {faktorial}")

#5.Berilgan royxatda faqat musbat sonlarni chiqarish.
royxat = [13, 14, -23, -34, -3, -5, 3, -6, 78, 70, -45]
for son in royxat:
    if son > 0:
        print(son)