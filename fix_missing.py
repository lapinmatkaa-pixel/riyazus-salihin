import json, re
from pypdf import PdfReader

reader = PdfReader("riyazus_salihin_sadece_hadisler.pdf")
toc_text = "\n".join(reader.pages[i].extract_text() or "" for i in range(4))
bolumler = [(int(m.group(3)), int(m.group(4)), f"{m.group(1)}. Bölüm: {m.group(2).strip()}")
            for m in re.finditer(r'(\d{1,2})\.\s*Bölüm\s+(.+?)\s+(\d{1,4})\s*[-–]\s*(\d{1,4})', toc_text)]

def get_bolum(no):
    for s, e, ad in bolumler:
        if s <= no <= e:
            return ad
    return "Riyazü's-Salihin"

pages_text = [re.sub(r'([a-zçğıöşüâîû])-\n([a-zçğıöşüâîû])', r'\1\2', reader.pages[i].extract_text() or "")
              for i in range(4, len(reader.pages))]
full_text = re.sub(r'\s+', ' ', "\n".join(pages_text))

# Mevcut 1889 hadisi yükle
hadisler = json.load(open("data/hadisler.json", encoding="utf-8"))
mevcut_idler = {h["id"] for h in hadisler}
eksikler = sorted(set(range(1, 1901)) - mevcut_idler)

for no in eksikler:
    # PDF içinde "no." veya "no-" ile başlayan ve bir sonraki "no+1." hadisine kadar giden bloğu bul
    m = re.search(rf'(?:^|\s){no}[\.\-–]\s+(.+?)(?=\s+{no+1}[\.\-–]\s+|\Z)', full_text)
    if m:
        body = m.group(1).strip()
        kaynak_match = re.search(r'(?:”|"|\.)\s*((?:Buhârî|Müslim|Ebû Dâvûd|Tirmizî|Nesâî|İbni Mâce|Muvatta|Dârimî|Ahmed)\b.+)$', body)
        kaynak = kaynak_match.group(1).strip() if kaynak_match else ""
        metin = body[:kaynak_match.start() + 1].strip() if kaynak_match else body
        hadisler.append({"id": no, "bolum": get_bolum(no), "metin": metin, "kaynak": kaynak})

hadisler.sort(key=lambda x: x["id"])
with open("data/hadisler.json", "w", encoding="utf-8") as f:
    json.dump(hadisler, f, ensure_ascii=False, indent=2)

kalan = sorted(set(range(1, 1901)) - {h["id"] for h in hadisler})
print(f"Tamamlanan Toplam Hadis: {len(hadisler)} | Kalan Eksik: {kalan}")
