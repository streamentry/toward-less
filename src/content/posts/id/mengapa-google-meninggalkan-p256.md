---
title: "Mengapa Google Meninggalkan P-256 tetapi Mempertahankan P-384"
description: "Kebijakan keamanan yang nyata lebih informatif daripada rumor tentang berakhirnya kriptografi kurva eliptik."
lang: id
slug: mengapa-google-meninggalkan-p256
translationKey: google-p256-p384-2026
pubDatetime: 2026-12-05T00:00:00+07:00
draft: false
featured: false
tags: [technology]
---

Pada 4 Desember 2026, Martin Shkreli menyebarkan klaim dari Godel Terminal miliknya: P-256 sudah dapat dibobol secara praktis dan seorang CEO teknologi anonim memperkirakan kurva eliptik akan segera mudah dibobol. [OfficeChai memberitakan klaim P-256 dan P = BQP pada 5 Desember][rumor]. Prediksi CEO terlihat pada tangkapan layar unggahan Shkreli; unggahan asli dan sumbernya belum dapat diverifikasi secara independen. [Pernyataan pemerintah AS sebelumnya][nsa] mengonfirmasi adanya penemuan yang memengaruhi kriptografi saat ini, bukan serangan atau pembuktian matematis yang dirumorkan.

## Apa yang sebenarnya diubah Google?

Pada 3 Desember, [tim keamanan Chrome][chrome] mengumumkan rencana menghentikan kepercayaan terhadap kunci otoritas sertifikat (CA) yang memakai P-256 mulai 15 Maret 2027. Itu tenggat kebijakan, bukan perkiraan tanggal serangan. [Google Trust Services][gts] berencana menghentikan sementara penerbitan ECDSA hingga kunci perantara P-384 atau lebih kuat diterapkan; tidak ada perubahan penerbitan RSA yang diumumkan untuk waktu dekat.

P-384 juga merupakan kurva eliptik. Dalam model serangan klasik konvensional, [perkiraan NIST][nist] memberi P-256 tingkat keamanan 128 bit dan P-384 sebesar 192 bit. Selisih perkiraan kerja sekitar 2^64 kali. Algoritme baru dapat mengubah rasio itu sepenuhnya. Mempertahankan kurva lebih besar sebagai solusi sementara selaras dengan kekhawatiran tentang kurva yang lebih kecil, tetapi tidak membuktikan semua kurva kecil telah dibobol atau kurva besar akan selalu aman.

## Bukti apa yang akan mengubah penilaian?

Pembuktian P = BQP akan mengimplikasikan, melalui [hasil Shor][shor], algoritme klasik waktu polinomial untuk masalah seperti faktorisasi dan logaritma diskret. Waktu polinomial belum tentu berarti kecepatan yang praktis. Tidak ditemukan bukti matematis yang dipublikasikan.

[Bitcoin][btc] dan [transaksi Ethereum biasa][eth] memakai secp256k1, bukan P-256. Serangan khusus P-256 mungkin tidak memengaruhi keduanya. Serangan umum terhadap logaritma diskret pada kurva berukuran serupa dapat mengancam kepemilikan, terutama jika kunci publik sudah terekspos. CA dapat mengganti jenis kunci; migrasi blockchain juga membutuhkan konsensus, dukungan dompet, dan tindakan pemegang aset saat ini.

Bukti terpenting yang belum tersedia adalah penjelasan tepercaya tentang kurva yang terdampak dan biaya komputasi. Sementara itu, percepat migrasi kriptografi yang telah dievaluasi tanpa menyamakan tenggat, klaim anonim, atau perubahan kebijakan dengan pembobolan yang terbukti.

---

- [Chrome Security Team, Keeping HTTPS Connections Safe in Chrome, 3 December 2026][chrome]
- [Google Trust Services, December 2026 – Issuing CA Defaults and Cryptographic Updates, 3 December 2026][gts]
- [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities, 2 December 2026][nsa]
- [OfficeChai Team, Martin Shkreli Claims OpenAI Has Disclosed A P=BQP Result To US Intelligence, Says P-256 Curve Has A “Practical Break”, 5 December 2026][rumor]
- [Elaine Barker, NIST SP 800-57 Part 1 Rev. 5, Recommendation for Key Management, May 2020][nist]
- [Peter W. Shor, Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer, 1995][shor]
- [Pieter Wuille, Jonas Nick and Tim Ruffing, BIP 340: Schnorr Signatures for secp256k1, 19 January 2020][btc]
- [Ethereum documentation, Transactions][eth]

[chrome]: https://blog.google/security/keeping-https-connections-safe-in-chrome/
[gts]: https://developers.google.com/public-key-infrastructure/updates/december2026-issuing-ca-defaults
[nsa]: https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/
[rumor]: https://officechai.com/ai/martin-shkreli-claims-openai-has-disclosed-a-pbqp-result-to-us-intelligence-says-p-256-curve-has-a-practical-break/
[nist]: https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final
[shor]: https://arxiv.org/abs/quant-ph/9508027
[btc]: https://github.com/bitcoin/bips/blob/master/bip-0340.mediawiki
[eth]: https://ethereum.org/developers/docs/transactions/
