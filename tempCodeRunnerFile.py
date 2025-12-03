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
