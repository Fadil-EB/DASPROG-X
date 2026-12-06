import datetime
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "kunci_rahasia_pengadaan"

# Tuple supplier (data tetap)
SUPPLIER = ("PT Maju Jaya", "CV Sumber Makmur", "UD Berkah Abadi")

# List barang: [nama, harga, stok]
barang = [
    ["Kertas A4", 50000, 5],
    ["Tinta Printer", 120000, 2],
    ["Pulpen", 3000, 50],
]

riwayat = []
STOK_MINIMUM = 10


def hitung_total(harga, jumlah):
    subtotal = harga * jumlah
    diskon = 0.1 * subtotal if subtotal > 1000000 else 0
    return subtotal - diskon


@app.route("/")
def index():
    # Cek barang yang stoknya menipis (< STOK_MINIMUM)
    stok_menipis = [b for b in barang if b[2] < STOK_MINIMUM]
    
    return render_template(
        "index.html",
        barang=barang,
        supplier=SUPPLIER,
        riwayat=riwayat,
        stok_menipis=stok_menipis,
        stok_minimum=STOK_MINIMUM
    )


@app.route("/tambah-barang", methods=["POST"])
def tambah_barang():
    try:
        nama = request.form.get("nama", "").strip().title()
        harga = int(request.form.get("harga", 0))
        stok = int(request.form.get("stok", 0))

        if not nama or harga <= 0 or stok < 0:
            flash("Input tidak valid! Pastikan nama, harga, dan stok benar.", "error")
        else:
            barang.append([nama, harga, stok])
            flash(f"Barang '{nama}' berhasil ditambahkan.", "success")
    except ValueError:
        flash("Input harus berupa angka!", "error")

    return redirect(url_for("index"))


@app.route("/buat-pengadaan", methods=["POST"])
def buat_pengadaan():
    try:
        pilih = int(request.form.get("pilih_barang", -1))
        jumlah = int(request.form.get("jumlah", 0))
        pilih_sup = int(request.form.get("pilih_supplier", -1))

        if pilih < 0 or pilih >= len(barang) or jumlah <= 0 or pilih_sup < 0 or pilih_sup >= len(SUPPLIER):
            flash("Input pengadaan tidak valid!", "error")
        else:
            sup = SUPPLIER[pilih_sup]
            total = hitung_total(barang[pilih][1], jumlah)
            barang[pilih][2] += jumlah
            tanggal = datetime.date.today().strftime("%Y-%m-%d")
            
            # Simpan ke riwayat: (tanggal, nama_barang, jumlah, supplier, total)
            riwayat.append((tanggal, barang[pilih][0], jumlah, sup, total))
            flash(f"Pengadaan berhasil. Total: Rp{total:,.0f}", "success")
    except (ValueError, IndexError):
        flash("Input tidak valid!", "error")

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)