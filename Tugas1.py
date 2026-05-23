# Data mahasiswa: [Nama, Kehadiran, Tugas]
data_mahasiswa = [
    ["Andi", "Tinggi", "Lengkap"],
    ["Budi", "Rendah", "Tidak Lengkap"],
    ["Citra", "Tinggi", "Tidak Lengkap"],
    ["Deni", "Rendah", "Lengkap"],
    ["Eka", "Tinggi", "Lengkap"],
]


def klasifikasi(kehadiran, tugas):
    """Menentukan status dan keterangan berdasarkan aturan keputusan."""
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


def pilih_opsi(prompt, pilihan_valid=None, default=None):
    while True:
        jawaban = input(prompt).strip()
        if not jawaban and default is not None:
            return default
        if pilihan_valid is None or jawaban in pilihan_valid:
            return jawaban
        print("Pilihan tidak valid. Silakan coba lagi.")


def input_dengan_default(prompt, default, pilihan_valid=None):
    pilihan = f" [{default}]" if default else ""
    while True:
        jawaban = input(f"{prompt}{pilihan}: ").strip()
        if not jawaban:
            return default
        if pilihan_valid is None or jawaban in pilihan_valid:
            return jawaban
        print(f"Input harus salah satu dari: {', '.join(pilihan_valid)}")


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


if __name__ == "__main__":
    main()
