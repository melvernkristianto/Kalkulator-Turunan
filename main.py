import re
import sympy as sp
from gui import KalkulatorTurunanUI

# Variabel simbol matematika utama
x = sp.Symbol('x')

# ================= FUNGSI PENERJEMAH & FORMATTING =================

def terjemahkan_ke_sympy(teks):
    # Menerjemahkan teks input pengguna agar bisa dipahami oleh SymPy
    teks = teks.replace("^", "**")
    teks = teks.replace("√(", "sqrt(")
    teks = re.sub(r'(\d)([a-zA-Z(])', r'\1*\2', teks)
    teks = re.sub(r'(\))([a-zA-Z0-9(])', r'\1*\2', teks)
    return teks

def format_math(soal):
    # Mengubah format SymPy kembali ke format teks yang ramah dibaca manusia
    hasil = str(soal)
    hasil = hasil.replace("**", "^")
    hasil = hasil.replace("sqrt", "√")
    hasil = hasil.replace("*", "")
    return hasil

# ================= DETEKSI ATURAN & LANGKAH PENYELESAIAN =================

def deteksi_rumus_trigonometri(suku):
    # Mendeteksi fungsi trigonometri spesifik dan menyertakan rumus dasar + aturan rantai
    penjelasan = []
    
    # rumus rumus dasar trigonometri
    kamus_trig = [
        (sp.sin, "sin(x)", "d/dx [sin(x)] = cos(x)"),
        (sp.cos, "cos(x)", "d/dx [cos(x)] = -sin(x)"),
        (sp.tan, "tan(x)", "d/dx [tan(x)] = sec^2(x)"),
        (sp.cot, "cot(x)", "d/dx [cot(x)] = -csc^2(x)"),
        (sp.sec, "sec(x)", "d/dx [sec(x)] = sec(x)·tan(x)"),
        (sp.csc, "csc(x)", "d/dx [csc(x)] = -csc(x)·cot(x)")
    ]

    for jenis_sp, nama, rumus in kamus_trig:
        daftar_atom = list(suku.atoms(jenis_sp))
        for item in daftar_atom:
            u = item.args[0]  # Sudut di dalam fungsi trigonometri (misal: 3x^2)
            u_aksen = sp.diff(u, x)
            
            penjelasan.append(f"   • Rumus Dasar Trigonometri ({nama}):")
            penjelasan.append(f"     {rumus}")
            
            # Jika sudut u bukan hanya 'x' (misal sin(2x) atau cos(x^2)), jabarkan aturan rantai
            if u != x:
                penjelasan.append(f"   • Aturan Rantai (Turunan Sudut):")
                penjelasan.append(f"     Misal u = {format_math(u)}  →  u' = {format_math(u_aksen)}")

    return penjelasan

def peta_urutan_input(soal_str):
    """Mencatat indeks kemunculan tiap suku sesuai urutan asli yang diketik pengguna"""
    if not soal_str:
        return {}
    potongan = []
    kedalaman = 0
    awal = 0
    teks = soal_str.replace(" ", "")
    for idx, ch in enumerate(teks):
        if ch == "(":
            kedalaman += 1
        elif ch == ")":
            kedalaman -= 1
        elif kedalaman == 0 and ch in "+-" and idx > 0 and teks[idx - 1] not in "^*/(":
            potongan.append(teks[awal:idx])
            awal = idx
    potongan.append(teks[awal:])

    urutan = {}
    for pos, bagian in enumerate(potongan):
        try:
            obj = sp.sympify(terjemahkan_ke_sympy(bagian))
            if obj not in urutan:
                urutan[obj] = pos
        except Exception:
            pass
    return urutan

