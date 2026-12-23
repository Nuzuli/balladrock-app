"""Uji asap headless UI BalladRock. Jalankan dari folder aplikasi:
xvfb-run -a python tests/smoke_ui.py
WAJIB lolos sebelum rilis (py_compile tidak menangkap error properti Kivy).
"""
import os
import sys
import traceback

sys.path.insert(0, os.getcwd())
from kivy.config import Config
Config.set("graphics", "headless", "1")
Config.set("graphics", "width", "420")
Config.set("graphics", "height", "800")

try:
    import main as m
    from songs import SONGS

    assert len(SONGS) == 12, len(SONGS)
    app = m.BalladRockApp()
    root = app.build()
    assert len(app.song_buttons) == 12
    assert "Every Rose" in app.song_buttons[0].text
    assert "Fly to the Angels" in app.song_buttons[11].text
    print("DAFTAR OK: 12 lagu")

    # Ketuk lagu 1 -> detail
    app.song_buttons[0].dispatch("on_release")
    assert app.current == 0
    assert "YouTube" in app.yt_button.text
    print("DETAIL OK")

    # Tombol dengarkan membuka URL pencarian resmi (ditangkap, tidak dibuka)
    opened = []
    m.webbrowser.open = lambda url: opened.append(url)
    app.yt_button.dispatch("on_release")
    app.sp_button.dispatch("on_release")
    assert opened[0].startswith("https://www.youtube.com/results?"), opened
    assert "Poison" in opened[0] and "Every" in opened[0], opened
    assert opened[1].startswith("https://open.spotify.com/search/"), opened
    print("TOMBOL DENGARKAN OK:", opened[0][:60])

    # Favorit toggle dua arah
    before = "Every Rose Has Its Thorn" in app.favorites
    app.fav_button.dispatch("on_release")
    assert ("Every Rose Has Its Thorn" in app.favorites) != before
    app.fav_button.dispatch("on_release")
    assert ("Every Rose Has Its Thorn" in app.favorites) == before
    print("FAVORIT OK")

    # Kembali -> daftar lagi, lalu lagu terakhir
    app.back_button.dispatch("on_release")
    assert len(app.song_buttons) == 12
    app.song_buttons[11].dispatch("on_release")
    assert app.current == 11
    print("NAVIGASI OK")

    # Screenshot headless daftar untuk verifikasi layout
    app.back_button.dispatch("on_release")
    from kivy.base import EventLoop
    from kivy.core.window import Window
    Window.add_widget(root)
    for _ in range(10):
        EventLoop.idle()
    Window.screenshot(name="screenshot-daftar.png")
    print("SCREENSHOT OK")
except Exception:
    traceback.print_exc()
    print("SMOKE FAIL")
    sys.exit(1)
print("SMOKE OK")
