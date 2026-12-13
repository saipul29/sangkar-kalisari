import streamlit as st
import pandas as pd
import urllib.parse

# ==========================================
# 1. PENGATURAN DATA & AKUN
# ==========================================
URL_GOOGLE_SHEETS = "https://docs.google.com/spreadsheets/d/1zfnhU__c4Dp7ilUEj7JllPzINqcoyKRDO-_yPBIGeGY/gviz/tq?tqx=out:csv&sheet=Katalog_Kandang&headers=1"
NAMA_APP_APPSHEET = "StokSangkar-332650881"
URL_MAPS = "https://maps.app.goo.gl/qB1UeHSVVyRmWSkb6"

NOMOR_WA_ADMIN_1 = "6281298920886" 
NOMOR_WA_ADMIN_2 = "628121814489"

NAMA_ADMIN_1 = "Udin"
NAMA_ADMIN_2 = "Benk Giarto"

WA_SVG_ICON = '<img src="https://upload.wikimedia.org/wikipedia/commons/6/6b/WhatsApp.svg" width="14" height="14" style="vertical-align: middle; margin-right: 4px;"/>'

# ==========================================
# 2. KONFIGURASI HALAMAN & DESAIN CSS
# ==========================================
st.set_page_config(page_title="Sangkar Kalisari", page_icon="🐦", layout="wide")