def penjelasan_langkah(soal, soal_str=""):
    """Membuat rincian langkah penyelesaian berdasarkan bentuk fungsi matematika"""
    langkah = []
    langkah.append(f"Soal: f(x) = {format_math(soal)}\n")

    # Non-trigonometri diurutkan dari pangkat tertinggi; trigonometri mengikuti urutan dari depan
    urutan_asli = peta_urutan_input(soal_str)
    suku_trig = (sp.sin, sp.cos, sp.tan, sp.cot, sp.sec, sp.csc)

    def kunci_urut(s):
        pangkat = s.as_coeff_exponent(x)[1]
        is_trig = s.has(*suku_trig)
        return (-pangkat, 1 if is_trig else 0, urutan_asli.get(s, 999))

    suku_suku = sorted(sp.Add.make_args(soal), key=kunci_urut)
    
    if len(suku_suku) > 1:
        langkah.append("1. Gunakan Aturan Penjumlahan/Pengurangan:")
        langkah.append("   Turunkan setiap suku secara terpisah.\n")
    else:
        langkah.append("1. Identifikasi Bentuk Fungsi & Rumus Dasar:\n")

    # program memproses setiap suku satu per satu
    for i, suku in enumerate(suku_suku, start=1):
        turunan_suku = sp.diff(suku, x)
        suku_str = format_math(suku)
        hasil_suku_str = format_math(turunan_suku)

        langkah.append(f"   {suku_str}")

        # Cek apakah mengandung fungsi trigonometri
        if suku.has(sp.sin, sp.cos, sp.tan, sp.cot, sp.sec, sp.csc):
            # Cek jika ada aturan perkalian (misal: x^2 * sin(x))
            faktor_bervariabel = [a for a in suku.args if a.has(x)] if suku.is_Mul else []
            if len(faktor_bervariabel) >= 2:
                langkah.append("   • Aturan Perkalian: (u·v)' = u'v + uv'")
            
            detail_trig = deteksi_rumus_trigonometri(suku)
            langkah.extend(detail_trig)

        elif not suku.has(x):
            # cth : 5
            langkah.append("   • Rumus Dasar Konstanta: d/dx [c] = 0")
        elif suku.is_Pow or (suku.is_Mul and any(arg.is_Pow or arg == x for arg in suku.args)):
            # cth : 3*x^2
            langkah.append("   • Rumus Dasar Pangkat: d/dx [a·x^n] = a·n·x^(n-1)")
        elif suku.is_Mul and len([a for a in suku.args if a.has(x)]) >= 2:
            # cth : (x+1)*(x^2+3)
            langkah.append("   • Aturan Perkalian: (u·v)' = u'v + uv'")
        else:
            langkah.append("   • Turunkan terhadap variabel x.")

        langkah.append(f"   → Hasil turunan = {hasil_suku_str}\n")

    # Langkah penggabungan & penyederhanaan
    turunan_mentah = sp.diff(soal, x)
    turunan_akhir = sp.simplify(turunan_mentah)

    langkah.append("2. Gabungkan Semua Hasil Turunan:")
    langkah.append(f"   f'(x) = {format_math(turunan_mentah)}\n")

    if str(turunan_mentah) != str(turunan_akhir):
        langkah.append("3. Sederhanakan Bentuk Akhir:")
        langkah.append(f"   f'(x) = {format_math(turunan_akhir)}\n")

    langkah.append(f"HASIL AKHIR: f'(x) = {format_math(turunan_akhir)}")

    return "\n".join(langkah)

# ================= FUNGSI EKSEKUSI UTAMA (DIHUBUNGKAN KE UI) =================

def validasi_soal(soal):
    """Memastikan soal hanya memakai variabel 'x' dan fungsi matematika yang valid"""
    if not isinstance(soal, sp.Expr):
        raise ValueError("Soal matematika tidak lengkap.")

    simbol_asing = soal.free_symbols - {x}
    if simbol_asing:
        raise ValueError("Variabel atau penulisan tidak valid.")

    if soal.has(sp.core.function.AppliedUndef):
        raise ValueError("Nama fungsi tidak dikenali.")

def proses_hitung(soal_str):
    """
    Menerima teks soal dari layar UI, lalu mengembalikan:
    (status_sukses: bool, teks_hasil: str, teks_langkah: str)
    """
    try:
        siap_hitung = terjemahkan_ke_sympy(soal_str)
        soal = sp.sympify(siap_hitung)
        validasi_soal(soal)

        hasil_turunan = sp.simplify(sp.diff(soal, x))

        teks_akhir = format_math(hasil_turunan)
        teks_langkah = penjelasan_langkah(soal, soal_str)

        return True, f"f'(x) = {teks_akhir}", teks_langkah
    except Exception:
        pesan_error = ("Terjadi kesalahan sintaks atau penulisan.\n")
        return False, "Error!", pesan_error

# ================= TITIK MASUK PROGRAM (ENTRY POINT) =================

if __name__ == "__main__":
    app = KalkulatorTurunanUI(fungsi_hitung=proses_hitung)
    app.mainloop()
