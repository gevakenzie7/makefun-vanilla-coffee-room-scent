"""Luxury Vanilla Coffee Room Scent Recipe - make.fun $2/5, cap 800.

Recall tipe 1 (formula/resep): terakhir Matcha 44,6% dan Kitchen Candle
50,1%. Kunci wajib: dosis kanonis tidak encer, notes pertama brief
(vanilla) memimpin, angka persis yang bisa dieksekusi, langkah bernomor,
suhu + rasio + batas kegagalan. Dilarang daftar alat, persamaan cek,
judul twist, dan notes dibalik.

Survei referensi (struktur saja, teks baru): simmer pot kanonis memakai
biji kopi utuh, vanilla, kayu manis dan air; vanilla masuk belakangan,
simmer pelan bukan mendidih, air ditambah lagi saat menyusut.

Improvisasi dari dua kekalahan itu: vanilla memimpin dengan biji kopi
utuh yang diretakkan (bukan bubuk, supaya kopi tidak menenggelamkan
vanilla) dan biji vanilla baru masuk di menit ke-30. Dosis penuh
30g kopi per 1000ml air, tanpa karakter terbuang ke daftar alat.

Varian satu mekanisme yang diadu:
- ekstrak vanilla vs pod: pod menang, tanpa alkohol/solvent mudah terbakar.
- kopi bubuk vs biji utuh retak: utuh menang, aroma lebih seimbang.
- mendidih vs bare simmer 85-90C: simmer menang, vanilla tidak hilang.

Entry final 775 dari 800 karakter, dihitung program di bawah.
Batas aman ditulis eksplisit di entry: room scent only, jangan ditinggal,
dinginkan lalu simpan di kulkas, pakai sekali lagi besoknya, lalu buang.
"""

ENTRY = """Vanilla-Coffee Room Scent (1L simmer pot)
30g whole coffee beans, lightly cracked; 1 vanilla pod (3g), split; 1 cinnamon stick (3g); 5g cocoa nibs; 2 cardamom pods, cracked; 10g dark brown sugar; 2 orange-peel strips (6g, no pith); 1000ml water.
1. Dry-toast beans, cocoa and cardamom 60 seconds until glossy and nutty; do not grind, or coffee shouts over vanilla.
2. Add water, cinnamon, peel, sugar and empty pod. Bare simmer at 85-90C, never boiling, 30 minutes.
3. Scrape in vanilla seeds; simmer 15 minutes more. Top back to 1000ml with hot water every 30 minutes, up to 3 hours.
Scent: vanilla first, then roast coffee, cocoa and orange lift - a hotel lobby, not a spilled latte. Room scent only; never leave unattended. Cool, refrigerate, reuse once next day, discard."""

if __name__ == "__main__":
    import os

    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    for key in ("30g", "vanilla pod", "1000ml", "85-90C", "30 minutes",
                "vanilla first", "Room scent only"):
        assert key in ENTRY, key
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))
    print(ENTRY)
