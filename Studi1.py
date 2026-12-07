nama = input("Masukan nama mahasiswa:")
nilai = int(input("masukan Nilai Mahasiswa:"))

if nilai >= 85:
    kategori = "A"
elif nilai >= 60:
    kategori = "B"
else:
    kategori = "C"

print(f"Mahasiwa Atas Nama {nama}, dengan Nilai {nilai}, Masuk Kategori {kategori} ")