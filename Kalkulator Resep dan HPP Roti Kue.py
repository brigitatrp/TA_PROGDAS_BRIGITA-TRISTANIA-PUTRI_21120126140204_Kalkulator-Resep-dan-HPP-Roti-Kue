"""
Rancang Bangun Aplikasi Kalkulator Resep dan Harga Pokok Penjualan (HPP)
Roti/Kue Berbasis GUI Menggunakan Python Tkinter

Tugas Akhir Praktikum Pemrograman Dasar (Modul 1-5 + Modul 8 GUI)
Brigita Tristania Putri 
"""

import math
import tkinter as tk
from tkinter import messagebox, ttk

# ============================================================
# MODUL 1: Variabel, tipe data, list, dan dictionary
# Harga bahan hanyalah contoh, silakan sesuaikan dengan harga pasar.
# ============================================================
BIAYA_KEMASAN_PER_PORSI = 1000   # Rp per porsi
BIAYA_GAS_LISTRIK = 5000         # Rp per batch
BIAYA_TENAGA = 10000             # Rp per batch
BIAYA_ONGKIR = 10000             # Rp per pengiriman
KELIPATAN_HARGA = 500            # pembulatan harga jual
MARGIN_DEFAULT = 30              # persen

BAHAN_ROTI_TAWAR = [
    {"nama": "Tepung terigu protein tinggi", "gram": 500, "harga_per_kg": 14000},
    {"nama": "Gula pasir", "gram": 40, "harga_per_kg": 17000},
    {"nama": "Ragi instan", "gram": 7, "harga_per_kg": 80000},
    {"nama": "Garam", "gram": 8, "harga_per_kg": 10000},
    {"nama": "Susu bubuk", "gram": 25, "harga_per_kg": 60000},
    {"nama": "Margarin", "gram": 50, "harga_per_kg": 38000},
    {"nama": "Telur", "gram": 60, "harga_per_kg": 28000},
]

BAHAN_DONAT = [
    {"nama": "Tepung terigu protein tinggi", "gram": 500, "harga_per_kg": 14000},
    {"nama": "Gula pasir", "gram": 60, "harga_per_kg": 17000},
    {"nama": "Ragi instan", "gram": 7, "harga_per_kg": 80000},
    {"nama": "Telur", "gram": 120, "harga_per_kg": 28000},
    {"nama": "Margarin", "gram": 80, "harga_per_kg": 38000},
    {"nama": "Susu bubuk", "gram": 30, "harga_per_kg": 60000},
    {"nama": "Minyak goreng", "gram": 600, "harga_per_kg": 18000},
    {"nama": "Gula halus (topping)", "gram": 100, "harga_per_kg": 20000},
]

BAHAN_BROWNIES = [
    {"nama": "Dark cooking chocolate", "gram": 200, "harga_per_kg": 90000},
    {"nama": "Tepung terigu", "gram": 100, "harga_per_kg": 12000},
    {"nama": "Gula pasir", "gram": 200, "harga_per_kg": 17000},
    {"nama": "Telur", "gram": 180, "harga_per_kg": 28000},
    {"nama": "Margarin", "gram": 150, "harga_per_kg": 38000},
    {"nama": "Cokelat bubuk", "gram": 30, "harga_per_kg": 100000},
]

BAHAN_BOLU_PANDAN = [
    {"nama": "Tepung terigu", "gram": 150, "harga_per_kg": 12000},
    {"nama": "Gula pasir", "gram": 150, "harga_per_kg": 17000},
    {"nama": "Telur", "gram": 300, "harga_per_kg": 28000},
    {"nama": "Emulsifier (SP)", "gram": 10, "harga_per_kg": 90000},
    {"nama": "Minyak goreng", "gram": 100, "harga_per_kg": 18000},
    {"nama": "Pasta pandan", "gram": 10, "harga_per_kg": 120000},
]

