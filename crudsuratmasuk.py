# crudsuratmasuk.py
import mysql.connector

class crudsuratmasuk:
    def __init__(self):
        self.koneksi = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="dbvisual13_2310010558"
        )

    # SIMPAN
    def simpanSuratMasuk(self, agenda, nosurat, tgl, asal):
        cur = self.koneksi.cursor()
        sql = """
            INSERT INTO surat_masuk
            (id_surat_masuk, no_surat_asal, tgl_masuk, asal_surat)
            VALUES (%s, %s, %s, %s)
        """
        cur.execute(sql, (agenda, nosurat, tgl, asal))
        self.koneksi.commit()
        cur.close()

    # UBAH
    def ubahSuratMasuk(self, agenda, nosurat, tgl, asal):
        cur = self.koneksi.cursor()
        sql = """
            UPDATE surat_masuk
            SET no_surat_asal=%s, tgl_masuk=%s, asal_surat=%s
            WHERE id_surat_masuk=%s
        """
        cur.execute(sql, (nosurat, tgl, asal, agenda))
        self.koneksi.commit()
        cur.close()

    # HAPUS
    def hapusSuratMasuk(self, agenda):
        cur = self.koneksi.cursor()
        sql = "DELETE FROM surat_masuk WHERE id_surat_masuk=%s"
        cur.execute(sql, (agenda,))
        self.koneksi.commit()
        cur.close()

    # TAMPIL
    def tampilSuratMasuk(self):
        cur = self.koneksi.cursor()
        sql = """
            SELECT id_surat_masuk, no_surat_asal, tgl_masuk, asal_surat
            FROM surat_masuk
        """
        cur.execute(sql)
        data = cur.fetchall()
        cur.close()
        return data
