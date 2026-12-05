<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Sistem Pengadaan Barang</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='dasprog.css') }}">
</head>
<body>
    <header>
        <h1>📦 Sistem Pengadaan Barang</h1>
    </header>

    <div class="container">
        {% if stok_menipis %}
        <div class="alert-warning">
            <strong>⚠️ Perhatian: Stok Menipis!</strong>
            <ul>
                {% for sm in stok_menipis %}
                <li><strong>{{ sm[0] }}</strong> (Sisa stok: {{ sm[2] }})</li>
                {% endfor %}
            </ul>
        </div>
        {% endif %}

        <section class="card">
            <h2>Daftar Stok Barang</h2>
            <table>
                <thead>
                    <tr>
                        <th>No</th>
                        <th>Nama Barang</th>
                        <th>Harga Satuan</th>
                        <th>Stok</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
                    {% for b in daftar_barang %}
                    <tr>
                        <td>{{ loop.index }}</td>
                        <td>{{ b[0] }}</td>
                        <td>Rp{{ "{:,.0f}".format(b[1]) }}</td>
                        <td>{{ b[2] }}</td>
                        <td>
                            {% if b[2] < stok_minimum %}
                            <span class="badge badge-danger">Perlu Diadakan</span>
                            {% else %}
                            <span class="badge badge-success">Aman</span>
                            {% endif %}
                        </td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        <div class="grid-2">
            <section class="card">
                <h2>Tambah Barang Baru</h2>
                <form action="/tambah_barang" method="POST">
                    <div class="form-group">
                        <label>Nama Barang:</label>
                        <input type="text" name="nama" required placeholder="Contoh: Penggaris">
                    </div>
                    <div class="form-group">
                        <label>Harga Satuan (Rp):</label>
                        <input type="number" name="harga" required min="0" placeholder="Contoh: 5000">
                    </div>
                    <div class="form-group">
                        <label>Stok Awal:</label>
                        <input type="number" name="stok" required min="0" placeholder="Contoh: 20">
                    </div>
                    <button type="submit" class="btn btn-primary">Tambah Barang</button>
                </form>
            </section>

            <section class="card">
                <h2>Form Pengadaan Barang</h2>
                <form action="/buat_pengadaan" method="POST">
                    <div class="form-group">
                        <label>Pilih Barang:</label>
                        <select name="index_barang" required>
                            {% for b in daftar_barang %}
                            <option value="{{ loop.index0 }}">{{ b[0] }} (Stok saat ini: {{ b[2] }})</option>
                            {% endfor %}
                        </select>
                    </div>
                    <div class="form-group">
                        <label>Jumlah yang Dibeli:</label>
                        <input type="number" name="jumlah" min="1" required placeholder="Minimal 1">
                    </div>
                    <div class="form-group">
                        <label>Pilih Supplier:</label>
                        <select name="supplier" required>
                            {% for s in daftar_supplier %}
                            <option value="{{ s }}">{{ s }}</option>
                            {% endfor %}
                        </select>
                    </div>
                    <button type="submit" class="btn btn-success">Proses Pengadaan</button>
                </form>
            </section>
        </div>

        <section class="card">
            <h2>Riwayat Pengadaan</h2>
            {% if not daftar_riwayat %}
            <p><em>Belum ada transaksi pengadaan yang dilakukan.</em></p>
            {% else %}
            <table>
                <thead>
                    <tr>
                        <th>Tanggal</th>
                        <th>Nama Barang</th>
                        <th>Jumlah</th>
                        <th>Supplier</th>
                        <th>Total Bayar</th>
                    </tr>
                </thead>
                <tbody>
                    {% for r in daftar_riwayat %}
                    <tr>
                        <td>{{ r[0] }}</td>
                        <td>{{ r[1] }}</td>
                        <td>{{ r[2] }} unit</td>
                        <td>{{ r[3] }}</td>
                        <td><strong>Rp{{ "{:,.0f}".format(r[4]) }}</strong></td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
            {% endif %}
        </section>
    </div>
</body>
</html>
