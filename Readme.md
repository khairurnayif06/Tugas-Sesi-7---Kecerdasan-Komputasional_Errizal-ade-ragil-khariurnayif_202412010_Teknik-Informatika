## Absensi 
- Nama: Errizal Ade Ragil Khariurnayif
- NIM: 2024 12 010
- Jurusan: Teknik Informatika

## Penjelasan Code dan Fitur

Program ini adalah sistem presensi data mahasiswa dengan tambahan fitur tambahan seperti edit data mahasiswa, 

## 1. Data Mahasiswa

```python
data_mahasiswa = [
    ["Andi", "Tinggi", "Lengkap"],
    ["Budi", "Rendah", "Tidak Lengkap"],
    ["Citra", "Tinggi", "Tidak Lengkap"],
    ["Deni", "Rendah", "Lengkap"],
    ["Eka", "Tinggi", "Lengkap"],
]
```

Bagian ini berfungsi untuk menyimpan data awal mahasiswa. Setiap data mahasiswa terdiri dari :
- Nama mahasiswa 
- Kehadiran
- dan, Status tugas

## 2. Fungsi `klasifikasi(kehadiran, tugas)`

```python
def klasifikasi(kehadiran, tugas):
    if kehadiran == "Tinggi":
        status = "Aktif"
        if tugas == "Lengkap":
            keterangan = "Mahasiswa Disiplin"
        else:
            keterangan = ""
    else:
        status = ""
        keterangan = ""
    return status, keterangan
```

Pada Bagian ini memiliki fungsi yang digunakan untuk menentukan `status` dan `keterangan` mahasiswa berdasarkan aturan dibawah ini:
- Jika `kehadiran` bernilai `Tinggi`, maka status mahasiswa adalah `Aktif`.
- Jika `kehadiran` `Tinggi` dan `tugas` `Lengkap`, maka keterangannya menjadi `Mahasiswa Disiplin`.
- Namun, iika tugas belum lengkap, maka keterangan akan berstatus kosong atau ditandai dengan garis strp ( - ).
- Dan jika kehadiran rendah, maka status dan keterangan tidak diisi.

## 3. Fungsi `hitung_rekap(data)`

```python
def hitung_rekap(data):
    jumlah_aktif = 0
    jumlah_tidak_aktif = 0
    for nama, kehadiran, tugas in data:
        status, _ = klasifikasi(kehadiran, tugas)
        if status == "Aktif":
            jumlah_aktif += 1
        else:
            jumlah_tidak_aktif += 1
    return jumlah_aktif, jumlah_tidak_aktif
```

Bagian ini memiliki fungsi yang digunakan untuk menghitung jumlah mahasiswa aktif dan tidak aktif. Proses dan alur atau cara kerjanya dilakukan dengan membaca setiap data mahasiswa, lalu memanggil fungsi `klasifikasi()` untuk mengetahui statusnya. Hasil dari fungsi ini nantinya akan dipakai di fitur rekap data.

## 4. Fungsi `tampilkan_tabel(data)`

```python
def tampilkan_tabel(data):
    headers = ["No", "Nama", "Kehadiran", "Tugas", "Status", "Keterangan"]
    rows = []

    for index, (nama, kehadiran, tugas) in enumerate(data, start=1):
        status, keterangan = klasifikasi(kehadiran, tugas)
        rows.append([
            str(index),
            nama,
            kehadiran,
            tugas,
            status if status else "-",
            keterangan if keterangan else "-",
        ])

    widths = [len(header) for header in headers]
    for row in rows:
        for i, value in enumerate(row):
            widths[i] = max(widths[i], len(value))

    separator = "+" + "+".join(["=" * (width + 2) for width in widths]) + "+"
    header_row = "| " + " | ".join(header.center(widths[i]) for i, header in enumerate(headers)) + " |"

    print(separator)
    print(header_row)
    print(separator.replace("=", "-"))
    for row in rows:
        print("| " + " | ".join(row[i].ljust(widths[i]) for i in range(len(row))) + " |")
    print(separator)
```

Bagian ini memiliki fungsi yang berfungsi untuk menampilkan seluruh data mahasiswa dalam bentuk tabel. ketika bentuk tabel keluar yang ditampilkan yaitu antara lain :
- Nomor urut 
- Nama mahasiswa
- Kehadiran mahasiswa
- Tugas mahasiswa
- Status mahasiswa
- dan Keterangan akhir

