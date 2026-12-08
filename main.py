import re
import sympy as sp
from gui import KalkulatorTurunanUI

# ==============================================================================
# CONTOH SOAL SESUAI 10 ATURAN TURUNAN (KALKULUS TM) + TRIGONOMETRI (SIN, COS, TAN)
# ==============================================================================
# 1. Aturan 1: f(x) = k              -> contoh: 8  atau  -15
# 2. Aturan 2: f(x) = kx             -> contoh: 7x  atau  -4x
# 3. Aturan 3: f(x) = kx^n           -> contoh: 3x^4  atau  5x^2
# 4. Aturan 4: f(x) = u · v          -> contoh: x^2 * sin(x)  atau  (x + 1) * e^x
# 5. Aturan 5: f(x) = u / v          -> contoh: (2x + 1) / (x - 3)  atau  sin(x) / x
# 6. Aturan 6: f(x) = u ± v          -> contoh: x^3 + 4x - 7  atau  sin(x) - cos(x)
# 7. Aturan 7: f(x) = e^u            -> contoh: e^(3x)  atau  e^(x^2 + 1)
# 8. Aturan 8: f(x) = ln(u)          -> contoh: ln(5x)  atau  ln(x^2 + 2)
# 9. Aturan 9: f(x) = u^n            -> contoh: (2x + 3)^4  atau  (sin(x))^3
# 10. Aturan 10: f(x) = √u           -> contoh: √(4x + 1)  atau  √(x^2 + 9)
# Trigonometri (sin, cos, tan)      -> contoh: sin(2x) , cos(3x^2) , tan(4x + 1)
# ==============================================================================

# Variabel simbol matematika utama
x = sp.Symbol('x')

# ================= FUNGSI PENERJEMAH & FORMATTING =================

def terjemahkan_ke_sympy(teks):
    # Menerjemahkan teks input pengguna agar bisa dipahami oleh SymPy
    # Contoh input: "3x^4 + √(2x + 1) - ln(3x) + sin(2x)"
    teks = teks.strip().replace("^", "**")
    teks = teks.replace("√(", "sqrt(")
    # Tangani √x tanpa kurung jika ditulis misal √x -> sqrt(x)
    teks = re.sub(r'√([a-zA-Z0-9_]+)', r'sqrt(\1)', teks)
    # Tangani e^(...) atau e^x sebagai exp(...) -> contoh: e^(2x) atau e^x
    teks = re.sub(r'\be\s*\*\*\s*\(([^()]+)\)', r'exp(\1)', teks)
    teks = re.sub(r'\be\s*\*\*\s*([a-zA-Z0-9_]+)', r'exp(\1)', teks)
    # Perkalian implisit: 2x -> 2*x, 2sin(x) -> 2*sin(x), (x+1)(x-1) -> (x+1)*(x-1)
    teks = re.sub(r'(\d)([a-zA-Z(])', r'\1*\2', teks)
    teks = re.sub(r'(\))([a-zA-Z0-9(])', r'\1*\2', teks)
    return teks

def format_math(soal):
    # Mengubah format SymPy kembali ke format teks yang ramah dibaca manusia
    hasil = str(soal)
    hasil = hasil.replace("exp", "e^")
    hasil = hasil.replace("log", "ln")
    hasil = hasil.replace("**", "^")
    hasil = hasil.replace("sqrt", "√")
    hasil = hasil.replace("*", "")
    return hasil

# ================= DETEKSI ATURAN & LANGKAH PENYELESAIAN =================

def deteksi_trig(suku):
    # Mendeteksi fungsi trigonometri sin, cos, tan (dan aturan rantai sudut u)
    # Contoh: sin(3x), cos(x^2), tan(2x + 1)
    penjelasan = []
    kamus_trig = [
        (sp.sin, "sin(u)", "d/dx [sin(u)] = cos(u) · u'"),
        (sp.cos, "cos(u)", "d/dx [cos(u)] = -sin(u) · u'"),
        (sp.tan, "tan(u)", "d/dx [tan(u)] = sec^2(u) · u'"),
    ]
    for jenis_sp, nama, rumus in kamus_trig:
        for item in suku.atoms(jenis_sp):
            u = item.args[0]
            u_aksen = sp.diff(u, x)
            penjelasan.append(f"   • Trigonometri ({nama}): {rumus}")
            if u != x:
                penjelasan.append(
                    f"     Aturan Rantai sudut: u = {format_math(u)} → u' = {format_math(u_aksen)}"
                )
    return penjelasan

