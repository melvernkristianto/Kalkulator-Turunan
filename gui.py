import customtkinter as ctk

# --- KONFIGURASI TEMA & WARNA UI/UX (OREN & KREM SOFT) ---
WARNA_BG = "#F97316"             # Latar belakang utama oren cerah
WARNA_LAYAR = "#FFF7ED"          # Krem lembut (soft off-white) untuk kartu layar & panel langkah
WARNA_BORDER = "#EA580C"         # Garis tepi oren tua agar tegas di atas latar oren
WARNA_TOMBOL_ANGKA = "#FFF7ED"   # Krem lembut untuk tombol angka
WARNA_TOMBOL_FUNGSI = "#FED7AA"  # Peach lembut untuk tombol fungsi & operator
WARNA_TOMBOL_AKSI = "#9A3412"    # Oren gelap tegas untuk tombol C dan DEL
WARNA_TOMBOL_HITUNG = "#C2410C"  # Oren tua hangat untuk tombol Hitung
WARNA_TEKS_UTAMA = "#431407"     # Coklat-oren gelap agar kontras & jelas
WARNA_TEKS_HASIL = "#EA580C"     # Oren tegas untuk hasil turunan & judul

ctk.set_appearance_mode("light")

class KalkulatorTurunanUI(ctk.CTk):
    def __init__(self, fungsi_hitung=None):
        super().__init__()

        # Menghubungkan fungsi logika matematika dari luar
        self.fungsi_hitung = fungsi_hitung

        # Pengaturan Jendela Utama
        self.title("Kalkulator Turunan + Rumus Trigonometri")
        self.geometry("880x580")
        self.minsize(500, 380)
        self.configure(fg_color=WARNA_BG)
        self.resizable(True, True)

        self.soal_layar = ""
        self.buat_ui()

    def buat_ui(self):
        # Kedua kolom menyesuaikan lebar jendela secara proporsional (kiri ~40%, kanan ~60%)
        self.grid_columnconfigure(0, weight=2)
        self.grid_columnconfigure(1, weight=3)
        self.grid_rowconfigure(0, weight=1)

        # ================= PANEL KIRI (KALKULATOR) =================
        frame_kiri = ctk.CTkFrame(self, fg_color="transparent")
        frame_kiri.grid(row=0, column=0, padx=(15, 8), pady=15, sticky="nsew")

        # Area Layar Input & Output
        frame_layar = ctk.CTkFrame(
            frame_kiri, fg_color=WARNA_LAYAR, corner_radius=15,
            border_width=1, border_color=WARNA_BORDER
        )
        frame_layar.pack(pady=(0, 15), fill="x")

        lbl_info = ctk.CTkLabel(
            frame_layar, text="f(x) =", font=("Roboto", 13), text_color="#9A3412", anchor="w"
        )
        lbl_info.pack(padx=15, pady=(10, 0), fill="x")

        self.entry_input = ctk.CTkEntry(
            frame_layar,
            font=("Consolas", 19, "bold"),
            fg_color="transparent",
            border_width=0,
            text_color=WARNA_TEKS_UTAMA,
            justify="right"
        )
        self.entry_input.pack(padx=15, pady=(0, 5), fill="x")
        self.entry_input.insert(0, "0")

        garis = ctk.CTkFrame(frame_layar, height=1, fg_color="#FED7AA")
        garis.pack(padx=15, pady=5, fill="x")

        self.lbl_hasil = ctk.CTkLabel(
            frame_layar,
            text="f'(x) = ",
            font=("Consolas", 16, "bold"),
            text_color=WARNA_TEKS_HASIL,
            anchor="e",
            wraplength=280
        )
        self.lbl_hasil.pack(padx=15, pady=(5, 15), fill="x")

        # Sesuaikan wraplength teks hasil secara otomatis saat lebar panel berubah
        frame_layar.bind(
            "<Configure>",
            lambda e: self.lbl_hasil.configure(wraplength=max(100, e.width - 30))
        )

        # Area Tombol
        frame_tombol = ctk.CTkFrame(frame_kiri, fg_color="transparent")
        frame_tombol.pack(pady=5, fill="both", expand=True)

        tata_letak_tombol = [
            ["sin(", "cos(", "tan(", "C", "DEL"],
            ["√(",   "^",    "(",    ")",   "/"],
            ["7",    "8",    "9",    "x",   "*"],
            ["4",    "5",    "6",    "+",   "-"],
            ["1",    "2",    "3",    "0",   "."]
        ]

        for col in range(5):
            frame_tombol.grid_columnconfigure(col, weight=1, uniform="kolom")

        for i, baris in enumerate(tata_letak_tombol):
            frame_tombol.grid_rowconfigure(i, weight=1, uniform="baris")
            for j, teks in enumerate(baris):
                if teks in ["C", "DEL"]:
                    warna = WARNA_TOMBOL_AKSI
                    warna_teks = "#FFF7ED"
                    warna_hover = "#7C2D12"
                elif teks in ["sin(", "cos(", "tan(", "√(", "^", "(", ")", "/", "*", "+", "-"]:
                    warna = WARNA_TOMBOL_FUNGSI
                    warna_teks = "#7C2D12"
                    warna_hover = "#FDBA74"
                else:
                    warna = WARNA_TOMBOL_ANGKA
                    warna_teks = WARNA_TEKS_UTAMA
                    warna_hover = "#FED7AA"

                btn = ctk.CTkButton(
                    frame_tombol,
                    text=teks,
                    font=("Roboto", 13, "bold"),
                    fg_color=warna,
                    hover_color=warna_hover,
                    text_color=warna_teks,
                    border_width=1,
                    border_color=WARNA_BORDER,
                    corner_radius=20,
                    width=40,
                    height=40,
                    command=lambda t=teks: self.klik_tombol(t)
                )
                btn.grid(row=i, column=j, padx=3, pady=3, sticky="nsew")

        # Tombol Eksekusi Utama
        btn_hitung = ctk.CTkButton(
            frame_kiri,
            text="HITUNG & TAMPILKAN LANGKAH",
            font=("Roboto", 13, "bold"),
            fg_color=WARNA_TOMBOL_HITUNG,
            hover_color="#9A3412",
            text_color="#FFF7ED",
            border_width=1,
            border_color="#9A3412",
            corner_radius=20,
            width=0,
            height=40,
            command=self.proses_turunan
        )
        btn_hitung.pack(pady=(10, 0), fill="x")

        # ================= PANEL KANAN (LANGKAH PENYELESAIAN) =================
        frame_kanan = ctk.CTkFrame(
            self, fg_color=WARNA_LAYAR, corner_radius=15,
            border_width=1, border_color=WARNA_BORDER
        )
        frame_kanan.grid(row=0, column=1, padx=(8, 15), pady=15, sticky="nsew")

        lbl_judul_langkah = ctk.CTkLabel(
            frame_kanan,
            text="Langkah-Langkah",
            font=("Roboto", 16, "bold"),
            text_color=WARNA_TEKS_HASIL,
            anchor="center"
        )
        lbl_judul_langkah.pack(padx=15, pady=(15, 10), fill="x")

        self.box_langkah = ctk.CTkTextbox(
            frame_kanan,
            font=("Consolas", 13),
            fg_color="#FFEDD5",
            text_color="#292524",
            border_width=1,
            border_color="#FDBA74",
            corner_radius=10,
            wrap="word"
        )
        self.box_langkah.pack(padx=15, pady=(0, 15), fill="both", expand=True)
        self.tulis_langkah("Masukkan fungsi f(x) di sebelah kiri, lalu klik Hitung untuk melihat rumus dasar dan langkah penyelesaiannya.")

    def tulis_langkah(self, teks):
        self.box_langkah.configure(state="normal")
        self.box_langkah.delete("1.0", "end")
        self.box_langkah.insert("1.0", teks)
        self.box_langkah.configure(state="disabled")

    def klik_tombol(self, nilai):
        if nilai == "C":
            self.soal_layar = ""
            self.perbarui_layar("0")
            self.lbl_hasil.configure(text="f'(x) = ", text_color=WARNA_TEKS_HASIL)
            self.tulis_langkah("Layar dibersihkan. Silakan masukkan fungsi baru.")
        elif nilai == "DEL":
            self.soal_layar = self.soal_layar[:-1]
            self.perbarui_layar(self.soal_layar if self.soal_layar else "0")
        else:
            self.soal_layar += nilai
            self.perbarui_layar(self.soal_layar)

    def perbarui_layar(self, teks):
        self.entry_input.delete(0, "end")
        self.entry_input.insert(0, teks)

    def proses_turunan(self):
        if not self.soal_layar:
            return

        # Panggil fungsi logika yang dihubungkan dari luar
        if self.fungsi_hitung:
            sukses, hasil, langkah = self.fungsi_hitung(self.soal_layar)
            if sukses:
                self.lbl_hasil.configure(text=hasil, text_color=WARNA_TEKS_HASIL)
                self.tulis_langkah(langkah)
            else:
                self.lbl_hasil.configure(text="Error: Periksa penulisan!", text_color="#DC2626")
                self.tulis_langkah(langkah)
