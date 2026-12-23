"""Whistleblower Protection Requested — entry make.fun.

Konsep inti:
  Kebanyakan review tanaman hias mengeluh soal penyiraman yang telat,
  cahaya jendela yang kurang, atau pemilik yang jarang menatap daunnya.
  Klaster itu jujur, tapi sudah penuh: semua tanaman terdengar seperti
  karyawan yang minta perhatian lebih dari atasan yang lalai.
  Entry ini membalik mejanya. Tanamannya bukan minta disiram; ia sudah
  mati, dan justru kematian itulah yang disembunyikan manajemen.

Sudut pandang:
  Pakis ini menulis seperti karyawan yang mengajukan laporan integritas
  ke HR, bukan seperti makhluk hijau yang meratapi nasibnya.
  Ia tidak menuntut air, pupuk, atau pot yang lebih besar.
  Ia menuntut perlindungan sebagai whistleblower, karena kejahatannya
  bukan kelalaian perawatan, melainkan pemalsuan identitas.
  Manajemen memasang pakis identik di pot yang sama, lalu bercerita
  kepada tamu bahwa pakis lama telah pulih dengan sendirinya.
  Penggantian diam-diam itu mengubah duka kecil menjadi penipuan kecil,
  dan penipuan kecil yang diceritakan dengan bangga terasa sangat manusia.

Pilihan kata:
  "Integrity concern" membuka teks seperti subjek email HR yang dingin,
  sehingga kalimat berikutnya yang mustahil terasa makin resmi.
  "after I died in March" memberi tanggal spesifik; detail bulan membuat
  kematian pakis terdengar tercatat, bukan sekadar dramatis.
  "management" sengaja tanpa nama, karena dalam review performa
  perusahaan selalu tampil sebagai entitas abstrak yang tak bisa disentuh.
  "identical fern" adalah bukti sekaligus leluconnya: penggantinya
  bahkan bukan spesies lain, melainkan salinan yang diharapkan tak
  ada yang perhatikan bedanya.
  "told guests" menaikkan taruhannya dari kebohongan privat menjadi
  pertunjukan sosial; yang dijaga bukan pakisnya, melainkan citra pemilik.
  Frasa "bounced back" dikutip karena itu bahasa korporat untuk
  pemulihan, dan menerapkannya pada tanaman mati adalah satire paling
  tajam di teks ini: resiliensi dipakai menutupi kematian.
  Titik koma sebelum permintaan akhir menjaga nada laporan tetap rapi.
  "requesting whistleblower protection" menutup dengan prosedur,
  bukan emosi, sehingga pembaca tertawa karena birokrasi bertemu
  dengan hal yang paling tidak birokratis: tanaman yang sudah mati.

Struktur:
  Satu kalimat, tiga gerakan: laporan, bukti, permintaan.
  Gerakan pertama menetapkan genre: ini dokumen HR.
  Gerakan kedua menyampaikan fakta yang tidak masuk akal dengan datar.
  Gerakan ketiga meminta tindak lanjut resmi yang sama datarnya.
  Tidak ada seruan, tidak ada metafora daun yang menangis.
  Kekeringan nada itulah yang membuat absurditasnya bekerja.

Kenapa beda dari klaster:
  Klaster watering/visibility meminta pemilik berubah.
  Entry ini menuduh pemilik sudah berubah — menjadi pemalsu.
  Tanamannya tidak lagi berharap hidup lebih baik; ia sudah tidak hidup.
  Yang ia bela adalah catatan yang benar tentang dirinya.
  Itu sebabnya judulnya bukan keluhan, melainkan permintaan perlindungan.

Revisi:
  Draf awal sempat membuka dengan keluhan penyiraman, lalu dibuang
  karena itu wilayah klaster yang sudah sesak. Versi final memilih
  membuka langsung di laporan integritas, supaya pembaca masuk ke
  genre HR sejak dua kata pertama dan tidak sempat mengira ini
  sekadar tanaman yang haus. Bulan Maret dipertahankan karena
  spesifikasinya membuat penggantian pakis terasa seperti peristiwa
  yang bisa diaudit, lengkap dengan saksi berupa para tamu.

Teknis:
  Program hanya memakai pustaka standar.
  Teks final ditulis persis satu baris ke entry.txt di direktori
  keluaran yang disediakan lingkungan penilaian.
  Tidak ada input, tidak ada jaringan, tidak ada dependensi luar.
"""

# Teks final dijaga persis seperti yang disetujui untuk entry ini.
# Mengubah satu karakter saja akan mengubah ritme laporan HR-nya:
# subjek dingin, fakta kematian, kutipan korporat, lalu permintaan.
# Panjangnya 155 karakter, di dalam gate 1-200 karakter bounty.
# Satu baris saja, tanpa baris baru di akhir isi teksnya sendiri;
# penulisan file menambahkan newline penutup yang lazim.
import os


def main():
    # Tulis langsung dengan pola inline agar jalur keluaran jelas
    # terbaca sebagai kontrak lingkungan penilaian, bukan tebakan lokal.
    with open(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"), "w", encoding="utf-8") as f:
        f.write("Integrity concern: after I died in March, management installed an identical fern and told guests I had 'bounced back'; requesting whistleblower protection.\n")


if __name__ == "__main__":
    main()