st.markdown(f"""
<style>
    /* Sembunyikan header bawaan Streamlit & sesuaikan padding atas */
    header[data-testid="stHeader"] {{ display: none; }}
    .block-container {{
        padding-top: 115px !important;
        padding-left: 12px !important;
        padding-right: 12px !important;
        padding-bottom: 80px !important;
        max-width: 1100px !important;
    }}

    /* Background Motif Karbon */
    .stApp {{
        background-color: #111111;
        background-image: 
            repeating-linear-gradient(45deg, #1a1a1a 25%, transparent 25%, transparent 75%, #1a1a1a 75%, #1a1a1a), 
            repeating-linear-gradient(45deg, #1a1a1a 25%, #111111 25%, #111111 75%, #1a1a1a 75%, #1a1a1a);
        background-position: 0 0, 10px 10px;
        background-size: 20px 20px;
        color: #ffffff;
    }}

    /* Navbar Biru Ebod Jaya */
    .navbar-kalisari {{
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        background: linear-gradient(90deg, #090d54 0%, #141d96 50%, #090d54 100%);
        padding: 8px 16px 45px 16px;
        z-index: 9998;
        box-shadow: 0 3px 10px rgba(0, 0, 0, 0.7);
        border-bottom: 2px solid #2835c9;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
    }}
    .navbar-title {{
        color: #ffffff;
        font-size: 1.2rem;
        font-weight: 900;
        letter-spacing: 1.5px;
        margin: 0;
        text-shadow: 1px 2px 4px rgba(0, 0, 0, 0.6);
    }}
    .navbar-subtitle {{
        color: #d0d7ff;
        font-size: 0.7rem;
        margin: 0 0 4px 0;
    }}

    /* Positioning Search Bar & Selectbox */
    div[data-testid="stTextInput"], div[data-testid="stSelectbox"] {{
        position: fixed !important;
        top: 60px !important;
        z-index: 9999 !important;
        margin: 0 !important;
    }}
    div[data-testid="stTextInput"] {{
        left: max(12px, calc(50% - 225px)) !important;
        width: calc(54% - 10px) !important;
        max-width: 245px !important;
    }}
    div[data-testid="stSelectbox"] {{
        right: max(12px, calc(50% - 225px)) !important;
        width: calc(46% - 10px) !important;
        max-width: 195px !important;
    }}

    /* Hilangkan background bawaan container Streamlit */
    div[data-testid="stTextInput"] > div,
    div[data-testid="stTextInput"] div[data-baseweb="input"] {{
        background-color: transparent !important;
        background: transparent !important;
        border: none !important;
    }}

    /* Input Search Bar & Cursor Kedap-Kedip */
    div[data-testid="stTextInput"] input {{
        background-color: #ffffff !important;
        color: #000000 !important;
        caret-color: #000000 !important;
        border-radius: 6px !important;
        padding: 4px 8px 4px 30px !important;
        font-size: 0.80rem !important;
        border: 1px solid #2835c9 !important;
        min-height: 34px !important;
        box-shadow: 0 2px 6px rgba(0,0,0,0.4) !important;
        background-image: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="%23555555" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>') !important;
        background-repeat: no-repeat !important;
        background-position: 8px center !important;
        background-size: 14px 14px !important;
    }}
    div[data-testid="stTextInput"] input::placeholder {{
        color: #666666 !important;
        opacity: 1 !important;
    }}

    /* Hilangkan Garis Kedap-Kedip (Caret) Khusus Pada Filter Selectbox */
    div[data-testid="stSelectbox"] input {{
        caret-color: transparent !important;
        cursor: pointer !important;
    }}

    /* Override Selectbox (Kotak Utama Filter) */
    div[data-testid="stSelectbox"] div[data-baseweb="select"],
    div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {{
        background-color: #ffffff !important;
        color: #000000 !important;
        border-radius: 6px !important;
        border: 1px solid #2835c9 !important;
        min-height: 34px !important;
        height: 34px !important;
        box-shadow: 0 2px 6px rgba(0,0,0,0.4) !important;
    }}
    div[data-testid="stSelectbox"] div[data-baseweb="select"] * {{
        background-color: transparent !important;
        color: #000000 !important;
        font-size: 0.72rem !important;
        white-space: nowrap !important;
    }}
    div[data-testid="stSelectbox"] svg,
    div[data-testid="stSelectbox"] [data-baseweb="icon"] {{
        fill: #000000 !important;
        color: #000000 !important;
    }}

    /* Override Popover List Dropdown Saat Diklik */
    div[data-baseweb="popover"],
    div[data-baseweb="popover"] > div,
    div[data-baseweb="popover"] ul,
    div[data-baseweb="menu"],
    div[data-baseweb="menu"] * {{
        background-color: #ffffff !important;
        color: #000000 !important;
    }}
    div[data-baseweb="popover"] li,
    div[data-baseweb="menu"] li {{
        background-color: #ffffff !important;
        color: #000000 !important;
    }}
    div[data-baseweb="popover"] li:hover,
    div[data-baseweb="popover"] li[aria-selected="true"],
    div[data-baseweb="menu"] li:hover {{
        background-color: #e0e4ff !important;
        color: #000000 !important;
    }}

    div[data-testid="stTextInput"] label, div[data-testid="stSelectbox"] label {{
        display: none !important;
    }}

    /* Layout Responsif Presisi Untuk HP */
    @media (max-width: 768px) {{
        div[data-testid="stHorizontalBlock"] {{
            display: grid !important;
            grid-template-columns: repeat(2, 1fr) !important;
            gap: 8px !important;
        }}
        div[data-testid="stColumn"] {{
            width: 100% !important;
        }}
        div[data-testid="stTextInput"] {{
            left: 8px !important;
            width: calc(52% - 10px) !important;
            max-width: none !important;
        }}
        div[data-testid="stSelectbox"] {{
            right: 8px !important;
            width: calc(48% - 10px) !important;
            max-width: none !important;
        }}
        div[data-testid="stTextInput"] input {{
            font-size: 0.74rem !important;
            padding: 4px 6px 4px 26px !important;
            background-position: 6px center !important;
            background-size: 13px 13px !important;
        }}
        div[data-testid="stSelectbox"] div[data-baseweb="select"] * {{
            font-size: 0.67rem !important;
        }}
    }}

    /* Kartu Produk */
    .kartu-produk {{
        background-color: rgba(28, 28, 28, 0.96);
        padding: 8px;
        border-radius: 10px;
        border: 1px solid #333;
        box-shadow: 0 3px 6px rgba(0,0,0,0.5);
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        height: 100%;
        transition: transform 0.2s ease, border-color 0.2s ease;
    }}
    .kartu-produk:hover {{
        border-color: #2835c9;
    }}
    .foto-produk {{
        width: 100%;
        border-radius: 6px;
        aspect-ratio: 1 / 1;
        object-fit: cover;
        background-color: #2a2a2a;
    }}
    .nama-kandang {{
        font-size: 0.82rem;
        font-weight: 700;
        margin: 6px 0 2px 0;
        color: #ffffff;
        line-height: 1.2;
        display: -webkit-box;
        -webkit-line-clamp: 2;
        -webkit-box-orient: vertical;
        overflow: hidden;
        min-height: 1.95em;
    }}
    .harga-kandang {{
        font-size: 0.92rem;
        font-weight: 800;
        color: #e69c00;
        margin-bottom: 2px;
    }}
    .stok-kandang {{
        font-size: 0.72rem;
        color: #cccccc;
        margin-bottom: 6px;
    }}

    /* Tombol WhatsApp */
    .wa-container {{
        display: flex;
        gap: 5px;
        margin-top: 6px;
    }}
    .btn-pesan {{
        flex: 1;
        background-color: #25D366;
        color: #ffffff !important;
        text-align: center;
        padding: 6px 3px;
        border-radius: 6px;
        text-decoration: none !important;
        font-weight: 700;
        font-size: 0.72rem;
        line-height: 1.1;
        display: flex;
        align-items: center;
        justify-content: center;
    }}
    .btn-pesan:hover {{ background-color: #1ebe5d; }}

    /* Button Lihat Produk */
    div[data-testid="stColumn"] button[key^="btn_prod_"] {{
        background-color: rgba(20, 29, 150, 0.35) !important;
        color: #ffffff !important;
        border: 1px solid #2835c9 !important;
        border-radius: 6px !important;
        font-size: 0.78rem !important;
        font-weight: 700 !important;
        padding: 4px 0 !important;
        margin-top: 4px !important;
    }}
    div[data-testid="stColumn"] button[key^="btn_prod_"]:hover {{
        background-color: #141d96 !important;
        color: #e69c00 !important;
    }}

    /* Tombol Floating Maps */
    .btn-lokasi-float {{
        position: fixed;
        bottom: 55px;
        right: 18px;
        background: linear-gradient(135deg, #141d96, #090d54);
        color: #ffffff !important;
        padding: 10px 16px;
        border-radius: 50px;
        font-weight: 800;
        font-size: 0.85rem;
        text-decoration: none !important;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.75);
        border: 2px solid #ffffff;
        z-index: 9999;
        display: flex;
        align-items: center;
        gap: 6px;
    }}
    .btn-lokasi-float:hover {{
        transform: scale(1.05);
    }}
</style>

<div class="navbar-kalisari">
    <div class="navbar-title">SANGKAR KALISARI</div>
    <div class="navbar-subtitle">Sangkar Burung Berkualitas</div>
</div>

<a href="{URL_MAPS}" target="_blank" class="btn-lokasi-float">
    📍 Lokasi Maps
</a>
""", unsafe_allow_html=True)

