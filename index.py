import datetime

from flask import Flask, redirect, render_template, request

from http.server import BaseHTTPRequestHandler
import json

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        hasil = {
            "pesan": "Python berhasil dijalankan!",
            "status": "berhasil"
        }

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(hasil).encode())

SUPPLIER = ()
barang = []
riwayat = []
STOK_MINIMUM = 5


app = Flask(
    __name__,
    template_folder="H",
    static_folder="C",
    static_url_path="/static",
)


def tampil_barang():
    print("\nNo | Nama Barang | Harga | Stok")
    for i, b in enumerate(barang, start=1):
        print(f"{i}. {b[0]} | Rp{b[1]:,} | {b[2]}")


def tambah_barang():
    try:
        nama = input("Nama barang: ").title()
        harga = int(input("Harga: "))
        stok = int(input("Stok: "))
        barang.append([nama, harga, stok])
        print("Barang berhasil ditambahkan.")
    except ValueError:
        print("Input harus berupa angka!")


def cek_stok_menipis():
    print("\nBarang yang perlu diadakan:")
    for b in barang:
        if b[2] < STOK_MINIMUM:
            print(f"- {b[0]} (sisa {b[2]})")


def hitung_total(harga, jumlah):
    subtotal = harga * jumlah
    diskon = 0.1 * subtotal if subtotal > 1000000 else 0
    return subtotal - diskon


def buat_pengadaan():
    tampil_barang()
    try:
        pilih = int(input("Pilih nomor barang: ")) - 1
        jumlah = int(input("Jumlah dibeli: "))
        print("Supplier:")
        for i, s in enumerate(SUPPLIER, start=1):
            print(f"{i}. {s}")
        sup = SUPPLIER[int(input("Pilih supplier: ")) - 1]

        total = hitung_total(barang[pilih][1], jumlah)
        barang[pilih][2] += jumlah
        tanggal = datetime.date.today()
        riwayat.append((tanggal, barang[pilih][0], jumlah, sup, total))
        print(f"Pengadaan berhasil. Total: Rp{total:,.0f}")
    except (ValueError, IndexError):
        print("Input tidak valid!")


def tampil_riwayat():
    if not riwayat:
        print("Belum ada riwayat.")
    for r in riwayat:
        print(f"{r[0]} | {r[1]} | {r[2]} unit | {r[3]} | Rp{r[4]:,.0f}")


@app.route("/")
def index():
    stok_menipis = [item for item in barang if item[2] < STOK_MINIMUM]
    return render_template(
        "h1",
        daftar_barang=barang,
        daftar_riwayat=riwayat,
        daftar_supplier=SUPPLIER,
        stok_menipis=stok_menipis,
        stok_minimum=STOK_MINIMUM,
    )


@app.route("/tambah_barang", methods=["POST"])
def tambah_barang_web():
    try:
        nama = request.form["nama"].strip().title()
        harga = int(request.form["harga"])
        stok = int(request.form["stok"])
        if nama and harga >= 0 and stok >= 0:
            barang.append([nama, harga, stok])
    except (KeyError, ValueError):
        pass
    return redirect("/")


@app.route("/buat_pengadaan", methods=["POST"])
def buat_pengadaan_web():
    try:
        index_barang = int(request.form["index_barang"])
        jumlah = int(request.form["jumlah"])
        supplier = request.form["supplier"]

        if index_barang not in range(len(barang)):
            return redirect("/")
        if jumlah < 1 or supplier not in SUPPLIER:
            return redirect("/")

        item = barang[index_barang]
        total = hitung_total(item[1], jumlah)
        item[2] += jumlah
        riwayat.append(
            (
                datetime.date.today(),
                item[0],
                jumlah,
                supplier,
                total,
            )
        )
    except (KeyError, ValueError):
        pass
    return redirect("/")


def jalankan_terminal():
    jumlah = int(input("Berapa banyak barang yang ingin ditambahkan? "))
    for _ in range(jumlah):
        barang.append([
            input("Masukkan nama barang: ").title(),
            int(input("Masukkan harga barang: ")),
            int(input("Masukkan stok barang: ")),
        ])

    while True:
        print("\n=== SISTEM PENGADAAN BARANG ===")
        print("1. Lihat Barang\n2. Tambah Barang\n3. Cek Stok Menipis")
        print("4. Buat Pengadaan\n5. Riwayat\n6. Keluar")
        menu = input("Pilih menu: ")

        if menu == "1":
            tampil_barang()
        elif menu == "2":
            tambah_barang()
        elif menu == "3":
            cek_stok_menipis()
        elif menu == "4":
            buat_pengadaan()
        elif menu == "5":
            tampil_riwayat()
        elif menu == "6":
            print("Terima kasih!")
            break
        else:
            print("Menu tidak tersedia.")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