def peta_urutan_input(soal_str):
    # Mencatat indeks kemunculan tiap suku sesuai urutan asli yang diketik pengguna
    # Contoh input: "cos(x) + 3x^2 - 5x + 9"
    if not soal_str:
        return {}
    potongan = []
    kedalaman = 0
    awal = 0
    teks = soal_str.replace(" ", "")
    for i, ch in enumerate(teks):
        if ch == "(":
            kedalaman += 1
        elif ch == ")":
            kedalaman -= 1
        elif kedalaman == 0 and ch in "+-" and i > 0 and teks[i - 1] not in "^*/(":
            potongan.append(teks[awal:i])
            awal = i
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

def analisis_aturan_suku(suku):
    # Mengidentifikasi aturan 1–5 dan 7–10 + trigonometri (sin, cos, tan) pada satu suku
    catatan = []
    suku_trig = (sp.sin, sp.cos, sp.tan)

    # Aturan 1: f(x) = k => f'(x) = 0 -> contoh: 12
    if not suku.has(x):
        catatan.append("   • Aturan 1: f(x) = k  =>  f'(x) = 0")
        return catatan

    # Aturan 5: f(x) = u / v => f'(x) = (u'·v - u·v') / v^2 -> contoh: (x + 2) / (x - 1)
    pembilang, penyebut = sp.fraction(suku)
    if penyebut != 1 and penyebut.has(x):
        u_aksen = sp.diff(pembilang, x)
        v_aksen = sp.diff(penyebut, x)
        catatan.append("   • Aturan 5: f(x) = u / v  =>  f'(x) = (u'·v - u·v') / v^2")
        catatan.append(
            f"     u = {format_math(pembilang)}, u' = {format_math(u_aksen)} | "
            f"v = {format_math(penyebut)}, v' = {format_math(v_aksen)}"
        )
        if pembilang.has(*suku_trig) or penyebut.has(*suku_trig):
            catatan.extend(deteksi_trig(suku))
        return catatan

    # Aturan 4: f(x) = u · v => f'(x) = u'·v + u·v' -> contoh: x * sin(x)
    if suku.is_Mul:
        faktor_x = [arg for arg in suku.args if arg.has(x)]
        if len(faktor_x) >= 2:
            catatan.append("   • Aturan 4: f(x) = u · v  =>  f'(x) = u'·v + u·v'")

    # Aturan 7: f(x) = e^u => f'(x) = u' · e^u -> contoh: e^(3x)
    for item in suku.atoms(sp.exp):
        u = item.args[0]
        u_aksen = sp.diff(u, x)
        catatan.append("   • Aturan 7: f(x) = e^u  =>  f'(x) = u' · e^u")
        catatan.append(f"     u = {format_math(u)}, u' = {format_math(u_aksen)}")

    # Aturan 8: f(x) = ln(u) => f'(x) = (1 / u) · u' -> contoh: ln(2x + 1)
    for item in suku.atoms(sp.log):
        u = item.args[0]
        u_aksen = sp.diff(u, x)
        catatan.append("   • Aturan 8: f(x) = ln(u)  =>  f'(x) = (1 / u) · u'")
        catatan.append(f"     u = {format_math(u)}, u' = {format_math(u_aksen)}")

    # Aturan 10: f(x) = √u => f'(x) = u' / (2√u) -> contoh: √(3x + 2)
    for item in suku.atoms(sp.Pow):
        basis, eksponen = item.args
        if eksponen == sp.Rational(1, 2) and basis.has(x):
            u_aksen = sp.diff(basis, x)
            catatan.append("   • Aturan 10: f(x) = √u  =>  f'(x) = u' / (2√u)")
            catatan.append(f"     u = {format_math(basis)}, u' = {format_math(u_aksen)}")

    # Aturan 9: f(x) = u^n => f'(x) = n(u)^(n-1) · u' -> contoh: (3x - 1)^5
    if suku.is_Pow:
        basis, eksponen = suku.args
        if eksponen != sp.Rational(1, 2):
            if basis == x:
                catatan.append("   • Aturan 9/3: f(x) = x^n  =>  f'(x) = n·x^(n-1)")
            else:
                u_aksen = sp.diff(basis, x)
                catatan.append("   • Aturan 9: f(x) = u^n  =>  f'(x) = n(u)^(n-1) · u'")
                catatan.append(f"     u = {format_math(basis)}, u' = {format_math(u_aksen)}")

    # Aturan 2 & Aturan 3: f(x) = kx => k  |  f(x) = kx^n => n·kx^(n-1)
    # Contoh Aturan 2: 6x  |  Contoh Aturan 3: 4x^3
    if suku.is_Mul and not suku.has(*suku_trig, sp.exp, sp.log):
        koef, sisa = suku.as_coeff_Mul()
        if sisa == x:
            catatan.append("   • Aturan 2: f(x) = kx  =>  f'(x) = k")
        elif sisa.is_Pow and sisa.args[0] == x and sisa.args[1] != sp.Rational(1, 2):
            catatan.append("   • Aturan 3: f(x) = kx^n  =>  f'(x) = n · kx^(n-1)")

    # Trigonometri (sin, cos, tan)
    if suku.has(*suku_trig):
        catatan.extend(deteksi_trig(suku))

    if not catatan:
        catatan.append("   • Turunkan terhadap variabel x.")

    return catatan