BAHAN_MARTABAK = [
    {"nama": "Tepung terigu", "gram": 250, "harga_per_kg": 12000},
    {"nama": "Gula pasir", "gram": 60, "harga_per_kg": 17000},
    {"nama": "Telur", "gram": 100, "harga_per_kg": 28000},
    {"nama": "Ragi instan", "gram": 3, "harga_per_kg": 80000},
    {"nama": "Baking soda", "gram": 2, "harga_per_kg": 30000},
    {"nama": "Margarin (olesan)", "gram": 30, "harga_per_kg": 38000},
    {"nama": "Meses cokelat", "gram": 60, "harga_per_kg": 50000},
    {"nama": "Keju parut", "gram": 80, "harga_per_kg": 100000},
    {"nama": "Susu kental manis", "gram": 60, "harga_per_kg": 35000},
]

BAHAN_COOKIES = [
    {"nama": "Tepung terigu", "gram": 250, "harga_per_kg": 12000},
    {"nama": "Gula pasir", "gram": 80, "harga_per_kg": 17000},
    {"nama": "Brown sugar", "gram": 100, "harga_per_kg": 30000},
    {"nama": "Mentega", "gram": 125, "harga_per_kg": 90000},
    {"nama": "Telur", "gram": 50, "harga_per_kg": 28000},
    {"nama": "Choc chips", "gram": 150, "harga_per_kg": 80000},
    {"nama": "Baking soda", "gram": 3, "harga_per_kg": 30000},
]


# ============================================================
# MODUL 4: Function
# ============================================================
def hitung_biaya_bahan(gram, harga_per_kg):
    """Biaya satu bahan berdasarkan takaran (gram) dan harga per kg."""
    return gram / 1000 * harga_per_kg


def skala_resep(bahan, porsi_baru, porsi_dasar):
    """Mengalikan takaran semua bahan sesuai jumlah porsi yang diinginkan."""
    faktor = porsi_baru / porsi_dasar
    hasil = []
    for item in bahan:  # MODUL 3: perulangan for
        gram_baru = item["gram"] * faktor
        hasil.append({
            "nama": item["nama"],
            "gram": gram_baru,
            "biaya": hitung_biaya_bahan(gram_baru, item["harga_per_kg"]),
        })
    return hasil


def hitung_hpp(total_bahan, biaya_tambahan, porsi):
    """HPP per porsi = (biaya bahan + biaya tambahan) / jumlah porsi."""
    return (total_bahan + biaya_tambahan) / porsi


def saran_harga_jual(hpp, margin_persen):
    """Harga jual = HPP + margin keuntungan (dalam persen)."""
    return hpp * (1 + margin_persen / 100)


def bulatkan_harga(harga, kelipatan=KELIPATAN_HARGA):
    """Membulatkan harga ke atas sampai kelipatan tertentu (misal 500)."""
    harga = math.ceil(harga)
    while harga % kelipatan != 0:  # MODUL 3: perulangan while
        harga += 1
    return harga


def format_rupiah(angka):
    """Contoh: 12500 -> 'Rp 12.500'."""
    return "Rp " + f"{angka:,.0f}".replace(",", ".")


# ============================================================
# MODUL 5: OOP (class, constructor, inheritance)
# ============================================================
class Resep:
    """Superclass: atribut dan method yang dimiliki semua resep."""

    def __init__(self, nama, porsi_dasar, bahan):
        self.nama = nama
        self.porsi_dasar = porsi_dasar
        self.bahan = bahan

    def total_biaya_dasar(self):
        total = 0
        for item in self.bahan:
            total += hitung_biaya_bahan(item["gram"], item["harga_per_kg"])
        return total

    def info_tambahan(self):
        return "Jenis: Resep umum"


class Roti(Resep):
    """Subclass: roti punya waktu proofing."""

    def __init__(self, nama, porsi_dasar, bahan, waktu_proofing):
        super().__init__(nama, porsi_dasar, bahan)
        self.waktu_proofing = waktu_proofing  # menit

    def info_tambahan(self):
        return f"Jenis: Roti  |  Proofing sekitar {self.waktu_proofing} menit"


class Kue(Resep):
    """Subclass: kue punya suhu oven."""

    def __init__(self, nama, porsi_dasar, bahan, suhu_oven):
        super().__init__(nama, porsi_dasar, bahan)
        self.suhu_oven = suhu_oven  # derajat Celsius

    def info_tambahan(self):
        return f"Jenis: Kue  |  Suhu oven {self.suhu_oven}°C"


