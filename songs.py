"""Data 12 balada rock legendaris untuk BalladRock v0.1.0.

Daftar lagu sesuai pilihan Joni (21 Des 2026). Cerita singkat ditulis
sendiri dalam bahasa Indonesia. Tanpa lirik, tanpa logo, tanpa cover
album: tombol dengarkan membuka pencarian resmi YouTube/Spotify.
"""

from urllib.parse import quote_plus

SONGS = [
    {
        "title": "Every Rose Has Its Thorn",
        "band": "Poison",
        "year": 1988,
        "album": "Open Up and Say... Ahh!",
        "story": (
            "Balada akustik yang membuat Poison dikenal jauh melampaui "
            "lingkaran glam metal. Bret Michaels menulisnya setelah "
            "hubungan jarak jauhnya kandas, dan kesederhanaan petikan "
            "gitarnya membuat lagu ini jadi lagu wajib api unggun "
            "generasi hair band."
        ),
    },
    {
        "title": "November Rain",
        "band": "Guns N' Roses",
        "year": 1991,
        "album": "Use Your Illusion I",
        "story": (
            "Balada piano hampir sembilan menit dengan orkestra dan solo "
            "gitar Slash yang legendaris. Axl Rose menggarapnya bertahun-"
            "tahun sebelum rilis, dan video musiknya termasuk yang "
            "termahal di zamannya."
        ),
    },
    {
        "title": "Home Sweet Home",
        "band": "Motley Crue",
        "year": 1985,
        "album": "Theatre of Pain",
        "story": (
            "Lagu tentang lelahnya hidup di jalan saat tur, dibuka "
            "dentingan piano Tommy Lee. Lagu ini yang membuka pintu "
            "format power ballad untuk band-band hair metal setelahnya."
        ),
    },
    {
        "title": "Love Bites",
        "band": "Def Leppard",
        "year": 1987,
        "album": "Hysteria",
        "story": (
            "Satu-satunya lagu Def Leppard yang mencapai nomor satu di "
            "Amerika. Produksi Mutt Lange yang rapi membuat balada ini "
            "terdengar megah tapi tetap lembut, ciri khas album Hysteria."
        ),
    },
    {
        "title": "I Remember You",
        "band": "Skid Row",
        "year": 1989,
        "album": "Skid Row",
        "story": (
            "Balada kenangan cinta masa muda dengan vokal Sebastian Bach "
            "yang melengking bersih. Lagu ini membuktikan band sekeras "
            "Skid Row pun bisa membuat pendengar terdiam."
        ),
    },
    {
        "title": "Heaven",
        "band": "Warrant",
        "year": 1989,
        "album": "Dirty Rotten Filthy Stinking Rich",
        "story": (
            "Ditulis Jani Lane saat masih muda, lagu ini jadi hit terbesar "
            "Warrant. Melodinya sederhana dan langsung menempel, contoh "
            "balada akhir 80-an yang paling mudah dinyanyikan bersama."
        ),
    },
    {
        "title": "Don't Know What You Got (Till It's Gone)",
        "band": "Cinderella",
        "year": 1988,
        "album": "Long Cold Winter",
        "story": (
            "Piano dan suara serak Tom Keifer memberi lagu ini rasa blues "
            "yang lebih dewasa dibanding balada seangkatannya. Judulnya "
            "sendiri sudah jadi peribahasa bagi banyak pendengarnya."
        ),
    },
    {
        "title": "When I See You Smile",
        "band": "Bad English",
        "year": 1989,
        "album": "Bad English",
        "story": (
            "Ditulis Diane Warren, lagu ini mencapai nomor satu di "
            "Amerika. John Waite menyanyikannya dengan penuh perasaan, "
            "membuatnya salah satu balada rock paling romantis di "
            "penghujung 80-an."
        ),
    },
    {
        "title": "More Than Words",
        "band": "Extreme",
        "year": 1990,
        "album": "Pornograffitti",
        "story": (
            "Hanya gitar akustik Nuno Bettencourt dan harmoni dua suara, "
            "tanpa drum sama sekali. Di tengah era distorsi, kesederhanaan "
            "lagu ini justru membuatnya abadi."
        ),
    },
    {
        "title": "Is This Love",
        "band": "Whitesnake",
        "year": 1987,
        "album": "Whitesnake",
        "story": (
            "David Coverdale bertanya-tanya apakah yang dirasakannya "
            "cinta sungguhan. Lagu ini salah satu hit terbesar Whitesnake "
            "dan masih sering diputar sampai sekarang."
        ),
    },
    {
        "title": "Love Song",
        "band": "Tesla",
        "year": 1989,
        "album": "The Great Radio Controversy",
        "story": (
            "Dibuka petikan gitar akustik yang tenang lalu meledak jadi "
            "rock penuh. Tesla memang dikenal lebih membumi dibanding "
            "band glam lain, dan lagu ini bukti terbaiknya."
        ),
    },
    {
        "title": "Fly to the Angels",
        "band": "Slaughter",
        "year": 1990,
        "album": "Stick It to Ya",
        "story": (
            "Balada perpisahan yang ditulis Mark Slaughter untuk mengenang "
            "seseorang yang telah tiada. Vokalnya yang tinggi dan emosional "
            "membuat lagu ini jadi penutup daftar yang menyentuh."
        ),
    },
]


def youtube_url(song):
    query = quote_plus(f"{song['band']} {song['title']} official")
    return f"https://www.youtube.com/results?search_query={query}"


def spotify_url(song):
    query = quote_plus(f"{song['band']} {song['title']}")
    return f"https://open.spotify.com/search/{query}"
