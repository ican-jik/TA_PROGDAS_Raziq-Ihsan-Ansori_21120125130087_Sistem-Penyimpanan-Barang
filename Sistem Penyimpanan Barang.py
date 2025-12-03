import tkinter as tk
from tkinter import messagebox
import json
import os

# ==================================
# CLASS BARANG (OOP + SETTER/GETTER)
# ==================================

class Barang:
    def __init__(self, nama, lokasi):
        self.__nama = nama
        self.__lokasi = lokasi

    def get_nama(self):
        return self.__nama

    def get_lokasi(self):
        return self.__lokasi

    def set_nama(self, nama):
        self.__nama = nama

    def set_lokasi(self, lokasi):
        self.__lokasi = lokasi



# ================================
# LOGIN BANG
# ================================

class LoginWindow:
    def __init__(self, root, on_success):
        self.root = root
        self.root.title("Login")
        self.root.geometry("300x200")
        self.root.resizable(False, False)

        self.on_success = on_success  # callback untuk buka aplikasi utama

        tk.Label(root, text="Username").pack(pady=5)
        self.entry_user = tk.Entry(root)
        self.entry_user.pack()

        tk.Label(root, text="Password").pack(pady=5)
        self.entry_pass = tk.Entry(root, show="*")
        self.entry_pass.pack()

        self.status_label = tk.Label(root, text="", fg="red")
        self.status_label.pack(pady=5)

        tk.Button(root, text="Login", command=self.check_login).pack(pady=10)

        self.root.bind('<Return>', lambda event: self.check_login())


    def check_login(self):
        if not os.path.exists("users.json"):
            self.status_label.config(text="users.json tidak ditemukan!")
            return
        
        with open("users.json", "r") as f:
            users = json.load(f)  

        user = self.entry_user.get().strip()
        pw = self.entry_pass.get().strip()

        for u in users:
            if user == u["username"] and pw == u["password"]:
                self.root.destroy()
                self.on_success()
                return

        self.status_label.config(text="Username atau password salah!")


