# Sistem Pakar Rekomendasi Bahasa Pemrograman

Sistem pakar sederhana yang dibangun dengan Python untuk merekomendasikan bahasa pemrograman berdasarkan kebutuhan proyek dan preferensi Anda melalui decision tree interaktif.

## 🎯 Gambaran Umum

Sistem pakar ini menggunakan binary decision tree untuk memandu pengguna melalui serangkaian pertanyaan tentang kebutuhan pengembangan mereka dan merekomendasikan bahasa pemrograman yang paling sesuai. Sistem ini mencakup skenario backend development, mobile development, dan web frontend development.

## 🚀 Fitur

- **Interactive Decision Tree**: Navigasi melalui pertanyaan dengan jawaban ya/tidak yang sederhana
- **Cakupan Komprehensif**: Rekomendasi untuk berbagai skenario pengembangan:
  - Backend development (Python, Java, PHP, C#, dll.)
  - Mobile development (Swift, Kotlin, Flutter, React Native, dll.)  
  - Frontend web development (Vue.js, Angular, React)
- **Antarmuka CLI Sederhana**: Command-line interface yang mudah digunakan
- **Desain Modular**: Pemisahan yang bersih antara struktur tree dan logika utama

## 📋 Bahasa & Teknologi yang Didukung

Sistem ini dapat merekomendasikan bahasa pemrograman dan framework berikut:

### Backend Technologies
- **Python** - Untuk analisis data dan pengembangan backend umum
- **Java** - Aplikasi enterprise dengan dukungan komunitas besar
- **PHP** - Web development dan server-side scripting
- **C#** - Pengembangan ekosistem Microsoft
- **Node.js** - JavaScript runtime untuk backend
- **Golang** - Modern systems programming
- **C** - Low-level system programming
- **C++** - Aplikasi yang membutuhkan performa tinggi
- **Rust** - Memory-safe systems programming

### Mobile Development
- **Swift** - Native iOS development
- **Kotlin + Jetpack Compose** - Modern Android development
- **Java + XML** - Traditional Android development
- **Flutter** - Cross-platform native apps
- **Ionic** - Hybrid mobile applications

### Frontend Web Development
- **Vue.js** - Framework progresif dan mudah dipelajari
- **Angular** - Aplikasi web enterprise dengan strict typing
- **React** - Component-based UI development

## 🛠️ Instalasi & Setup

### Prasyarat
- Python 3.x terinstal di sistem Anda

### Instalasi
1. Clone atau download repository ini:
   ```bash
   git clone <repository-url>
   cd expert_system
   ```

2. Tidak memerlukan dependensi tambahan - hanya menggunakan Python standard library!

## 💻 Penggunaan

Jalankan sistem pakar dengan mengeksekusi script utama:

```bash
python Main.py
```

Sistem akan memandu Anda melalui serangkaian pertanyaan. Cukup jawab dengan:
- `y` untuk "Ya"
- `n` untuk "Tidak"

### Contoh Sesi
```
Apakah ingin ke backend?
Jawab (y/n): y
Apakah low latency?
Jawab (y/n): n
Apakah termasuk interpreter?
Jawab (y/n): y
Apakah untuk kebutuhan Analysis Data?
Jawab (y/n): y
Bahasa yang direkomendasikan: Python
```

## 🏗️ Struktur Proyek

```
expert_system/
├── Main.py          # Entry point dan logika eksekusi utama
├── Tree.py          # Implementasi decision tree dengan class Node dan Tree
└── README.md        # Dokumentasi proyek
```

## 🔧 Cara Kerja

### Logika Decision Tree
Sistem pakar menggunakan binary decision tree dimana:
- Setiap **Node** merepresentasikan baik pertanyaan atau rekomendasi akhir
- **Internal nodes** berisi pertanyaan dengan cabang "ya" dan "tidak"
- **Leaf nodes** berisi rekomendasi bahasa pemrograman final

### Faktor Keputusan Utama
Sistem mempertimbangkan berbagai faktor saat membuat rekomendasi:
- **Target pengembangan**: Backend vs. Frontend vs. Mobile
- **Kebutuhan performa**: Kebutuhan low latency
- **Tipe bahasa**: Compiled vs. Interpreted
- **Dukungan platform**: Cross-platform vs. Native
- **Kurva pembelajaran**: Kemudahan belajar
- **Dukungan komunitas**: Ukuran komunitas developer
- **Fitur modern**: Adopsi teknologi terbaru

## 🎨 Kustomisasi

Anda dapat dengan mudah memodifikasi decision tree dengan mengedit file `Tree.py`:

1. **Tambah bahasa baru**: Buat leaf node baru dengan kesimpulan berbeda
2. **Modifikasi pertanyaan**: Ubah kriteria keputusan di internal nodes
3. **Restruktur logika**: Reorganisasi struktur tree untuk mengubah alur keputusan

### Contoh: Menambah Bahasa Baru
```python
# Tambah node rekomendasi baru
new_language_node = Node(kesimpulan="Bahasa Baru")

# Integrasikan ke dalam struktur tree yang ada
existing_node = Node(
    pertanyaan="Pertanyaan kustom Anda?", 
    yaNode=new_language_node, 
    tidakNode=existing_branch
)
```

## 🤝 Kontribusi

Jangan ragu untuk berkontribusi pada proyek ini dengan:
- Menambah bahasa pemrograman dan framework baru
- Meningkatkan logika keputusan
- Meningkatkan antarmuka pengguna
- Menambah kriteria rekomendasi yang lebih canggih

## 📝 Lisensi

Proyek ini bersifat open source dan tersedia di bawah [MIT License](LICENSE).

## 🔮 Peningkatan Masa Depan

Perbaikan potensial untuk versi mendatang:
- **GUI Interface**: Web-based atau desktop GUI
- **Weighted Scoring**: Algoritma rekomendasi yang lebih canggih
- **Learning Mechanism**: Sistem yang meningkat berdasarkan feedback pengguna
- **Penjelasan Detail**: Alasan di balik setiap rekomendasi
- **Multiple Recommendations**: 3 saran teratas dengan pro dan kontra
- **Integrasi dengan Sumber Belajar**: Link ke tutorial dan dokumentasi

---

*Selamat coding! 🚀*
*Christian Chandra - 06.2024.1.07763*