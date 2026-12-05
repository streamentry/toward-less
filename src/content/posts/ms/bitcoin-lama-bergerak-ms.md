---
title: "Apabila 800 Bitcoin Lama Berpindah, Apakah yang Sebenarnya Kita Tahu?"
description: "Amaran kriptografi berkaitan AI, Bitcoin dorman dan perbezaan antara tandatangan sah dengan hak milik yang sah."
lang: ms
slug: bitcoin-lama-bergerak-ms
translationKey: old-bitcoin-moves-2026
pubDatetime: 2026-12-04T08:00:00+07:00
draft: false
featured: false
tags: [technology]
---

Menurut tangkap layar hantaran [Galaxy Research (@glxyresearch)][g] pada 3 Disember 2026, enam belas ganjaran perlombongan bernilai 50 BTC setiap satu dari Disember 2009 dan Januari 2010 telah dipindahkan buat kali pertama: 800 BTC, kira-kira 47 juta dolar AS pada harga yang dilaporkan. Syiling itu tidak bergerak selama hampir tujuh belas tahun. Angka tersebut daripada tangkap layar; rangkaian hantaran asal tidak dapat diakses dan transaksi belum dibina semula secara bebas. [Crypto.news][c] dan [Decrypt][d] turut melaporkan perpindahan tersebut dengan memetik analisis Galaxy.

## Amaran sebenar, pemecahan belum terbukti

Pada 2 Disember, [ONCD, NSA dan CISA][n] mengesahkan penemuan dengan bantuan AI yang menjejaskan kriptografi sedia ada, tetapi menilai bahawa ia belum menjadi ancaman segera dan meluas. [Lapan syarikat teknologi][o] menyokong peralihan yang dipercepat kepada piawaian pascakuantum.

Pada hari yang sama, pakar kriptografi [Filippo Valsorda][v] mengesyaki kelemahan lengkung eliptik 256 bit. Itu suatu tafsiran, bukan serangan yang telah didedahkan. [RFC 9151 bertarikh April 2022][r] menunjukkan beberapa parameter yang lebih kukuh sudah diutamakan bertahun-tahun dahulu.

## Mengapa hak milik terancam

Bitcoin menggunakan secp256k1 bagi [tandatangan ECDSA dan Schnorr][b]. Jika pemulihan kunci peribadi pada lengkung itu menjadi praktikal, kunci awam yang terdedah akan menjadi risiko. Ethereum turut menghadapi risiko tandatangan akaun; jika lengkung berkaitan terjejas, tandatangan pengesah dan sesetengah bukti mungkin turut terdedah. Perlombongan dan had bekalan tidak akan terjejas secara automatik.

[BIP 360 Bitcoin][p] masih draf, bukan perlindungan pascakuantum yang lengkap. Pada 23 November, [Kev Wedderburn daripada Ethereum Foundation][e] menerangkan rancangan tandatangan dan komitmen berasaskan hash.

## Perkara yang tidak dapat diketahui daripada perpindahan

Pemilik mungkin menukar kaedah penyimpanan aset sebagai respons kepada amaran. Ada satu lagi motif yang mungkin: pada Mei, [Alex Thorn daripada Galaxy][t] mendokumentasikan tuntutan mahkamah di New York yang menuntut hak milik ke atas 39,069 alamat dorman. Belum disahkan di sini sama ada enam belas ganjaran ini termasuk dalam senarai tersebut. Kedua-dua laporan menyatakan kesemua enam belas alamat asal tersenarai dalam tuntutan mahkamah. Sejarah perlombongan yang berkaitan dan pindahan ke alamat P2WSH baharu selaras dengan migrasi penjagaan aset yang terancang, tetapi tidak membuktikannya.

Transaksi yang sah tidak mendedahkan sama ada penandatangan itu pemilik asal, pencuri atau kerajaan. Keupayaan rahsia sesebuah negara mungkin wujud, tetapi tiada bukti penglibatan kerajaan di sini.

Demonstrasi pemulihan kunci secara bebas atau perbelanjaan tanpa kebenaran yang disahkan daripada pemilik yang tidak berkaitan akan mengubah penilaian. Sehingga itu, ambil serius amaran tanpa menganggap kebetulan sebagai bukti. Peralihan mesti dilakukan sebelum serangan menjadi praktikal: selepas itu, tandatangan yang sama mungkin datang daripada pemilik atau penyerang.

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
