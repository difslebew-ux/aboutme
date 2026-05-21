from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


HOST = "127.0.0.1"
PORT = 8000
FOLDER_WEBSITE = Path(__file__).parent

TEMA_PORTFOLIO = {
    "font_body": "'Plus Jakarta Sans', Arial, sans-serif",
    "font_heading": "'Space Grotesk', 'Plus Jakarta Sans', Arial, sans-serif",
    "warna_teks": "#18212b",
    "warna_latar": "#f4f7f3",
    "warna_utama": "#1f8a7a",
    "warna_utama_gelap": "#145f57",
    "warna_aksen": "#f4b942",
    "warna_gelap": "#0e1b22",
    "warna_kartu": "rgba(255, 255, 255, 0.9)",
    "shadow_kartu": "0 24px 70px rgba(17, 34, 44, 0.12)",
}


def buat_css_pemanis():
    tema = TEMA_PORTFOLIO

    return f"""
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&family=Space+Grotesk:wght@600;700&display=swap');

:root {{
    --font-body: {tema["font_body"]};
    --font-heading: {tema["font_heading"]};
    --warna-teks: {tema["warna_teks"]};
    --warna-latar: {tema["warna_latar"]};
    --warna-utama: {tema["warna_utama"]};
    --warna-utama-gelap: {tema["warna_utama_gelap"]};
    --warna-aksen: {tema["warna_aksen"]};
    --warna-gelap: {tema["warna_gelap"]};
    --warna-kartu: {tema["warna_kartu"]};
    --shadow-kartu: {tema["shadow_kartu"]};
}}

body {{
    font-family: var(--font-body);
    color: var(--warna-teks);
    background:
        linear-gradient(180deg, rgba(244, 247, 243, 0.96), rgba(232, 241, 237, 0.9)),
        var(--warna-latar);
}}

h1,
h2,
h3,
.brand {{
    font-family: var(--font-heading);
}}

.hero {{
    background:
        linear-gradient(120deg, rgba(9, 22, 31, 0.94), rgba(31, 138, 122, 0.58)),
        url("background.jpg");
    background-position: center;
    background-size: cover;
}}

.hero::before {{
    background:
        radial-gradient(circle at 12% 20%, rgba(244, 185, 66, 0.32), transparent 24%),
        radial-gradient(circle at 88% 14%, rgba(123, 224, 207, 0.26), transparent 22%);
}}

.label,
.card h3,
.project-card h3,
.info-title {{
    color: var(--warna-utama-gelap);
}}

.hero .label {{
    color: #98f0df;
}}

.button {{
    background: var(--warna-aksen);
    color: var(--warna-gelap);
    box-shadow: 0 16px 34px rgba(14, 27, 34, 0.2);
}}

.button:hover {{
    background: #ffd56f;
}}

.button.secondary {{
    border-color: rgba(255, 255, 255, 0.54);
    color: white;
}}

.contact .button.secondary {{
    border-color: var(--warna-utama);
    color: var(--warna-utama);
}}

.card,
.info-box,
.project-card {{
    background: var(--warna-kartu);
    box-shadow: var(--shadow-kartu);
}}

.card:hover,
.project-card:hover {{
    border-color: rgba(31, 138, 122, 0.42);
}}

.text-link {{
    color: var(--warna-utama);
}}

footer {{
    background: var(--warna-gelap);
}}
""".strip()


class WebHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=FOLDER_WEBSITE, **kwargs)

    def do_GET(self):
        if self.path == "/":
            self.path = "/awalannya.html"
            return super().do_GET()

        if self.path == "/pemanis.css":
            self.kirim_css_pemanis()
            return

        return super().do_GET()

    def kirim_css_pemanis(self):
        isi_css = buat_css_pemanis().encode("utf-8")

        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", "text/css; charset=utf-8")
        self.send_header("Content-Length", str(len(isi_css)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(isi_css)


def jalankan_server():
    alamat = f"http://{HOST}:{PORT}"

    with ThreadingHTTPServer((HOST, PORT), WebHandler) as server:
        print(f"Website portfolio berjalan di {alamat}")
        print("Warna, design, dan font tambahan dibuat dari /pemanis.css")
        print("Tekan Ctrl + C kalau mau mematikan server.")
        server.serve_forever()


if __name__ == "__main__":
    try:
        jalankan_server()
    except KeyboardInterrupt:
        print("\nServer dimatikan.")