def buat_daftar_resep():
    """Membuat dictionary nama resep -> object Resep (instansiasi)."""
    daftar = [
        Roti("Roti Tawar (12 iris)", 12, BAHAN_ROTI_TAWAR, 90),
        Roti("Donat (12 pcs)", 12, BAHAN_DONAT, 60),
        Roti("Martabak Manis (8 potong)", 8, BAHAN_MARTABAK, 45),
        Kue("Brownies (16 potong)", 16, BAHAN_BROWNIES, 170),
        Kue("Bolu Pandan (12 potong)", 12, BAHAN_BOLU_PANDAN, 175),
        Kue("Cookies (20 keping)", 20, BAHAN_COOKIES, 170),
    ]
    hasil = {}
    for resep in daftar:
        hasil[resep.nama] = resep
    return hasil


# ============================================================
# MODUL 8: GUI dengan Tkinter
# ============================================================
class AplikasiResep:
    def __init__(self, root):
        self.root = root
        self.daftar_resep = buat_daftar_resep()

        root.title("Kalkulator Resep & HPP Roti/Kue - Brigita Tristania Putri")
        root.geometry("520x720")
        root.resizable(False, False)

        # Label judul
        tk.Label(root, text="Kalkulator Resep & HPP Roti/Kue",
                 font=("Arial", 14, "bold")).pack(pady=10)

        # Combobox: pilih resep
        tk.Label(root, text="Pilih Resep:").pack()
        self.combo_resep = ttk.Combobox(root, values=list(self.daftar_resep),
                                        state="readonly", width=30)
        self.combo_resep.current(0)
        self.combo_resep.pack(pady=3)
        self.combo_resep.bind("<<ComboboxSelected>>", self.saat_resep_dipilih)

        self.lbl_info = tk.Label(root, text="", fg="gray")
        self.lbl_info.pack()

        # Entry: porsi dan margin
        self.entry_porsi = self.buat_input(root, "Jumlah Porsi:")
        self.entry_margin = self.buat_input(root, "Margin Keuntungan (%):")
        self.entry_margin.insert(0, str(MARGIN_DEFAULT))

        # Checkbutton: biaya tambahan
        tk.Label(root, text="Biaya Tambahan:").pack(pady=(10, 0))
        self.var_kemasan = tk.IntVar()
        self.var_gas = tk.IntVar()
        self.var_tenaga = tk.IntVar()
        self.var_ongkir = tk.IntVar()
        frame_biaya = tk.Frame(root)
        frame_biaya.pack()
        tk.Checkbutton(
            frame_biaya,
            text=f"Kemasan ({format_rupiah(BIAYA_KEMASAN_PER_PORSI)}/porsi)",
            variable=self.var_kemasan).grid(row=0, column=0, sticky="w", padx=8)
        tk.Checkbutton(
            frame_biaya,
            text=f"Gas/Listrik ({format_rupiah(BIAYA_GAS_LISTRIK)}/batch)",
            variable=self.var_gas).grid(row=0, column=1, sticky="w", padx=8)
        tk.Checkbutton(
            frame_biaya,
            text=f"Ongkos tenaga ({format_rupiah(BIAYA_TENAGA)}/batch)",
            variable=self.var_tenaga).grid(row=1, column=0, sticky="w", padx=8)
        tk.Checkbutton(
            frame_biaya,
            text=f"Ongkir ({format_rupiah(BIAYA_ONGKIR)}/pengiriman)",
            variable=self.var_ongkir).grid(row=1, column=1, sticky="w", padx=8)

        # Button
        frame_tombol = tk.Frame(root)
        frame_tombol.pack(pady=12)
        tk.Button(frame_tombol, text="Hitung HPP", command=self.hitung,
                  bg="lightblue", width=14).pack(side="left", padx=5)
        tk.Button(frame_tombol, text="Reset", command=self.reset,
                  width=10).pack(side="left", padx=5)

        # Treeview: tabel bahan hasil scaling
        kolom = ("bahan", "takaran", "biaya")
        self.tabel = ttk.Treeview(root, columns=kolom, show="headings", height=9)
        self.tabel.heading("bahan", text="Bahan")
        self.tabel.heading("takaran", text="Takaran (g)")
        self.tabel.heading("biaya", text="Biaya")
        self.tabel.column("bahan", width=220)
        self.tabel.column("takaran", width=90, anchor="e")
        self.tabel.column("biaya", width=110, anchor="e")
        self.tabel.pack(padx=15)

        # Label hasil
        self.lbl_hasil = tk.Label(root, text="", font=("Arial", 10, "bold"),
                                  justify="left")
        self.lbl_hasil.pack(pady=10)

        self.saat_resep_dipilih()

    def buat_input(self, root, teks):
        tk.Label(root, text=teks).pack(pady=(8, 0))
        entry = tk.Entry(root, width=25)
        entry.pack(pady=2)
        return entry

    def saat_resep_dipilih(self, event=None):
        """Dipanggil saat resep dipilih: isi porsi bawaan dan tampilkan info."""
        resep = self.daftar_resep[self.combo_resep.get()]
        self.entry_porsi.delete(0, tk.END)
        self.entry_porsi.insert(0, str(resep.porsi_dasar))
        self.lbl_info.config(text=resep.info_tambahan())

    def hitung(self):
        resep = self.daftar_resep[self.combo_resep.get()]

        # Validasi input (MODUL 2: percabangan)
        try:
            porsi = int(self.entry_porsi.get().strip())
            margin = float(self.entry_margin.get().strip().replace(",", "."))
        except ValueError:
            messagebox.showerror(
                "Error", "Porsi harus bilangan bulat dan margin harus angka!")
            return
        if porsi <= 0:
            messagebox.showerror("Error", "Jumlah porsi harus lebih dari 0!")
            return
        if margin < 0 or margin > 100:
            messagebox.showerror("Error", "Margin harus antara 0 sampai 100!")
            return

        # Hitung bahan hasil scaling
        hasil_bahan = skala_resep(resep.bahan, porsi, resep.porsi_dasar)
        total_bahan = 0
        for item in hasil_bahan:
            total_bahan += item["biaya"]

        # Biaya tambahan
        biaya_tambahan = 0
        if self.var_kemasan.get() == 1:
            biaya_tambahan += BIAYA_KEMASAN_PER_PORSI * porsi
        if self.var_gas.get() == 1:
            biaya_tambahan += BIAYA_GAS_LISTRIK
        if self.var_tenaga.get() == 1:
            biaya_tambahan += BIAYA_TENAGA
        if self.var_ongkir.get() == 1:
            biaya_tambahan += BIAYA_ONGKIR

        # HPP, harga jual, dan laba
        hpp = hitung_hpp(total_bahan, biaya_tambahan, porsi)
        harga_jual = bulatkan_harga(saran_harga_jual(hpp, margin))
        laba_per_porsi = harga_jual - hpp
        laba_total = laba_per_porsi * porsi

        # Tampilkan tabel bahan
        self.kosongkan_tabel()
        for item in hasil_bahan:
            self.tabel.insert("", tk.END, values=(
                item["nama"],
                f"{item['gram']:.1f}",
                format_rupiah(item["biaya"]),
            ))

        ringkasan = (
            f"Total biaya bahan : {format_rupiah(total_bahan)}\n"
            f"Biaya tambahan    : {format_rupiah(biaya_tambahan)}\n"
            f"HPP per porsi     : {format_rupiah(hpp)}\n"
            f"Saran harga jual  : {format_rupiah(harga_jual)} / porsi"
        )
        self.lbl_hasil.config(text=ringkasan)

        messagebox.showinfo(
            "Hasil Perhitungan",
            f"Resep: {resep.nama}\nJumlah porsi: {porsi}\n\n"
            f"{ringkasan}\n\n"
            f"Estimasi laba per porsi: {format_rupiah(laba_per_porsi)}\n"
            f"Estimasi laba total: {format_rupiah(laba_total)}",
        )

    def kosongkan_tabel(self):
        for baris in self.tabel.get_children():
            self.tabel.delete(baris)

    def reset(self):
        self.combo_resep.current(0)
        self.saat_resep_dipilih()
        self.entry_margin.delete(0, tk.END)
        self.entry_margin.insert(0, str(MARGIN_DEFAULT))
        self.var_kemasan.set(0)
        self.var_gas.set(0)
        self.var_tenaga.set(0)
        self.var_ongkir.set(0)
        self.kosongkan_tabel()
        self.lbl_hasil.config(text="")


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiResep(root)
    root.mainloop()
