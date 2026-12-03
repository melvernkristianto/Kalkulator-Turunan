<div align="center">
  <h1>Kalping</h1>
  <p>Kalping merupakan aplikasi kalkulator khusus yang dirancang untuk menghitung turunan fungsi dan menampilkan langkah penyelesaiannya secara lengkap.</p>
</div>

### Library Python yang Digunakan

| Library | Kegunaan |
| :--- | :--- |
| `re` | (*Regular Expression*) Memvalidasi dan memformat teks input rumus dari pengguna sebelum dihitung (misalnya mengubah penulisan pangkat `^` menjadi `**` atau perkalian implisit seperti `2x` menjadi `2*x`). |
| `sympy` | Melakukan komputasi matematika simbolik, seperti memproses ekspresi aljabar, menghitung turunan (*differentiation*), dan menyederhanakan hasil rumus. |
| `customtkinter` | Membangun antarmuka pengguna grafis (GUI) aplikasi desktop yang lebih modern dan responsif dibandingkan `tkinter` standar. |

### Arti Simbol Regex yang Digunakan

| Simbol / Kode | Arti |
| :--- | :--- |
| `re.sub(pola, ganti, teks)` | Mencari semua teks yang cocok dengan `pola`, lalu menggantinya dengan `ganti`. |
| `r'...'` | *Raw string*, agar tanda `\` tidak dianggap karakter *escape* biasa oleh Python. |
| `(...)` | Membuat **grup tangkapan** agar karakter yang cocok bisa dipanggil ulang. |
| `\d` | Mencocokkan satu digit angka (`0` sampai `9`). |
| `[a-zA-Z(]` | Mencocokkan salah satu karakter: huruf kecil, huruf besar, atau `(`. |
| `\)` | Mencocokkan tanda kurung tutup `)` secara literal. |
| `[a-zA-Z0-9(]` | Mencocokkan salah satu karakter: huruf kecil, huruf besar, angka, atau `(`. |
| `\1` dan `\2` | Mengambil ulang isi **Grup 1** dan **Grup 2** yang tertangkap untuk digabungkan dengan `*`. |

### Fungsi-Fungsi sp

| Perintah di Kode | Kegunaan |
| :--- | :--- |
| `sp.Symbol('x')` | Memberi tahu Python bahwa huruf `x` adalah variabel matematika. |
| `sp.sympify(...)` | Mengubah teks biasa (string) menjadi rumus matematika yang bisa dihitung. |
| `sp.diff(ekspresi, x)` | Menghitung turunan (*differentiation*) dari rumus terhadap $x$. |
| `sp.simplify(...)` | Menyederhanakan bentuk hasil aljabar. |
| `sp.sin`, `sp.cos`, `sp.tan` | Representasi fungsi trigonometri simbolik. |

### Alur Kerja Aplikasi

```mermaid
flowchart TD
    A["1. Pengguna menjalankan main.py"] --> B["2. Membuka GUI (gui.py: KalkulatorTurunanUI)"]
    B --> C["3. Input soal lewat keypad → tersimpan di self.soal_layar"]
    C --> D["4. Klik 'HITUNG & TAMPILKAN LANGKAH' → proses_turunan()"]
    D --> E["5. Kirim soal_layar ke proses_hitung(soal_str) di main.py"]
    E --> F["6. terjemahkan_ke_sympy() → ubah ^, √(, dan sisipkan *"]
    F --> G["7. sp.sympify() → konversi teks menjadi objek SymPy"]
    G --> H{"8. validasi_soal()\nHanya variabel x & fungsi valid?"}
    H -- Tidak --> I["Tampilkan pesan error di UI"]
    H -- Ya --> J["9. Hitung sp.diff() & sp.simplify() + susun penjelasan_langkah()"]
    J --> K["10. Format hasil dengan format_math() dan tampilkan di GUI"]
```

1. **Inisialisasi (`main.py` → `gui.py`):** Saat `main.py` dijalankan, program membuat jendela `KalkulatorTurunanUI` dari `gui.py` dan menghubungkan fungsi `proses_hitung` sebagai pemroses logikanya.
2. **Input Soal (`gui.py`):** Setiap tombol keypad yang ditekan dikumpulkan oleh `klik_tombol()` ke dalam variabel `self.soal_layar` dan ditampilkan di layar input (`entry_input`).
3. **Pemicu Perhitungan (`gui.py`):** Saat tombol **HITUNG & TAMPILKAN LANGKAH** ditekan, `proses_turunan()` mengirimkan teks `self.soal_layar` ke fungsi `proses_hitung(soal_str)` di `main.py`.
4. **Penerjemahan & Validasi (`main.py`):**
   * `terjemahkan_ke_sympy()` mengubah simbol `^` menjadi `**`, `√(` menjadi `sqrt(`, serta menyisipkan tanda kali `*` otomatis menggunakan `re.sub()`.
   * `sp.sympify()` mengubah teks menjadi objek matematika SymPy.
   * `validasi_soal()` memastikan input hanya memakai variabel `x` dan fungsi matematika yang valid (jika tidak, aplikasi langsung menampilkan pesan error).
5. **Perhitungan & Penyusunan Langkah (`main.py`):** Turunan dihitung dengan `sp.diff()` dan disederhanakan dengan `sp.simplify()`, lalu `penjelasan_langkah()` memecah soal per suku untuk menampilkan aturan yang dipakai (konstanta, pangkat, perkalian, trigonometri, dan aturan rantai).
6. **Menampilkan Hasil (`gui.py`):** Hasil akhir diformat ulang oleh `format_math()` agar ramah dibaca manusia, lalu ditampilkan pada label hasil `f'(x) =` dan panel **Langkah-Langkah**.
