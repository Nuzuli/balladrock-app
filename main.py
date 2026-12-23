"""BalladRock — 12 balada rock legendaris (Kivy) v0.1.0.

Daftar lagu pilihan Joni + cerita singkat tiap lagu + tombol
"Dengarkan" yang membuka pencarian resmi YouTube/Spotify.
Audio asli TIDAK dibundel (hak cipta); tanpa lirik/logo/cover.

Pelajaran Kivy yang dipatuhi:
- background_down adalah StringProperty: isi "" saja, bukan tuple.
- State tidak disimpan di self.x/self.y (properti Widget).
- Tanpa emoji/glyph eksotis (kotak kosong di font HP kelas bawah).
"""

import json
import os
import webbrowser

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView

from songs import SONGS, spotify_url, youtube_url

BLACK = (0.05, 0.05, 0.07, 1)
GOLD = (0.83, 0.65, 0.20, 1)
GOLD_DARK = (0.45, 0.35, 0.10, 1)
ROW = (0.13, 0.13, 0.16, 1)
WHITE = (1, 1, 1, 1)
DIM = (0.75, 0.75, 0.78, 1)


def _btn(text, color=ROW, height="64dp", font_size="16sp", halign="left"):
    btn = Button(
        text=text, font_size=font_size, color=WHITE, halign=halign,
        valign="middle", background_normal="", background_down="",
        background_color=color, size_hint_y=None, height=height,
    )
    btn.bind(width=lambda i, w: setattr(i, "text_size", (w - 24, None)))
    return btn


def _wrap_label(text, font_size="16sp", color=WHITE, bold=False):
    label = Label(text=text, font_size=font_size, color=color, bold=bold,
                  size_hint_y=None, halign="left", valign="top")
    label.bind(
        width=lambda i, w: setattr(i, "text_size", (w - 16, None)),
        texture_size=lambda i, s: setattr(i, "height", s[1] + 12),
    )
    return label


class BalladRockApp(App):
    title = "BalladRock"

    def build(self):
        self.favorites = self._load_favorites()
        self.current = None
        self.root_box = BoxLayout(orientation="vertical")
        self._show_list()
        return self.root_box

    # --- favorit (tersimpan lokal) ---
    def _fav_path(self):
        try:
            base = self.user_data_dir
        except Exception:
            base = os.getcwd()
        return os.path.join(base, "favorit.json")

    def _load_favorites(self):
        try:
            with open(self._fav_path(), encoding="utf-8") as fh:
                data = json.load(fh)
            return set(data) if isinstance(data, list) else set()
        except Exception:
            return set()

    def _save_favorites(self):
        try:
            with open(self._fav_path(), "w", encoding="utf-8") as fh:
                json.dump(sorted(self.favorites), fh)
        except Exception:
            pass

    # --- layar daftar ---
    def _show_list(self):
        self.root_box.clear_widgets()
        header = BoxLayout(orientation="vertical", size_hint_y=None,
                           height="96dp", padding=(12, 8))
        header.add_widget(_wrap_label("BALLAD ROCK LEGENDARIS", "22sp",
                                      GOLD, bold=True))
        header.add_widget(_wrap_label(
            "12 balada pilihan - ketuk lagu untuk cerita + dengarkan",
            "14sp", DIM))
        self.root_box.add_widget(header)

        panel = BoxLayout(orientation="vertical", spacing=6, padding=8,
                          size_hint_y=None)
        panel.bind(minimum_height=panel.setter("height"))
        self.song_buttons = []
        for idx, song in enumerate(SONGS):
            mark = "  [FAVORIT]" if song["title"] in self.favorites else ""
            btn = _btn(f"{idx + 1}. {song['title']}\n"
                       f"     {song['band']} ({song['year']}){mark}")
            btn.bind(on_release=lambda _b, i=idx: self._show_detail(i))
            panel.add_widget(btn)
            self.song_buttons.append(btn)
        scroll = ScrollView()
        scroll.add_widget(panel)
        self.root_box.add_widget(scroll)
        self.root_box.add_widget(_wrap_label(
            "Tombol dengarkan membuka YouTube/Spotify resmi. "
            "Aplikasi ini tidak membundel audio atau lirik.",
            "12sp", DIM))

    # --- layar detail ---
    def _show_detail(self, idx):
        song = SONGS[idx]
        self.current = idx
        self.root_box.clear_widgets()

        panel = BoxLayout(orientation="vertical", spacing=8, padding=12,
                          size_hint_y=None)
        panel.bind(minimum_height=panel.setter("height"))
        panel.add_widget(_wrap_label(f"{idx + 1}. {song['title']}",
                                     "24sp", GOLD, bold=True))
        panel.add_widget(_wrap_label(
            f"{song['band']} - {song['year']}\nAlbum: {song['album']}",
            "16sp", DIM))
        panel.add_widget(_wrap_label(song["story"], "17sp", WHITE))

        self.yt_button = _btn("Dengarkan di YouTube", GOLD_DARK,
                              "56dp", "17sp", halign="center")
        self.yt_button.bind(
            on_release=lambda _b: webbrowser.open(youtube_url(song)))
        panel.add_widget(self.yt_button)

        self.sp_button = _btn("Dengarkan di Spotify", GOLD_DARK,
                              "56dp", "17sp", halign="center")
        self.sp_button.bind(
            on_release=lambda _b: webbrowser.open(spotify_url(song)))
        panel.add_widget(self.sp_button)

        is_fav = song["title"] in self.favorites
        self.fav_button = _btn(
            "Hapus dari Favorit" if is_fav else "Tandai Favorit",
            ROW, "52dp", "16sp", halign="center")
        self.fav_button.bind(on_release=lambda _b: self._toggle_fav())
        panel.add_widget(self.fav_button)

        self.back_button = _btn("Kembali ke Daftar", ROW, "52dp",
                                "16sp", halign="center")
        self.back_button.bind(on_release=lambda _b: self._show_list())
        panel.add_widget(self.back_button)

        scroll = ScrollView()
        scroll.add_widget(panel)
        self.root_box.add_widget(scroll)

    def _toggle_fav(self):
        song = SONGS[self.current]
        if song["title"] in self.favorites:
            self.favorites.discard(song["title"])
            self.fav_button.text = "Tandai Favorit"
        else:
            self.favorites.add(song["title"])
            self.fav_button.text = "Hapus dari Favorit"
        self._save_favorites()


if __name__ == "__main__":
    BalladRockApp().run()
