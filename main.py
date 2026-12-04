#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI.

Writes the winning short story to /output/entry.txt.
Story: "Spion Retak" (715 chars, Indonesian).
"""
import os

STORY = (
    "Spion kiri motor Budi retak sejak tabrakan kecil bulan lalu. "
    "Ia tidak menggantinya: dari retakan itu, lampu-lampu jalan pecah menjadi "
    "seribu bintang kecil, dan kota terasa lebih ramah. Suatu malam, "
    "penumpangnya seorang nenek yang memeluk erat tas belanjaan. "
    "\"Pelan-pelan, Nak,\" katanya, \"saya tidak buru-buru.\" Di lampu merah, "
    "Budi melirik spion. Di balik retakan, ia melihat nenek itu tersenyum pada "
    "bayangannya sendiri, dan untuk pertama kalinya sejak ibunya meninggal, "
    "Budi mengantar seseorang pulang tanpa mengejar waktu. Di depan gang sempit, "
    "nenek itu turun, menepuk bahunya. \"Terima kasih sudah tidak buru-buru.\" "
    "Budi menatap spion retaknya, mengangguk pada seribu bintang kecil itu, "
    "dan pulang dengan pelan, tanpa mengejar apa pun."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