# ==========================================
# 3. KONEKSI DATA & PENGURUTAN OTOMATIS (GOOGLE SHEETS)
# ==========================================
def get_sort_key(id_val):
    s = str(id_val).strip()
    digits = "".join(filter(str.isdigit, s))
    if digits:
        # Urut berdasarkan nilai angka murni (001 -> 1, 093 -> 93, 148 -> 148)
        return (0, int(digits), s)
    # Jika ID hanya berupa huruf tanpa angka (misal: "Bulet hcs"), ditaruh di urutan akhir
    return (1, 999999, s)

@st.cache_data(ttl=10)
def load_data():
    df = pd.read_csv(URL_GOOGLE_SHEETS)
    df = df.iloc[:, :8]
    df.columns = ["ID_Kandang", "Foto", "Nama_Kandang", "Harga", "Stok_Awal", "Stok_Masuk", "Stok_Keluar", "Sisa_Stok"]
    df = df.dropna(subset=["Nama_Kandang"])
    df = df[df["Nama_Kandang"].astype(str).str.strip() != ""]
    df["Harga"] = pd.to_numeric(df["Harga"], errors="coerce").fillna(0)
    df["Sisa_Stok"] = pd.to_numeric(df["Sisa_Stok"], errors="coerce").fillna(0)

    # --- BARIS YANG DITAMBAHKAN ---
    df["_sort_key"] = df["ID_Kandang"].apply(get_sort_key)
    df = df.sort_values(by="_sort_key", ascending=True).drop(columns=["_sort_key"]).reset_index(drop=True)
    return df