Pada bagian ini, program juga menghitung lebar setiap kolom secara otomatis agar tampilan tabel tetap rapi. Jika status atau keterangan kosong, program akan menampilkan tanda `-`.

Fitur ini digunakan saat user memilih menu nomor `1`.

## 5. Fungsi `pilih_opsi(prompt, pilihan_valid=None, default=None)`

```python
def pilih_opsi(prompt, pilihan_valid=None, default=None):
    while True:
        jawaban = input(prompt).strip()
        if not jawaban and default is not None:
            return default
        if pilihan_valid is None or jawaban in pilihan_valid:
            return jawaban
        print("Pilihan tidak valid. Silakan coba lagi.")
```

Bagian ini memiliki fungsi yang digunakan untuk membaca input dari user atau pengguna dan memastikan input yang dimasukkan sesuai dengan pilihan yang diperbolehkan. selain digunakan untuk membaca input dan memastikan input sesuai dengan apa yang dimasukkan oleh user, bagian ini memiliki fungsi untuk:
- Menghindari input yang tidak valid
- Membuat validasi menu lebih rapi
- Bisa dipakai ulang di beberapa bagian program

## 6. Fungsi `input_dengan_default(prompt, default, pilihan_valid=None)`

```python
def input_dengan_default(prompt, default, pilihan_valid=None):
    pilihan = f" [{default}]" if default else ""
    while True:
        jawaban = input(f"{prompt}{pilihan}: ").strip()
        if not jawaban:
            return default
        if pilihan_valid is None or jawaban in pilihan_valid:
            return jawaban
        print(f"Input harus salah satu dari: {', '.join(pilihan_valid)}")
```

Pada bagian ini mempunyai fungsi yang digunakan saat proses edit data. Jika user atau pengguna meng klik tombol `Enter` tanpa mengetik isi baru, maka nilai lama akan tetap dipakai bagian ini juga memudahkan user karena:
- Tidak perlu menulis ulang data yang tidak ingin diubah
- Input tetap bisa divalidasi jika ada pilihan tertentu

## 7. Fungsi `edit_data_mahasiswa(data)`

```python
def edit_data_mahasiswa(data):
    if not data:
        print("Tidak ada data mahasiswa untuk diedit.")
        return

    tampilkan_tabel(data)
    print("Masukkan nomor mahasiswa yang ingin diedit, atau 0 untuk kembali.")

    while True:
        nomor = input("Nomor: ").strip()
        if nomor == "0":
            return

        if nomor.isdigit() and 1 <= int(nomor) <= len(data):
            indeks = int(nomor) - 1
            nama, kehadiran, tugas = data[indeks]
            print(f"Mengedit data untuk: {nama}")

            while True:
                print("\nPilih bagian yang ingin diedit:")
                print("1. Nama")
                print("2. Kehadiran")
                print("3. Tugas")
                print("4. Edit semua data")
                print("0. Simpan dan kembali")
                pilihan_edit = pilih_opsi("Pilihan: ", ["0", "1", "2", "3", "4"])

                if pilihan_edit == "0":
                    data[indeks] = [nama, kehadiran, tugas]
                    print("Data berhasil diperbarui.")
                    return
                if pilihan_edit == "1":
                    nama = input_dengan_default("Nama", nama)
                elif pilihan_edit == "2":
                    kehadiran = input_dengan_default(
                        "Kehadiran (Tinggi/Rendah)", kehadiran, ["Tinggi", "Rendah"]
                    )
                elif pilihan_edit == "3":
                    tugas = input_dengan_default(
                        "Tugas (Lengkap/Tidak Lengkap)", tugas, ["Lengkap", "Tidak Lengkap"]
                    )
                else:
                    nama = input_dengan_default("Nama", nama)
                    kehadiran = input_dengan_default(
                        "Kehadiran (Tinggi/Rendah)", kehadiran, ["Tinggi", "Rendah"]
                    )
                    tugas = input_dengan_default(
                        "Tugas (Lengkap/Tidak Lengkap)", tugas, ["Lengkap", "Tidak Lengkap"]
                    )

                status, keterangan = klasifikasi(kehadiran, tugas)
                print("\nPreview hasil edit:")
                print(f"Nama       : {nama}")
                print(f"Kehadiran  : {kehadiran}")
                print(f"Tugas      : {tugas}")
                print(f"Status     : {status if status else '-'}")
                print(f"Keterangan : {keterangan if keterangan else '-'}")

        else:
            print(f"Masukkan angka antara 1 dan {len(data)}, atau 0 untuk kembali.")
```

