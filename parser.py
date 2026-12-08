import json, re
from pypdf import PdfReader

reader = PdfReader("riyazus_salihin_sadece_hadisler.pdf")

# 1. İçindekiler tablosundan (ilk 4 sayfa) 21 bölümün gerçek hadis aralıklarını oku
toc_text = "\n".join(reader.pages[i].extract_text() or "" for i in range(4))
bolumler = []
for m in re.finditer(r'(\d{1,2})\.\s*Bölüm\s+(.+?)\s+(\d{1,4})\s*[-–]\s*(\d{1,4})', toc_text):
    bolumler.append((int(m.group(3)), int(m.group(4)), f"{m.group(1)}. Bölüm: {m.group(2).strip()}"))

def get_bolum(no):
    for s, e, ad in bolumler:
        if s <= no <= e:
            return ad
    return "Riyazü's-Salihin"

# 2. Gövde metnini (sayfa 5'ten itibaren) al, kelimeleri yapıştırmadan satırları birleştir
pages_text = []
for idx in range(4, len(reader.pages)):
    txt = reader.pages[idx].extract_text() or ""
    txt = re.sub(r'([a-zçğıöşüâîû])-\n([a-zçğıöşüâîû])', r'\1\2', txt)
    pages_text.append(txt)

cleaned_text = "\n".join(line.strip() for line in "\n".join(pages_text).splitlines() if line.strip())

# 3. Satır başında veya nokta/tırnak sonrasında gelen tüm 1-1900 hadis bloklarını yakala
pattern = re.compile(r'(?:^|\n)(\d{1,4})\.\s+(.+?)(?=(?:\n\d{1,4}\.\s+)|\Z)', re.DOTALL)
hadisler = []
gorulen = set()

for match in pattern.finditer(cleaned_text):
    no = int(match.group(1))
    if no < 1 or no > 1900 or no in gorulen:
        continue
    gorulen.add(no)
    body = re.sub(r'\s+', ' ', match.group(2).strip())

    # Kaynak/tahriç satırını tırnak kapanışından veya son cümleden ayır
    kaynak_match = re.search(r'(?:”|"|\.)\s*((?:Buhârî|Müslim|Ebû Dâvûd|Tirmizî|Nesâî|İbni Mâce|Muvatta|Dârimî|Ahmed)\b.+)$', body)
    if kaynak_match:
        kaynak = kaynak_match.group(1).strip()
        metin = body[:kaynak_match.start() + 1].strip()
    else:
        kaynak = ""
        metin = body

    hadisler.append({
        "id": no,
        "bolum": get_bolum(no),
        "metin": metin,
        "kaynak": kaynak
    })

hadisler.sort(key=lambda x: x["id"])
with open("data/hadisler.json", "w", encoding="utf-8") as f:
    json.dump(hadisler, f, ensure_ascii=False, indent=2)

eksikler = sorted(set(range(1, 1901)) - gorulen)
print(f"Güncel Net Hadis Sayısı: {len(hadisler)} | Eksik ID sayısı: {len(eksikler)}")
if eksikler:
    print("Eksik ID'ler:", eksikler[:15])
