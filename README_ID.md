Shadow Sorter (Automated Download Manager)

​Shadow Sorter adalah sistem automasi berbasis Python yang dirancang untuk memantau folder /Download pada perangkat Android (melalui Termux) secara real-time. Sistem ini secara otomatis mengkategorikan dan memindahkan file yang baru diunduh ke folder tujuan berdasarkan ekstensinya, memastikan penyimpanan tetap rapi dan terorganisir.  

​🛠️ Fitur Utama

​Real-time Monitoring: 
Menggunakan library watchdog untuk mendeteksi file baru secara instan.

​Initial Manual Scan: 
Melakukan penyisiran file yang sudah ada di folder Download saat aplikasi pertama kali dijalankan.

​Anti-Corrupt Logic: 
Menunggu hingga proses penulisan file (download) benar-benar selesai sebelum memindahkan file.

​Smart Categorization: 
Mendukung berbagai kategori (Images, Videos, 3D Models, Scripts, dll.).

​Auto-Unique Naming: 
Jika ada file dengan nama yang sama di folder tujuan, sistem akan memberikan penomoran otomatis agar tidak terjadi overwrite.

​24/7 Keep-Alive: 
Script Bash untuk memastikan Python sorter tetap berjalan meskipun di-kill oleh sistem Android.

​Auto-Cleanup Log: 
Membatasi ukuran file log maksimal 500 KB agar tidak membebani penyimpanan.

struktur proyek

sorter.py 
Titik masuk utama (entry point). Menjalankan scan manual dan memulai Observer.

handler.py 
Berisi logika inti pemindahan file dan penanganan event dari sistem file.

config.py 
Tempat konfigurasi folder utama, kategori file, dan daftar ekstensi yang diabaikan.

utils.py 
Fungsi pembantu untuk validasi file, penentuan kategori, dan pengecekan duplikasi.

logger.py 
Mengelola pencatatan aktivitas sistem ke dalam log.txt dengan fitur rotasi log.

keep_alive.sh 
Script shell untuk memantau agar sorter.py selalu aktif setiap menit.

⚙️ Konfigurasi (config.py)
​Kamu bisa menambah kategori atau ekstensi baru pada variabel FILE_TYPES:  

FILE_TYPES = {
    "images": [".jpg", ".png", ".jpeg", ...],
    "3d_models": [".obj", ".gltf", ".glb", ...], # Sangat berguna untuk aset Prisma 3D
    "scripts": [".py", ".js", ".json", ...]      # Untuk project game development kamu
}

IGNORE_EXTENSIONS: Daftar file sementara browser (seperti .crdownload) yang tidak akan disentuh oleh sistem hingga download selesai.  

​🚀 Instalasi & Penggunaan di Termux

​1. Persiapan Lingkungan
​Pastikan Python dan library yang dibutuhkan sudah terinstal:

pkg install python
pkg install termux-api
pip install watchdog

2. Berikan Izin Penyimpanan
​Jalankan perintah ini agar Termux bisa mengakses folder Download:

termux-setup-storage

3. Cara Menjalankan
​Gunakan keep_alive.sh agar sistem tetap berjalan di latar belakang:

bash keep_alive.sh

🔒 Setup Auto-Start (Termux:Boot)

​Agar sistem berjalan otomatis saat HP dinyalakan (setelah reboot):

1.Instal aplikasi Termux:Boot dari F-Droid.
2.Buat folder boot: mkdir -p ~/.termux/boot.
3.Buat file script startup: nano ~/.termux/boot/start-sorter.sh
4.Isi dengan kode berikut:

#!/data/data/com.termux/files/usr/bin/sh
termux-wake-lock
cd /path/ke/folder/project/kamu
bash keep_alive.sh &

5.Berikan izin eksekusi: chmod +x ~/.termux/boot/start-sorter.sh

📝 Catatan Penting

​Wake Lock: Selalu pastikan termux-wake-lock aktif agar CPU tidak masuk ke mode tidur.

​Log Monitoring: Jika terjadi kendala, cek file log.txt untuk melihat detail kegagalan pemindahan.

​Memory Limit: Sistem secara otomatis me-reset riwayat pemrosesan setelah 500 file untuk menjaga penggunaan RAM tetap rendah.