# ==========================================
# 4. SEARCH BAR & FILTER JENIS KANDANG DI NAVBAR
# ==========================================
search_query = st.text_input("Cari Kandang", placeholder="Cari nama kandang...")
jenis_filter = st.selectbox("Jenis Kandang", ["Pilih Jenis", "Kotak", "Bulat", "Aksesoris"])

def get_jenis_kandang(id_val):
    digits = "".join(filter(str.isdigit, str(id_val)))
    if not digits:
        return "Lainnya"
    num = int(digits)
    if num >= 201:
        return "Aksesoris"
    elif 100 <= num <= 199:
        return "Kotak"
    elif 1 <= num <= 99:
        return "Bulat"
    return "Lainnya"

if jenis_filter != "Pilih Jenis":
    df = df[df["ID_Kandang"].apply(get_jenis_kandang) == jenis_filter]

if search_query:
    df = df[df["Nama_Kandang"].astype(str).str.contains(search_query, case=False, na=False)]

# ==========================================
# 5. FUNGSI FOTO APPSHEET & POP-UP (MODAL)
# ==========================================
def get_foto_url(raw_foto):
    raw_foto = str(raw_foto).strip()
    if not raw_foto or raw_foto.lower() == "nan":
        return "https://placehold.co/400x400/333333/e69c00?text=Tanpa+Foto"
    if raw_foto.startswith("http"):
        return raw_foto
    encoded = urllib.parse.quote(raw_foto, safe="")
    return f"https://www.appsheet.com/template/gettablefileurl?appName={NAMA_APP_APPSHEET}&tableName=Katalog_Kandang&fileName={encoded}"

try:
    dialog_decorator = st.dialog if hasattr(st, "dialog") else st.experimental_dialog
except AttributeError:
    dialog_decorator = None

