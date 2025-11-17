# crudsuratkeluar.py
import mysql.connector

class crudsuratkeluar:
    def __init__(self):
        self.koneksi = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="dbvisual13_2310010558"
        )

    # =====================================================
    # SIMPAN DATA
    # =====================================================
    def simpanSuratKeluar(self, no_kantor, tanggal, tujuan):
        cur = self.koneksi.cursor()
        sql = """
            INSERT INTO surat_keluar (no_surat_kantor, tgl_keluar, tujuan_surat)
            VALUES (%s, %s, %s)
        """
        cur.execute(sql, (no_kantor, tanggal, tujuan))
        self.koneksi.commit()
        cur.close()

    # =====================================================
    # UBAH DATA
    # =====================================================
    def ubahSuratKeluar(self, no_kantor, tanggal, tujuan):
        cur = self.koneksi.cursor()
        sql = """
            UPDATE surat_keluar
            SET tgl_keluar=%s, tujuan_surat=%s
            WHERE no_surat_kantor=%s
        """
        cur.execute(sql, (tanggal, tujuan, no_kantor))
        self.koneksi.commit()
        cur.close()

    # =====================================================
    # HAPUS DATA
    # =====================================================
    def hapusSuratKeluar(self, no_kantor):
        cur = self.koneksi.cursor()
        sql = "DELETE FROM surat_keluar WHERE no_surat_kantor=%s"
        cur.execute(sql, (no_kantor,))
        self.koneksi.commit()
        cur.close()

    # =====================================================
    # AMBIL SEMUA DATA
    # =====================================================
    def tampilSuratKeluar(self):
        cur = self.koneksi.cursor()
        sql = """
            SELECT no_surat_kantor, tgl_keluar, tujuan_surat
            FROM surat_keluar
        """
        cur.execute(sql)
        data = cur.fetchall()
        cur.close()
        return data
