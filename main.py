savollar = [
    {
        "savol": "Python dasturlash tilida ro'yxat qanday belgi bilan ochiladi?",
        "variantlar": ["A) []", "B) {}", "C) ()", "D) <>"],
        "togri_javob": "A"
    },
    {
        "savol": "1 + 1 * 2 ning natijasi nechaga teng?",
        "variantlar": ["A) 4", "B) 3", "C) 2", "D) 6"],
        "togri_javob": "B"
    },
    {
        "savol": "Python'da funksiya qaysi kalit so'z bilan yaraladi?",
        "variantlar": ["A) func", "B) function", "C) def", "D) define"],
        "togri_javob": "C"
    },
    {
        "savol": "O'zbekiston poytaxti qaysi shahar?",
        "variantlar": ["A) Samarqand", "B) Buxoro", "C) Farg'ona", "D) Toshkent"],
        "togri_javob": "D"
    },
    {
        "savol": "10 ning kvadrati nechaga teng?",
        "variantlar": ["A) 20", "B) 100", "C) 50", "D) 1000"],
        "togri_javob": "B"
    },
    {
        "savol": "Python'da tsikl yaratish uchun qaysi kalit so'z ishlatiladi?",
        "variantlar": ["A) loop", "B) repeat", "C) for", "D) cycle"],
        "togri_javob": "C"
    },
    {
        "savol": "Amudaryo qaysi dengizga quyiladi (tarixiy)?",
        "variantlar": ["A) Orol dengizi", "B) Kaspiy dengizi", "C) Qora dengiz", "D) O'rta dengiz"],
        "togri_javob": "A"
    }
]

toplangan_ball = 0
javoblar_tarixi = []


def savol_berish(savol_malumoti, tartib_raqami):
    global toplangan_ball

    print(f"\n{tartib_raqami}-savol: {savol_malumoti['savol']}")
    for variant in savol_malumoti["variantlar"]:
        print(variant)

    javob = input("Javobingiz (A/B/C/D): ").upper()
    togri_javob = savol_malumoti["togri_javob"]

    if javob == togri_javob:
        print("To'g'ri javob!")
        toplangan_ball += 1
        javoblar_tarixi.append({"savol": savol_malumoti["savol"], "natija": "to'g'ri"})
    else:
        print(f"Noto'g'ri. To'g'ri javob: {togri_javob}")
        javoblar_tarixi.append({"savol": savol_malumoti["savol"], "natija": "noto'g'ri"})


def natijani_baholash(ball, jami):
    foiz = (ball / jami) * 100

    if foiz >= 80:
        baho = "A'lo"
    elif foiz >= 60:
        baho = "Yaxshi"
    elif foiz >= 40:
        baho = "Qoniqarli"
    else:
        baho = "Qoniqarsiz"

    return foiz, baho


def natijalarni_korsatish():
    print("\n=== VIKTORINA NATIJALARI ===")
    print(f"To'plangan ball: {toplangan_ball} / {len(savollar)}")

    foiz, baho = natijani_baholash(toplangan_ball, len(savollar))
    print(f"Foiz: {round(foiz, 1)}%")
    print(f"Baho: {baho}")


def batafsil_tarix():
    print("\n=== Batafsil natijalar ===")
    raqam = 1
    for yozuv in javoblar_tarixi:
        print(f"{raqam}. {yozuv['savol']} - {yozuv['natija']}")
        raqam += 1


def notogri_javoblar_soni():
    soni = 0
    for yozuv in javoblar_tarixi:
        if yozuv["natija"] == "noto'g'ri":
            soni += 1
    return soni


def eng_qiyin_mavzu_haqida_maslahat(foiz):
    print("\n=== Maslahat ===")
    if foiz >= 80:
        print("Ajoyib natija! Shunday davom eting.")
    elif foiz >= 60:
        print("Yaxshi natija, lekin yana mashq qilish kerak.")
    elif foiz >= 40:
        print("O'rtacha natija. Mavzularni qaytarib chiqing.")
    else:
        print("Ko'proq mashq qilishingiz kerak. Berilmang!")


def togri_javoblar_royxati():
    print("\n=== To'g'ri javob berilgan savollar ===")
    topildi = False
    for yozuv in javoblar_tarixi:
        if yozuv["natija"] == "to'g'ri":
            print(f"- {yozuv['savol']}")
            topildi = True
    if not topildi:
        print("To'g'ri javob berilgan savol yo'q")


def vaqt_hisoblagichi_haqida():
    print("\nEslatma: bu versiyada vaqt hisoblagichi mavjud emas,")
    print("lekin siz o'zingiz vaqtni belgilab, tezlikni sinab ko'rishingiz mumkin.")


def dastur_haqida():
    print("=== VIKTORINA O'YINIGA XUSH KELIBSIZ ===")
    print(f"Jami {len(savollar)} ta savol bo'ladi")
    print("Har bir savolga A, B, C yoki D harfi bilan javob bering")
    print()


def qayta_boshlash():
    global toplangan_ball
    toplangan_ball = 0
    javoblar_tarixi.clear()


def asosiy_dastur():
    dastur_haqida()

    tartib_raqami = 1
    for savol_malumoti in savollar:
        savol_berish(savol_malumoti, tartib_raqami)
        tartib_raqami += 1

    natijalarni_korsatish()

    korish = input("\nBatafsil natijalarni ko'rmoqchimisiz? (ha/yoq): ")
    if korish.lower() == "ha":
        batafsil_tarix()

    notogri_soni = notogri_javoblar_soni()
    print(f"\nJami noto'g'ri javoblar soni: {notogri_soni}")

    foiz, baho = natijani_baholash(toplangan_ball, len(savollar))
    eng_qiyin_mavzu_haqida_maslahat(foiz)

    togri_royxat = input("\nTo'g'ri javob bergan savollaringizni ko'rmoqchimisiz? (ha/yoq): ")
    if togri_royxat.lower() == "ha":
        togri_javoblar_royxati()

    vaqt_hisoblagichi_haqida()

    qayta = input("\nQayta boshlamoqchimisiz? (ha/yoq): ")
    if qayta.lower() == "ha":
        qayta_boshlash()
        asosiy_dastur()
    else:
        print("O'yin yakunlandi. Xayr!")


asosiy_dastur()