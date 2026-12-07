total = 0
lulus = 0
remedial = 0
tidak_lulus = 0
tertinggi = 0
terendah = 100

jumlah = int(input("Jumlah Mahasiswa:"))
while jumlah != int(jumlah):
    print("harus berupa angka!!")
    jumlah = int(input("Jumlah Mahasiswa:"))

while jumlah < 0 or jumlah > 100:
    print("Data Invalid!")
    jumlah = int(input("Jumlah Mahasiswa:"))

for i in range(jumlah):
    nama = input("Masukan Nama Mahasiswa:")
    nilai = int(input("Masukan Nilai Mahasiswa:"))

if nilai >= 85:
    kategori = "sangat baik"
    lulus += 1
elif nilai >= 60:
    kategori = "baik"
    lulus += 1
elif nilai >= 40:
    kategori = "Remed"
    remedial += 1
else:
    kategori = "Kurang"
    tidak_lulus += 1

print(f"mahasiswa atas nama {nama}, dengan nilai {nilai}, masuk kategori {kategori}")