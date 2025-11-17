# cruddisposisi.py
import mysql.connector

class cruddisposisi:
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
    def simpanDisposisi(self, surat_masuk_id, instruksi, tujuan_id, batas_waktu):
        cur = self.koneksi.cursor()
        sql = """
            INSERT INTO disposisi (surat_masuk_id, instruksi, tujuan_id, batas_waktu)
            VALUES (%s, %s, %s, %s)
        """
        cur.execute(sql, (surat_masuk_id, instruksi, tujuan_id, batas_waktu))
        self.koneksi.commit()
        cur.close()

    # =====================================================
    # UBAH DATA
    # =====================================================
    def ubahDisposisi(self, id_disposisi, surat_masuk_id, instruksi, tujuan_id, batas_waktu):
        cur = self.koneksi.cursor()
        sql = """
            UPDATE disposisi
            SET surat_masuk_id=%s, instruksi=%s, tujuan_id=%s, batas_waktu=%s
            WHERE id_disposisi=%s
        """
        cur.execute(sql, (surat_masuk_id, instruksi, tujuan_id, batas_waktu, id_disposisi))
        self.koneksi.commit()
        cur.close()

    # =====================================================
    # HAPUS DATA
    # =====================================================
    def hapusDisposisi(self, id_disposisi):
        cur = self.koneksi.cursor()
        sql = "DELETE FROM disposisi WHERE id_disposisi=%s"
        cur.execute(sql, (id_disposisi,))
        self.koneksi.commit()
        cur.close()

    # =====================================================
    # TAMPILKAN SEMUA DATA
    # =====================================================
    def tampilDisposisi(self):
        cur = self.koneksi.cursor()
        sql = """
            SELECT id_disposisi, surat_masuk_id, instruksi, tujuan_id, batas_waktu, tgl_disposisi
            FROM disposisi
        """
        cur.execute(sql)
        data = cur.fetchall()
        cur.close()
        return data
