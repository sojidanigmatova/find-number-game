import random as r


def odam_topadi():
    step = 0
    random = r.randint(1, 10)
    print("Men (1,10) son o'yladim, o'ylagan sonimni topishga harakat qiling")

    while True:
        son = int(input("Son kiriting\n>>>"))
        step += 1
        if son == random:
            print(f"{step} urinishda topdingiz men o'ylagan son {random} edi")
            return step
        elif son > random:
            print("Men o'ylagan son kichikroq")
        else:
            print("Men o'ylagan son kattaroq")


def kompyuter_topadi(step):
    low = 1
    high = 10
    pcStep = 0
    print("Endi sizni navbatingiz 1,10 gacha raqam o'ylang men topishga harakat qilaman")
    sorov = input("O'ylab bo'ldingizmi > yes(1)/no(0)")

    if sorov == '1':
        while True:
            guess = r.randint(low, high)
            answer = input(f"{guess}? agar to'g'ri bo'lsa (T), kichikroq bo'lsa (-), kattaroq bo'lsa (+)").strip().lower()
            pcStep += 1

            if answer == 't':
                if pcStep < step:
                    print(f"Men yutdim {pcStep} ta urinishda topdim")
                elif pcStep > step:
                    print(f"Siz yutdingiz menda {pcStep} urinish")
                else:
                    print(f"Durrang ikkalamizda ham {pcStep} urinish")
                break
            elif answer == '+':
                low = guess + 1
            elif answer == '-':
                high = guess - 1
    else:
        print("Okay mad")


step = odam_topadi()
kompyuter_topadi(step)