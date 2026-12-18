# Praktikum Teori Graf

Repository ini berisi implementasi program Python untuk memenuhi tugas praktikum mata kuliah **Teori Graf**, yang mencakup dua permasalahan berikut.

## Struktur Repository

```text
Praktikum-Teori-Graf/
├── Closed Tour.png
├── Open Tour.png
├── Praktikum 1_LMIS.py
├── Praktikum 2_TKT.py
└── README.md
```

## Praktikum 1 – Largest Monotonically Increasing Subsequence (LMIS)

**Deskripsi:** 

Program untuk mencari subsequence meningkat terpanjang dari suatu deret bilangan.

**Algoritma:**
- Tree
- Recursive Backtracking

**Fitur:**
- Menerima input deret bilangan bulat.
- Membentuk struktur Tree berdasarkan kemungkinan subsequence.
- Mencari seluruh subsequence meningkat dengan panjang maksimum.
- Menampilkan panjang dan seluruh hasil LMIS.
- Melakukan validasi input.

**Cara Menjalankan:**

```bash
python "Praktikum 1_LMIS.py"
```

## Praktikum 2 – The Knight's Tour (TKT)

**Deskripsi:**

Program untuk mencari lintasan kuda pada papan catur 8 × 8 sehingga setiap kotak dikunjungi tepat satu kali.

**Algoritma:**
- Warnsdorff's Heuristic
- Recursive Backtracking

**Jenis Lintasan:**
- **Open Tour:** Kuda dapat mengakhiri lintasan di kotak mana saja setelah mengunjungi seluruh kotak.
- **Closed Tour:** Kotak terakhir harus dapat terhubung kembali ke kotak awal melalui satu langkah kuda.

**Fitur:**
- Memilih mode Open Tour atau Closed Tour.
- Menentukan koordinat awal kuda.
- Memvalidasi pergerakan kuda.
- Menggunakan Warnsdorff's Heuristic untuk menentukan prioritas langkah.
- Menggunakan Backtracking ketika menemukan jalan buntu.
- Menampilkan urutan lintasan pada terminal.
- Menghasilkan visualisasi lintasan.

**Cara Menjalankan:**

```bash
python "Praktikum 2_TKT.py"
```

Pilih mode lintasan (`1` untuk Open Tour atau `2` untuk Closed Tour), kemudian masukkan koordinat awal kuda.

### Hasil Visualisasi

**Open Tour**

![Open Tour](Open%20Tour.png)

**Closed Tour**

![Closed Tour](Closed%20Tour.png)

## Requirements

- Python 3.x
- Tidak memerlukan library eksternal.

## Contributors

Kelompok 7 - Teori Graf ER234306:
- 5053251001 Rokhmatul Ilma Khanifa 
- 5053251006 Aurelia Nurdiansyah Putri
- 5053251034 Nabila Ainiya Rahman
