---
title: "Mengapa Google Meninggalkan P-256 tetapi Mengekalkan P-384"
description: "Dasar keselamatan yang nyata lebih bermakna daripada khabar angin tentang berakhirnya kriptografi lengkung eliptik."
lang: ms
slug: mengapa-google-meninggalkan-p256-ms
translationKey: google-p256-p384-2026
pubDatetime: 2026-12-05T00:00:00+07:00
draft: false
featured: false
tags: [technology]
---

Pada 4 Disember 2026, Martin Shkreli menyampaikan dakwaan daripada Godel Terminal miliknya: P-256 telah dipecahkan secara praktikal dan seorang ketua syarikat teknologi tanpa nama meramalkan lengkung eliptik akan mudah dipecahkan tidak lama lagi. [OfficeChai melaporkan dakwaan P-256 dan P = BQP pada 5 Disember][rumor]. Ramalan itu kelihatan dalam tangkap layar hantaran Shkreli; hantaran asal dan sumbernya tidak dapat disahkan secara bebas. [Kenyataan terdahulu kerajaan AS][nsa] mengesahkan penemuan yang menjejaskan kriptografi sedia ada, bukan serangan atau bukti matematik yang dikhabarkan.

## Apa yang sebenarnya diubah Google?

Pada 3 Disember, [pasukan keselamatan Chrome][chrome] mengumumkan hasrat untuk berhenti mempercayai kunci pihak berkuasa pensijilan (CA) yang menggunakan P-256 mulai 15 Mac 2027. Itu tarikh pelaksanaan dasar, bukan ramalan tarikh serangan. [Google Trust Services][gts] merancang menggantung pengeluaran sijil ECDSA sehingga kunci perantara P-384 atau lebih kukuh digunakan; tiada perubahan segera kepada pengeluaran RSA diumumkan.

P-384 juga merupakan lengkung eliptik. Berdasarkan serangan klasik konvensional, [anggaran NIST][nist] memberikan P-256 kekuatan keselamatan 128 bit dan P-384 sebanyak 192 bit. Anggaran kerja pengiraan berbeza kira-kira 2^64 kali. Algoritma baharu boleh mengubah nisbah ini sepenuhnya. Mengekalkan lengkung yang lebih besar buat sementara selaras dengan kebimbangan terhadap lengkung yang lebih kecil, tetapi tidak membuktikan semuanya telah dipecahkan atau yang lebih besar akan kekal selamat.

## Bukti apakah yang akan mengubah penilaian?

Bukti P = BQP akan membawa implikasi, melalui [hasil Shor][shor], bahawa algoritma klasik masa polinomial wujud untuk masalah seperti pemfaktoran dan logaritma diskret. Masa polinomial tidak semestinya bermakna kelajuan praktikal. Tiada bukti matematik awam ditemukan.

[Bitcoin][btc] dan [transaksi biasa Ethereum][eth] menggunakan secp256k1, bukan P-256. Serangan khusus terhadap P-256 mungkin tidak menjejaskan kedua-duanya. Serangan umum terhadap logaritma diskret bagi lengkung bersaiz serupa boleh mengancam hak milik, khususnya jika kunci awam telah terdedah. CA boleh menukar jenis kunci; peralihan rantaian blok memerlukan juga konsensus, sokongan dompet dan tindakan pemegang aset sedia ada.

Bukti paling penting yang masih tiada ialah huraian yang boleh dipercayai tentang lengkung yang terjejas dan kos pengiraan. Sementara itu, percepat peralihan kepada kriptografi yang telah dinilai tanpa menyamakan tarikh akhir, dakwaan tanpa nama atau perubahan dasar dengan serangan yang terbukti.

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
