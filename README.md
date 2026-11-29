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