# ================================
# PROGRAM UTAMA BANGET NIH
# ================================

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Pengelolaan Tempat Penyimpanan Barang")
        self.root.geometry("450x380")
        self.root.resizable(False, False)


        self.file_data = "data_barang.json"
        self.data_barang = []
        self.lokasi_list = ["Lemari 1", "Lemari 2", "Laci", "Rak Atas", "Rak Bawah"]

        self.load_data()

        tk.Label(root, text="Sistem Penyimpanan Barang", font=("Times New Roman", 20)).pack(pady=12)

        tk.Button(root, text="Tambah Barang", width=30, command=self.tambah_barang).pack(pady=4)
        tk.Button(root, text="Lihat Semua Barang", width=30, command=self.lihat_barang).pack(pady=4)
        tk.Button(root, text="Cari Barang", width=30, command=self.cari_barang).pack(pady=4)
        tk.Button(root, text="Hapus Barang", width=30, command=self.hapus_barang).pack(pady=4)
        tk.Button(root, text="Keluar", width=30, command=root.quit).pack(pady=10)

    # ================================
    # LOAD + SAVE DATA
    # ================================
    def load_data(self):
        if not os.path.exists(self.file_data):
            return
        with open(self.file_data, "r") as f:
            data = json.load(f)
            for item in data:
                barang = Barang(item["nama"], item["lokasi"])
                self.data_barang.append(barang)

    def save_data(self):
        data = [{"nama": b.get_nama(), "lokasi": b.get_lokasi()} for b in self.data_barang]
        with open(self.file_data, "w") as f:
            json.dump(data, f, indent=4)

    # ================================
    # TAMBAH BARANG
    # ================================
    def tambah_barang(self):
        window = tk.Toplevel(self.root)
        window.title("Tambah Barang")
        window.geometry("320x240")
        window.resizable(False, False)

        tk.Label(window, text="Nama Barang").pack(pady=5)
        entry_nama = tk.Entry(window)
        entry_nama.pack()

        tk.Label(window, text="Pilih Lokasi Penyimpanan").pack(pady=5)
        lokasi_var = tk.StringVar()
        lokasi_var.set(self.lokasi_list[0])
        tk.OptionMenu(window, lokasi_var, *self.lokasi_list).pack()

        output_label = tk.Label(window, text="", font=("Arial", 10, "bold"))
        output_label.pack(pady=5)

        def simpan():
            nama = entry_nama.get().strip()
            lokasi = lokasi_var.get()
            if not nama:
                output_label.config(text="Nama barang tidak boleh kosong!", fg="red")
                return
            if len(nama) > 50:
                output_label.config(text="Nama terlalu panjang!", fg="red")
                return

            barang = Barang(nama, lokasi)
            self.data_barang.append(barang)
            self.save_data()

            output_label.config(text="Barang berhasil ditambahkan!", fg="green")
            entry_nama.delete(0, tk.END)
            lokasi_var.set(self.lokasi_list[0])

        tk.Button(window, text="Simpan", command=simpan).pack(pady=10)
        window.bind("<Return>", lambda event: simpan())

    # ================================
    # LIHAT SEMUA BARANG
    # ================================
    def lihat_barang(self):
        window = tk.Toplevel(self.root)
        window.title("Daftar Barang")
        window.geometry("360x320")

        frame = tk.Frame(window)
        frame.pack(fill="both", expand=True)
        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        text_area = tk.Text(frame, width=45, height=15, yscrollcommand=scrollbar.set)
        text_area.pack(side=tk.LEFT, fill="both", expand=True)
        scrollbar.config(command=text_area.yview)

        if not self.data_barang:
            text_area.insert(tk.END, "Belum ada barang.\n")
        else:
            for barang in self.data_barang:
                text_area.insert(tk.END, f"- {barang.get_nama()} → {barang.get_lokasi()}\n")

    # ================================
    # CARI BARANG BUTTON
    # ===============================

    def cari_barang(self):
        window = tk.Toplevel(self.root)
        window.title("Pilihan Pencarian")
        window.geometry("320x180")
        window.resizable(False, False)

        tk.Label(window, text="Pilih Jenis Pencarian", font=("Arial", 12, "bold")).pack(pady=20)

        # Frame untuk button
        button_frame = tk.Frame(window)
        button_frame.pack(pady=20)

        # Button cari berdasarkan nama
        tk.Button(button_frame, text="Cari Barang dari Nama", 
                 width=25, command=self.cari_berdasarkan_nama).pack(pady=8)

        # Button cari berdasarkan lokasi
        tk.Button(button_frame, text="Cari Barang dari Lokasi", 
                 width=25, command=self.cari_berdasarkan_lokasi).pack(pady=8)



    # ================================
    # CARI BARANG DARI NAMA
    # ================================
    def cari_berdasarkan_nama(self):
        window = tk.Toplevel(self.root)
        window.title("Cari Barang")
        window.geometry("320x200")
        window.resizable(False, False)

        tk.Label(window, text="Nama Barang yang Dicari").pack(pady=5)
        entry_cari = tk.Entry(window)
        entry_cari.pack()

        output_label = tk.Label(window, text="", font=("Arial", 10, "bold"))
        output_label.pack(pady=5)

        def proses():
            nama = entry_cari.get().strip()
            if not nama:
                output_label.config(text="Masukkan nama barang!", fg="red")
                return
            for barang in self.data_barang:
                if barang.get_nama().lower() == nama.lower():
                    output_label.config(text=f"{nama} ada di {barang.get_lokasi()}", fg="green")
                    return
            output_label.config(text="Barang tidak ditemukan.", fg="red")

        tk.Button(window, text="Cari", command=proses).pack(pady=10)
        window.bind("<Return>", lambda event: proses())

    # ================================
    # CARI BARANG BERDASARKAN LOKASI
    # ================================
    def cari_berdasarkan_lokasi(self):
        window = tk.Toplevel(self.root)
        window.title("Cari Barang Berdasarkan Lokasi")
        window.geometry("320x250")
        window.resizable(False, False)

        tk.Label(window, text="Pilih Lokasi").pack(pady=5)
        lokasi_var = tk.StringVar()
        lokasi_var.set(self.lokasi_list[0])
        tk.OptionMenu(window, lokasi_var, *self.lokasi_list).pack()

        frame = tk.Frame(window)
        frame.pack(fill="both", expand=True, pady=5)
        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        text_area = tk.Text(frame, height=10, width=35, yscrollcommand=scrollbar.set)
        text_area.pack(side=tk.LEFT, fill="both", expand=True)
        scrollbar.config(command=text_area.yview)

        def proses():
            lokasi = lokasi_var.get()
            text_area.delete("1.0", tk.END)
            found = False
            for barang in self.data_barang:
                if barang.get_lokasi() == lokasi:
                    text_area.insert(tk.END, f"- {barang.get_nama()}\n")
                    found = True
            if not found:
                text_area.insert(tk.END, "Tidak ada barang di lokasi ini.")

        tk.Button(window, text="Tampilkan", command=proses).pack(pady=5)
        window.bind("<Return>", lambda event: proses())


    # ================================
    # HAPUS BARANG 3.0 
    # ================================
    def hapus_barang(self):
        window = tk.Toplevel(self.root)
        window.title("Hapus Barang")
        window.geometry("350x350")
        window.resizable(False, False)

        tk.Label(window, text="Pilih Barang yang Akan Dihapus", font=("Arial", 11, "bold")).pack(pady=8)

        frame = tk.Frame(window)
        frame.pack(fill="both", expand=True, pady=5)


        listbox = tk.Listbox(frame, selectmode=tk.MULTIPLE, width=40, height=12)
        listbox.pack(side=tk.LEFT, fill="both", expand=True)

        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=listbox.yview)

        # Masukin data barang ke listbox
        for i, barang in enumerate(self.data_barang):
            listbox.insert(tk.END, f"{barang.get_nama()}  →  {barang.get_lokasi()}")

        output_label = tk.Label(window, text="", font=("Arial", 10, "bold"))
        output_label.pack(pady=8)

        def proses_hapus():
            selected = listbox.curselection()

            if not selected:
                output_label.config(text="Pilih barang dulu!", fg="red")
                return

            # Konfirmasi yes no
            if not messagebox.askyesno("Konfirmasi", "Yakin ingin menghapus barang yang dipilih?"):
                return

            # Hapus dari data_barang 
            for index in reversed(selected):
                del self.data_barang[index]

            self.save_data()

            # Refresh listbox
            listbox.delete(0, tk.END)
            for barang in self.data_barang:
                listbox.insert(tk.END, f"{barang.get_nama()}  →  {barang.get_lokasi()}")

            output_label.config(text="Barang berhasil dihapus!", fg="green")

        tk.Button(window, text="Hapus Barang Terpilih", width=25, command=proses_hapus).pack(pady=10)

        window.bind('<Return>', lambda event: proses_hapus())


# ================================
# KITA MULAI DISINI
# ================================

def start_app():
    root = tk.Tk()
    app = App(root)
    root.mainloop()

login_root = tk.Tk()
LoginWindow(login_root, start_app)
login_root.mainloop()