def penjelasan_langkah(soal, soal_str=""):
    # Membuat rincian langkah penyelesaian berdasarkan 10 aturan turunan
    # Contoh gabungan: 4x^3 + 6x - 9 + √(2x + 1) + e^(2x) + ln(x) + sin(3x)
    langkah = []
    langkah.append(f"Soal: f(x) = {format_math(soal)}\n")

    urutan_asli = peta_urutan_input(soal_str)
    suku_trig = (sp.sin, sp.cos, sp.tan)

    def kunci_urut(s):
        pangkat = s.as_coeff_exponent(x)[1]
        is_trig = s.has(*suku_trig)
        return (-pangkat, 1 if is_trig else 0, urutan_asli.get(s, 999))

    suku_suku = sorted(sp.Add.make_args(soal), key=kunci_urut)

    # Aturan 6: f(x) = u ± v => f'(x) = u' ± v'
    if len(suku_suku) > 1:
        langkah.append("1. Aturan 6: f(x) = u ± v  =>  f'(x) = u' ± v'")
        langkah.append("   Turunkan setiap suku secara terpisah.\n")
    else:
        langkah.append("1. Identifikasi Aturan Turunan:\n")

    for suku in suku_suku:
        turunan_suku = sp.diff(suku, x)
        langkah.append(f"   Suku: {format_math(suku)}")
        langkah.extend(analisis_aturan_suku(suku))
        langkah.append(f"   → Hasil turunan suku = {format_math(turunan_suku)}\n")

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
    # Memastikan soal hanya memakai variabel 'x' dan fungsi matematika yang valid
    # Contoh valid: 5x^2 + √(x + 1) - cos(2x) | Contoh tidak valid: 5y^2 + a*x
    if not isinstance(soal, sp.Expr):
        raise ValueError("Soal matematika tidak lengkap.")

    simbol_asing = soal.free_symbols - {x}
    if simbol_asing:
        raise ValueError("Variabel atau penulisan tidak valid.")

    if soal.has(sp.core.function.AppliedUndef):
        raise ValueError("Nama fungsi tidak dikenali.")

def proses_hitung(soal_str):
    # Menerima teks soal dari layar UI, lalu mengembalikan:
    # (status_sukses: bool, teks_hasil: str, teks_langkah: str)
    # Contoh pemanggilan: proses_hitung("3x^2 + 6x - 4")
    try:
        siap_hitung = terjemahkan_ke_sympy(soal_str)
        soal = sp.sympify(siap_hitung)
        validasi_soal(soal)

        hasil_turunan = sp.simplify(sp.diff(soal, x))

        teks_akhir = format_math(hasil_turunan)
        teks_langkah = penjelasan_langkah(soal, soal_str)

        return True, f"f'(x) = {teks_akhir}", teks_langkah
    except Exception:
        pesan_error = "Terjadi kesalahan sintaks atau penulisan.\n"
        return False, "Error: Periksa penulisan!", pesan_error

# ================= TITIK MASUK PROGRAM (ENTRY POINT) =================

if __name__ == "__main__":
    app = KalkulatorTurunanUI(fungsi_hitung=proses_hitung)
    app.mainloop()