"""Semua isi website. Ubah di sini, halaman ikut berubah."""

TITLES = {'cover': 'Cover Portofolio',
 'kartun': 'Ilustrasi Alif',
 'foto': 'Alif Dwi',
 'videosmile': 'Editing Tools',
 'aiorb': 'AI Visual',
 'otel': 'AOtelligent Brand',
 'blur1': 'Motion Blur I',
 'istifarin': 'Istifarin',
 'blur2': 'Motion Blur II',
 'mata': 'Close Up',
 'wisuda': 'Happy Graduation',
 'bingkai': 'Bingkai Wisuda',
 'calon': 'Calon Ketua Ponpes',
 'haflah': 'Haflah Ikhtitam',
 'pelantikan': 'Pelantikan Pengurus',
 'wisudawan': 'Wisudawan Santri',
 'isra': "Isra Mi'raj",
 'halaqah_nara': 'Halaqah Narasumber',
 'h3': 'H-3 Halaqah',
 'halaqah_utama': 'Halaqah Santri Digital',
 'frame': 'Frame Ilustrasi',
 'daulat': 'Daulat Budaya',
 'h1': 'H-1 Road to Pidie',
 'ph': 'Potongan Harga',
 'ig_ph': 'Reels PH',
 'creative': 'Creative Idea',
 'ig_creative': 'Reels Affinity',
 'ngomong': 'Video Podcast',
 'asset': 'Asset Editing',
 'proses': 'Proses Desain',
 'fitur': 'Fitur MondokIn',
 'urusan': 'Urusan Pesantren',
 'cari': 'Cari Pesantren',
 'logo_mondokin': 'Logo MondokIn'}

GROUPS = {'foto': ['wisuda', 'istifarin', 'blur1', 'blur2', 'mata', 'bingkai'],
 'ponpes': ['calon', 'haflah', 'pelantikan', 'wisudawan', 'isra'],
 'halaqah': ['halaqah_utama', 'halaqah_nara', 'h3', 'frame'],
 'budaya': ['daulat', 'h1'],
 'mondok': ['fitur', 'urusan', 'cari', 'logo_mondokin'],
 'konten': ['creative', 'ig_creative', 'ph', 'ig_ph', 'ngomong', 'asset', 'proses'],
 'brand': ['otel', 'cover', 'kartun', 'foto', 'videosmile', 'aiorb']}

INFO = {'foto': ['Fotografi',
          'Editorial portrait sinematik dengan creative motion blur dan tata letak multi-panel. '
          'Canon EOS R full-frame, lensa prime 35/50mm f/1.4–f/1.8. Dibuat atas permintaan '
          'customer.'],
 'ponpes': ['Ponpes UNU Jogja',
            'Social media campaign @ponpesunujogja: pemilihan ketua, haflah, pelantikan, wisuda '
            'santri, dan hari besar Islam.'],
 'halaqah': ['Halaqah Santri Digital 2025',
             'Campaign @duniasantricommunity untuk Halaqah Santri Digital Jawa Timur, 12–13 '
             'Desember 2025, Surabaya.'],
 'budaya': ['Daulat Budaya Nusantara',
            'Materi publikasi Daulat Budaya Nusantara: Titik Dua Jepara dan H-1 Road to Pidie '
            'Aceh.'],
 'mondok': ['MondokIn',
            'Campaign aplikasi pesantren: LMS, manajemen santri, keuangan, donasi, chatbot, dan '
            'peta.'],
 'konten': ['Konten Mindsetcreativee',
            'Reels, poster, dan video edukasi seputar desain dan produk digital.'],
 'brand': ['Identitas & Visual',
           'AOtelligent, ilustrasi, foto profil, dan visual pendukung portofolio.']}

TABS = [['Portofolio<br>Karya',
  'Fotografi, campaign, dan branding.',
  ['mata', 'blur1', 'logo_mondokin', 'wisuda', 'otel', 'fitur', 'calon', 'kartun'],
  ['foto', 'mondok', 'brand']],
 ['Perjalanan<br>Pengabdian',
  'Karya untuk pesantren, santri, dan budaya.',
  ['halaqah_utama', 'calon', 'haflah', 'pelantikan', 'isra', 'h1', 'daulat', 'h3'],
  ['budaya', 'ponpes', 'halaqah']],
 ['Aktivitas<br>& Konten',
  'Reels, video, dan proses kreatif.',
  ['creative', 'asset', 'proses', 'ngomong', 'ph', 'blur2', 'cover', 'istifarin'],
  ['konten', 'foto']]]

VIDEOS = ['https://www.instagram.com/reel/C1HETMBrLOj/?igsh=ZHF5eTB2NmF5aDUy',
 'https://www.instagram.com/s/aGlnaGxpZ2h0OjE4MDc4NzQ0MjQ4NTk1NjE2?story_media_id=3807137188430458600_64990008751&igsh=dzY4OGt6eXU5MTM5']

PROFIL = {
    "nama": "Alif Dwi Nur Rahman",
    "brand": "Mindsetcreativee",
    "peran": ["Developer", "Designer", "Content Creator"],
    "bio": "Bergerak di bidang digital kreatif: konten dan desain untuk branding dan media sosial, "
           "serta video editing untuk promosi, dokumentasi, dan konten edukasi.",
    "email": "alifdwinurrahman@gmail.com",
    "wa": "6281248043775",
}

# level: angka 0-100 untuk panjang bar. SESUAIKAN dengan kemampuanmu.
SKILLS = [
    {"nama": n, "level": 75} for n in
    ["Photoshop", "Canva", "Affinity", "Illustrator", "CapCut", "Alight Motion", "Figma UI/UX"]
] + [{"nama": "Web Dev", "level": 35}]

# DRAF tulisan - periksa sebelum dipublikasikan.
BLOG = [
    {"id": 1, "judul": "Di Balik Motion Blur Perpustakaan",
     "isi": "Proyek portrait editorial dengan creative motion blur dan tata letak multi-panel, "
            "memakai lensa prime berbukaan lebar.", "grup": "foto"},
    {"id": 2, "judul": "Campaign Halaqah Santri Digital 2025",
     "isi": "Rangkaian materi media sosial: poster utama, narasumber, hitung mundur, dan frame ilustrasi.",
     "grup": "halaqah"},
    {"id": 3, "judul": "Mengenalkan Fitur MondokIn",
     "isi": "Visual campaign aplikasi pesantren: LMS, manajemen santri, keuangan, donasi, dan peta.",
     "grup": "mondok"},
]
