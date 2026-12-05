---
title: "Jika RSA dapat dipecahkan, siapa yang bisa membaca rahasia masa lalu?"
description: "Risiko terhadap rahasia lama bergantung pada protokol dan data terenkripsi yang disimpan."
lang: id
slug: jika-rsa-dapat-dipecahkan
translationKey: when-rsa-breaks-2026
pubDatetime: 2026-12-02T09:04:00+07:00
draft: false
featured: false
tags: [technology]
---

Pesan diplomatik yang disadap hari ini bisa kehilangan nilainya besok atau memengaruhi perundingan sepuluh tahun mendatang. Jika RSA dapat dipecahkan secara praktis, bisakah pesan itu dibaca? **Tergantung cara kunci enkripsi dibentuk.**

## Bukan kunci untuk segala hal

Koneksi TLS lama yang memakai RSA untuk mengirim kunci dan surel yang dienkripsi dengan kunci RSA bisa terbuka jika rekaman terenkripsi yang diperlukan tersimpan. TLS 1.3 menghapus mekanisme pengiriman kunci RSA. Memecahkan tanda tangan RSA saja tidak memulihkan kunci sesi lama yang dibentuk dengan Diffie–Hellman kurva eliptik sementara (ECDHE), tetapi mengancam autentikasi dan tanda tangan digital.

Komputer kuantum yang cukup kuat untuk menjalankan algoritme Shor akan mengancam RSA dan kriptografi kurva eliptik konvensional. AES-256 dengan kunci yang dilindungi secara independen tidak dipecahkan oleh mekanisme yang sama. Namun, memakai AES-256 tidak otomatis membuat seluruh sistem aman; pembentukan kunci tetap penting.

## Nilai sebuah kerahasiaan

Negara yang diam-diam mencapai terobosan ini bisa memperoleh keunggulan intelijen. Mengungkapkannya akan mendorong lawan bermigrasi sehingga merahasiakannya mungkin rasional. Ini hipotesis mengenai insentif, bukan bukti bahwa suatu negara telah memiliki kemampuan tersebut.

NIST menyebut risiko retrospektif ini kumpulkan sekarang, dekripsi nanti. Standar 2024 mencakup ML-KEM untuk pembentukan kunci serta ML-DSA dan SLH-DSA untuk tanda tangan. Ketiganya dirancang untuk menahan serangan kuantum, bukan dijamin tahan terhadap semua penemuan mendatang.

Pertanyaan praktisnya adalah berapa lama informasi harus dirahasiakan dan berapa lama penggantian kriptografi rentan berlangsung. Inventarisasi dependensi dan prioritaskan rahasia jangka panjang.

---

- [Eric Rescorla, RFC 8446: TLS 1.3 (August 2018), §1.2 and Appendix E.8](https://www.rfc-editor.org/rfc/rfc8446.html)
- [NIST, What Is Post-Quantum Cryptography?](https://www.nist.gov/cybersecurity-and-privacy/what-post-quantum-cryptography)
- [NIST, First three finalized post-quantum standards (13 August 2024)](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards)
