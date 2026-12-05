---
title: "Ketika 800 Bitcoin Lama Berpindah, Apa yang Sebenarnya Kita Ketahui?"
description: "Peringatan kriptografi terkait AI, Bitcoin yang lama tidak bergerak, dan perbedaan tanda tangan sah dengan kepemilikan yang sah."
lang: id
slug: bitcoin-lama-bergerak-id
translationKey: old-bitcoin-moves-2026
pubDatetime: 2026-12-04T08:00:00+07:00
draft: false
featured: false
tags: [technology]
---

Menurut tangkapan layar unggahan [Galaxy Research (@glxyresearch)][g] pada 3 Desember 2026, enam belas imbalan penambangan masing-masing 50 BTC dari Desember 2009 dan Januari 2010 dipindahkan untuk pertama kalinya: 800 BTC, sekitar 47 juta dolar AS pada harga yang disebutkan. Koin tersebut tidak bergerak hampir tujuh belas tahun. Angka berasal dari tangkapan layar; utas asli tidak dapat diakses dan transaksi belum direkonstruksi secara independen. [Crypto.news][c] dan [Decrypt][d] juga melaporkan perpindahan tersebut dengan mengutip analisis Galaxy.

## Peringatan nyata, pembobolan belum terbukti

Pada 2 Desember, [ONCD, NSA, dan CISA][n] mengonfirmasi penemuan berbantuan AI yang memengaruhi kriptografi yang digunakan saat ini, tetapi menilai penemuan tersebut belum menjadi ancaman langsung dan meluas. [Delapan perusahaan teknologi][o] mendukung percepatan migrasi ke standar pascakuantum.

Pada hari yang sama, ahli kriptografi [Filippo Valsorda][v] menduga adanya kelemahan pada kurva eliptik 256 bit. Ini tafsiran, bukan serangan yang telah diungkap. [RFC 9151 edisi April 2022][r] menunjukkan bahwa beberapa parameter lebih kuat telah diutamakan bertahun-tahun sebelumnya.

## Mengapa kepemilikan terancam

Bitcoin menggunakan secp256k1 untuk [tanda tangan ECDSA dan Schnorr][b]. Jika pemulihan kunci privat pada kurva itu menjadi praktis, kunci publik yang sudah terbuka akan menjadi risiko. Ethereum menghadapi risiko tanda tangan akun yang sama; bila kurva terkait terdampak, tanda tangan validator dan sejumlah bukti juga bisa rentan. Penambangan dan batas pasokan tidak otomatis rusak.

[BIP 360 Bitcoin][p] masih berupa draf, bukan perlindungan pascakuantum yang lengkap. Pada 23 November, [Kev Wedderburn dari Ethereum Foundation][e] menguraikan rencana tanda tangan dan komitmen berbasis hash.

## Apa yang tidak diungkap oleh transaksi

Pemilik mungkin mengubah cara penyimpanan sebagai tanggapan atas peringatan. Ada motif lain yang mungkin: pada Mei, [Alex Thorn dari Galaxy][t] mendokumentasikan gugatan di New York yang menuntut kepemilikan 39.069 alamat tidak aktif. Belum terverifikasi di sini apakah enam belas imbalan ini termasuk di dalamnya. Kedua laporan menyebut semua enam belas alamat asal tercantum dalam gugatan. Riwayat penambangan yang terkait dan transfer ke alamat P2WSH baru konsisten dengan migrasi kustodian yang terkoordinasi, tetapi tidak membuktikannya.

Transaksi sah tidak mengungkap apakah penandatangannya pemilik asli, pencuri, atau pemerintah. Kemampuan rahasia suatu negara mungkin saja ada; tidak ada bukti keterlibatan negara di sini.

Demonstrasi pemulihan kunci independen atau pengeluaran tanpa izin yang dikonfirmasi oleh pemilik yang tidak saling terkait akan mengubah penilaian. Sampai saat itu, anggap serius peringatannya tanpa menjadikan kebetulan sebagai bukti. Migrasi harus mendahului pembobolan praktis: sesudahnya, tanda tangan yang sama bisa berasal dari pemilik maupun penyerang.

---

- [Galaxy Research (@glxyresearch), “In the early hours of Dec. 3,” December 3, 2026 (X status 2128485074375238082)][g]
- [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities, December 2, 2026][n]
- [OpenAI et al., Joint Statement on Transition to Post-Quantum Cryptography, December 2, 2026][o]
- [Filippo Valsorda, What to Make of the NSA Advisory, December 2, 2026][v]
- [D. Cooley, RFC 9151, April 2022][r]
- [Pieter Wuille, Jonas Nick and Tim Ruffing, BIP 340: Schnorr Signatures for secp256k1, January 19, 2020][b]
- [Hunter Beast, Ethan Heilman and Isabel Foxen Duke, BIP 360: Pay-to-Merkle-Root (P2MR), draft assigned December 18, 2024][p]
- [Kev Wedderburn, PQAI #0: Preparing Ethereum for a Post-Quantum, Post-AI World, November 23, 2026][e]
- [Alex Thorn, ‘Salomon Brothers’ Client Sues to Claim Legal Ownership of Satoshi’s Coins, May 27, 2026][t]
- [Lawrence Mondal, Bitcoin dormancy record falls as $47M in BTC moves after nearly 17 years, Crypto.news, December 3, 2026][c]
- [Jose Antonio Lanz, Satoshi-Era Bitcoin Stirs: Oldest-Ever Dormant Coins Move as Market Panics, Decrypt, December 3, 2026][d]


[g]: https://x.com/glxyresearch/status/2128485074375238082
[n]: https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/
[o]: https://openai.com/index/joint-statement-post-quantum-cryptography/
[v]: https://words.filippo.io/nsa-advisory/
[r]: https://www.rfc-editor.org/rfc/rfc9151.html
[b]: https://bips.dev/340/
[p]: https://bips.dev/360/
[e]: https://blog.ethereum.org/en/2026/11/23/pqai-0
[t]: https://www.galaxy.com/insights/research/satoshi-bitcoin-salomon-brothers-patoshi-abandoned-property-new-york-noah-doe-lawsuit

[c]: https://crypto.news/bitcoin-dormancy-record-800-btc/
[d]: https://decrypt.co/384507/satoshi-era-bitcoin-stirs-oldest-ever-dormant-coins-move