bagian ini memiliki fungsi yang digunakan untuk mengedit data mahasiswa berdasarkan nomor urut pada tabel.

Alur prosesnya pada fitur ini adalah:
- Mulai dari program yang menampilkan tabel data mahasiswa dulu
- lalu user memilih nomor mahasiswa yang ingin diedit
- Setelah itu user dapat memilih bagian mana yang ingin diedit:
  - Nama
  - Kehadiran
  - Tugas
  - Semua data
- Selanjutnya setelah perubahan dilakukan, program menampilkan preview hasil edit
- Dan terakhir user dapat menyimpan perubahan lalu kembali ke menu utama

## 8. Fungsi `tampilkan_rekap(data)`

```python
def tampilkan_rekap(data):
    jumlah_aktif, jumlah_tidak_aktif = hitung_rekap(data)
    headers = ["Kategori", "Jumlah"]
    rows = [
        ["Mahasiswa Aktif", str(jumlah_aktif)],
        ["Mahasiswa Tidak Aktif", str(jumlah_tidak_aktif)],
    ]

    widths = [len(header) for header in headers]
    for row in rows:
        for i, value in enumerate(row):
            widths[i] = max(widths[i], len(value))

    separator = "+" + "+".join(["=" * (width + 2) for width in widths]) + "+"
    header_row = "| " + " | ".join(header.center(widths[i]) for i, header in enumerate(headers)) + " |"

    print("\nREKAP DATA MAHASISWA")
    print(separator)
    print(header_row)
    print(separator.replace("=", "-"))
    for row in rows:
        print("| " + " | ".join(row[i].ljust(widths[i]) for i in range(len(row))) + " |")
    print(separator)
```

Pada bagian ini memiliki fungsi yang bisa menampilkan rekap jumlah mahasiswa dalam bentuk tabel. Tabel rekap berisi dua kategori:
- Mahasiswa Aktif
- Mahasiswa Tidak Aktif
Rekap ini mengambil hasil perhitungan dari fungsi `hitung_rekap(data)`.

## 9. Fungsi `main()`

```python
def main():
    while True:
        print("\n" + "=" * 58)
        print("       SISTEM PRESENSI MAHASISWA")
        print("=" * 58)
        print("1. Tampilkan data mahasiswa")
        print("2. Edit data mahasiswa")
        print("3. Tampilkan rekap data")
        print("4. Keluar")
        pilihan = pilih_opsi("Pilih menu (1/2/3/4): ", ["1", "2", "3", "4"])

        if pilihan == "1":
            print()
            tampilkan_tabel(data_mahasiswa)
        elif pilihan == "2":
            print()
            edit_data_mahasiswa(data_mahasiswa)
        elif pilihan == "3":
            print()
            tampilkan_rekap(data_mahasiswa)
        else:
            print("Terima kasih. Program selesai.")
            break
```

Bagian ini memiliki fungsi `main()` yang menjadi pusat jalannya program. Bagian ini juga berfungsi untuk menampilkan menu utama dan mengatur fitur yang dipilih user. berikut adalah
isi dari menu utama saat ini yaitu:
1. Tampilkan data mahasiswa
2. Edit data mahasiswa
3. Tampilkan rekap data
4. Keluar

Penjelasan tiap menu:
- Menu `1` menampilkan seluruh data mahasiswa dalam bentuk tabel.
- Menu `2` membuka fitur edit data mahasiswa.
- Menu `3` menampilkan rekap data dalam bentuk tabel.
- Menu `4` menghentikan program.

## 10. Bagian Eksekusi Program

```python
if __name__ == "__main__":
    main()
```

Bagian ini berfungsi untuk menjalankan fungsi `main()` saat file Python dieksekusi langsung. Dengan cara ini, program akan langsung menampilkan menu utama ketika dijalankan.

## Ringkasan Fitur yang Ditambahkan

- Menampilkan data mahasiswa dalam tabel yang rapi
- Menentukan status mahasiswa secara otomatis berdasarkan kehadiran dan tugas
- Menambahkan fitur edit data yang lebih fleksibel
- Menampilkan preview hasil edit sebelum kembali ke menu
- Menampilkan rekap data dalam bentuk tabel
- Memisahkan menu rekap dan menu keluar agar lebih jelas bagi user
