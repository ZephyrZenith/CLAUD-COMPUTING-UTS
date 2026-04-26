import os
import requests
from dotenv import load_dotenv

# Memuat variabel environment dari file .env (Sesuai Tahap 5 Laporan)
load_dotenv()

# Mengambil variabel dari .env
ENV_MODE = os.getenv("ENV_MODE", "development")
API_KEY = os.getenv("GOOGLE_BOOKS_API_KEY")

def search_google_books(query):
    print(f"\n--- Menjalankan di mode: {ENV_MODE.upper()} ---")
    print(f"Mensimulasikan pencarian literatur untuk: '{query}'...\n")

    # URL endpoint Google Books API
    url = f"https://www.googleapis.com/books/v1/volumes?q={query}"
    
    # Menambahkan API Key jika ada di file .env
    if API_KEY:
        url += f"&key={API_KEY}"

    try:
        # Memanggil REST API Eksternal (Sesuai Target UTS Poin 1)
        response = requests.get(url)
        response.raise_for_status() # Cek jika ada error HTTP
        data = response.json()

        # Menampilkan output CLI yang rapi seperti contoh laporan (Tahap 6)
        if "items" in data:
            print(f"{'Judul Buku':<40} | {'Penulis':<30} | {'Tahun'}")
            print("-" * 85)
            
            # Ambil 5 buku teratas
            for item in data["items"][:5]: 
                info = item.get("volumeInfo", {})
                
                # Memotong teks jika terlalu panjang agar tabel tetap rapi
                judul = info.get("title", "Tidak ada judul")
                judul = judul[:37] + "..." if len(judul) > 37 else judul
                
                penulis_list = info.get("authors", ["Tidak diketahui"])
                penulis = ", ".join(penulis_list)
                penulis = penulis[:27] + "..." if len(penulis) > 27 else penulis
                
                tahun = str(info.get("publishedDate", "N/A"))[:4]

                print(f"{judul:<40} | {penulis:<30} | {tahun}")
            
            print("-" * 85)
            print("Berhasil mengambil data dari REST API Google Books.\n")
        else:
            print("Tidak ada buku yang ditemukan untuk kata kunci tersebut.")

    except requests.exceptions.RequestException as e:
        print(f"Terjadi kesalahan jaringan atau API: {e}")

if __name__ == "__main__":
    print("=== Aplikasi Edutrack / Simulasi Pencarian Buku ===")
    keyword = input("Masukkan kata kunci pencarian (misal: machine learning): ")
    search_google_books(keyword)