def render_detail_content(row):
    nama = str(row["Nama_Kandang"]).strip()
    harga = int(row["Harga"])
    stok = int(row["Sisa_Stok"])
    harga_format = f"Rp {harga:,.0f}".replace(",", ".")
    foto_url = get_foto_url(row.get("Foto", ""))

    pesan = (
        f"Halo, saya ingin memesan dari Sangkar Kalisari:\n"
        f"- Produk: *{nama}*\n"
        f"- Harga: {harga_format}\n\n"
        f"Apakah stoknya masih tersedia?"
    )
    pesan_url_encoded = urllib.parse.quote(pesan)
    link_wa_1 = f"https://wa.me/{NOMOR_WA_ADMIN_1}?text={pesan_url_encoded}"
    link_wa_2 = f"https://wa.me/{NOMOR_WA_ADMIN_2}?text={pesan_url_encoded}"

    st.image(foto_url, use_container_width=True)
    st.markdown(f"<h3 style='margin:10px 0 4px 0; color:#ffffff;'>{nama}</h3>", unsafe_allow_html=True)
    st.markdown(f"<div style='font-size:1.2rem; font-weight:800; color:#e69c00; margin-bottom:4px;'>{harga_format}</div>", unsafe_allow_html=True)
    st.markdown(f"<div style='font-size:0.88rem; color:#cccccc; margin-bottom:16px;'>Sisa Stok: <strong>{stok}</strong> unit</div>", unsafe_allow_html=True)

    st.markdown("<p style='font-weight:700; font-size:0.9rem; margin-bottom:8px;'>Hubungi Admin via WhatsApp:</p>", unsafe_allow_html=True)
    col_wa1, col_wa2 = st.columns(2)
    with col_wa1:
        st.markdown(f'<a href="{link_wa_1}" target="_blank" class="btn-pesan" style="display:flex; text-align:center; padding:8px 4px;">{WA_SVG_ICON} {NAMA_ADMIN_1}</a>', unsafe_allow_html=True)
    with col_wa2:
        st.markdown(f'<a href="{link_wa_2}" target="_blank" class="btn-pesan" style="display:flex; text-align:center; padding:8px 4px;">{WA_SVG_ICON} {NAMA_ADMIN_2}</a>', unsafe_allow_html=True)

if dialog_decorator:
    @dialog_decorator("Detail Produk")
    def show_detail_modal(row):
        render_detail_content(row)
else:
    def show_detail_modal(row):
        with st.container():
            render_detail_content(row)

# ==========================================
# 6. RENDER KATALOG DALAM GRID RINGKAS
# ==========================================
if df.empty:
    st.markdown("<p style='text-align: center; color: #888; margin-top: 40px;'>Kandang tidak ditemukan.</p>", unsafe_allow_html=True)
else:
    num_cols = 4
    df_reset = df.reset_index(drop=True)
    
    for i in range(0, len(df_reset), num_cols):
        cols = st.columns(num_cols)
        for j in range(num_cols):
            if i + j < len(df_reset):
                row = df_reset.iloc[i + j]
                id_kandang = str(row["ID_Kandang"]).strip()
                nama = str(row["Nama_Kandang"]).strip()
                harga = int(row["Harga"])
                stok = int(row["Sisa_Stok"])
                harga_format = f"Rp {harga:,.0f}".replace(",", ".")
                foto_url = get_foto_url(row.get("Foto", ""))

                pesan = (
                    f"Halo, saya ingin memesan dari Sangkar Kalisari:\n"
                    f"- Produk: *{nama}*\n"
                    f"- Harga: {harga_format}\n\n"
                    f"Apakah stoknya masih tersedia?"
                )
                pesan_url_encoded = urllib.parse.quote(pesan)
                link_wa_1 = f"https://wa.me/{NOMOR_WA_ADMIN_1}?text={pesan_url_encoded}"
                link_wa_2 = f"https://wa.me/{NOMOR_WA_ADMIN_2}?text={pesan_url_encoded}"

                with cols[j]:
                    st.markdown(
                        f'<div class="kartu-produk">'
                        f'<div>'
                        f'<img src="{foto_url}" class="foto-produk">'
                        f'<div class="nama-kandang">{nama}</div>'
                        f'<div class="harga-kandang">{harga_format}</div>'
                        f'<div class="stok-kandang">Sisa Stok: <strong>{stok}</strong> unit</div>'
                        f'</div>'
                        f'<div class="wa-container">'
                        f'<a href="{link_wa_1}" target="_blank" class="btn-pesan">{WA_SVG_ICON} {NAMA_ADMIN_1}</a>'
                        f'<a href="{link_wa_2}" target="_blank" class="btn-pesan">{WA_SVG_ICON} {NAMA_ADMIN_2}</a>'
                        f'</div>'
                        f'</div>', 
                        unsafe_allow_html=True
                    )
                    if st.button("Lihat Produk", key=f"btn_prod_{id_kandang}_{i+j}", use_container_width=True):
                        show_detail_modal(row)
