# crudpegawai.py
import mysql.connector

class crudpegawai:
    def __init__(self):
        self.koneksi = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="dbvisual13_2310010558"
        )

    def simpanPegawai(self, idp, nama, jbt):
        cur = self.koneksi.cursor()
        sql = "INSERT INTO pengguna (id_pegawai, nama_lengkap, jabatan) VALUES (%s, %s, %s)"
        cur.execute(sql, (idp, nama, jbt))
        self.koneksi.commit()
        cur.close()

    def ubahPegawai(self, idp, nama, jbt):
        cur = self.koneksi.cursor()
        sql = "UPDATE pengguna SET nama_lengkap=%s, jabatan=%s WHERE id_pegawai=%s"
        cur.execute(sql, (nama, jbt, idp))
        self.koneksi.commit()
        cur.close()

    def hapusPegawai(self, idp):
        cur = self.koneksi.cursor()
        sql = "DELETE FROM pengguna WHERE id_pegawai=%s"
        cur.execute(sql, (idp,))
        self.koneksi.commit()
        cur.close()

    def tampilPegawai(self):
        cur = self.koneksi.cursor()
        cur.execute("SELECT * FROM pengguna")
        data = cur.fetchall()
        cur.close()
        return data
