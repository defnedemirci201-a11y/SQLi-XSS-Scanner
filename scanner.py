import sys
import re
import json
from pathlib import Path
from datetime import datetime

klasor = Path(__file__).resolve().parent
girdi = klasor / "form_submissions.txt"
cikti = klasor / "report.json"

if not girdi.is_file():
    print("HATA: form_submissions.txt dosyasi bulunamadi.")
    sys.exit(1)
kurallar = [
    {
        "kural": "SQLi_Tek_Tirnak",
        "desen": r"'",
        "severity": "LOW",
        "öneri": "Parametreli SQL sorgulari kullan."
    },
    {
        "kural": "SQLi_Yorum_Isareti",
        "desen": r"--",
        "severity": "MEDIUM",
        "öneri": "Parametreli sorgular ve girdi dogrulamasi kullan."
    },
    {
        "kural": "XSS_Script",
        "desen": r"<script\b[^>]*>",
        "severity": "HIGH",
        "öneri": "HTML cikti kodlamasi uygula."
    },
    {
        "kural": "XSS_Javascript",
        "desen": r"javascript:",
        "severity": "HIGH",
        "öneri": "URL protokollerini dogrula."
    }
]

temiz = 0
supheli = 0
tum_bulgular = []

risk_ozeti = {
    "LOW": 0,
    "MEDIUM": 0,
    "HIGH": 0
}

with open(girdi, "r", encoding="utf-8") as dosya:
    satirlar = dosya.readlines()

for numara, satir in enumerate(satirlar, start=1):
    satir = satir.strip()
    bulgular = []

    for kural in kurallar:
        if re.search(kural["desen"], satir, re.IGNORECASE):
            bulgu = {
                "satir_no": numara,
                "girdi": satir,
                "kural": kural["kural"],
                "severity": kural["severity"],
                "öneri": kural["öneri"]
            }

            bulgular.append(bulgu)
            tum_bulgular.append(bulgu)
            risk_ozeti[kural["severity"]] += 1

    if bulgular:
        supheli += 1
        print(numara, "SUPHELI")
    else:
        temiz += 1
        print(numara, "TEMIZ")

rapor = {
    "proje_no": 19,
    "proje_adi": "SQLi/XSS Log Tarama Araci",
    "tarama_tarihi": datetime.now().isoformat(),
    "dosya": girdi.name,
    "ozet": {
        "toplam_satir": len(satirlar),
        "temiz_satir": temiz,
        "supheli_satir": supheli,
        "toplam_bulgu": len(tum_bulgular)
    },
    "risk_ozeti": risk_ozeti,
    "bulgular": tum_bulgular
}

with open(cikti, "w", encoding="utf-8") as dosya:
    json.dump(rapor, dosya, ensure_ascii=False, indent=4)

print("\nTARAMA TAMAMLANDI")
print("Toplam satir:", len(satirlar))
print("Temiz satir:", temiz)
print("Supheli satir:", supheli)
print("Toplam bulgu:", len(tum_bulgular))
print("JSON raporu olusturuldu:", cikti.name)
