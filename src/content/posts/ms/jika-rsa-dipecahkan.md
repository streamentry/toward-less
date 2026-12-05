---
title: "Jika RSA dipecahkan, siapa boleh membaca rahsia masa lalu?"
description: "Risiko pendedahan rahsia lama bergantung pada protokol dan data yang disimpan."
lang: ms
slug: jika-rsa-dipecahkan
translationKey: when-rsa-breaks-2026
pubDatetime: 2026-12-02T09:04:00+07:00
draft: false
featured: false
tags: [technology]
---

Kabel diplomatik yang dipintas hari ini mungkin hilang nilainya esok atau mempengaruhi rundingan sepuluh tahun lagi. Jika RSA dapat dipecahkan secara praktikal, bolehkah kabel itu dibaca? **Ia bergantung pada cara kunci penyulitan diwujudkan.**

## Bukan kunci sejagat

Sambungan TLS lama yang menghantar kunci menggunakan RSA dan e-mel yang disulitkan dengan kunci RSA mungkin terdedah jika rekod tersulit yang diperlukan telah disimpan. TLS 1.3 menghapuskan penghantaran kunci RSA. Memecahkan tandatangan RSA sahaja tidak memulihkan kunci sesi lama yang diwujudkan menggunakan Diffie–Hellman lengkung eliptik sementara (ECDHE), tetapi mengancam pengesahan identiti dan tandatangan digital.

Komputer kuantum yang cukup berkuasa untuk menjalankan algoritma Shor akan mengancam RSA dan kriptografi lengkung eliptik konvensional. AES-256 dengan kunci yang dilindungi secara bebas tidak dipecahkan melalui mekanisme yang sama. Namun penggunaan AES-256 tidak menjamin keselamatan seluruh sistem; cara kunci diwujudkan tetap penting.

## Nilai berdiam diri

Negara yang mencapai kejayaan ini secara rahsia mungkin mendapat kelebihan perisikan. Pendedahan akan mendorong pesaing berpindah sistem, jadi kerahsiaan mungkin rasional. Ini hipotesis tentang insentif, bukan bukti mana-mana negara memiliki keupayaan tersebut.

NIST menamakan risiko ini kumpul sekarang, nyahsulit kemudian. Piawaiannya pada 2024 termasuk ML-KEM untuk mewujudkan kunci serta ML-DSA dan SLH-DSA untuk tandatangan. Piawaian itu direka untuk menahan serangan kuantum, bukan dijamin menahan semua penemuan masa depan.

Soalan praktikal ialah berapa lama maklumat perlu dirahsiakan dan berapa lama penggantian kriptografi yang terdedah akan mengambil masa. Kenal pasti kebergantungan dan utamakan rahsia jangka panjang.

---

- [Eric Rescorla, RFC 8446: TLS 1.3 (August 2018), §1.2 and Appendix E.8](https://www.rfc-editor.org/rfc/rfc8446.html)
- [NIST, What Is Post-Quantum Cryptography?](https://www.nist.gov/cybersecurity-and-privacy/what-post-quantum-cryptography)
- [NIST, First three finalized post-quantum standards (13 August 2024)](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards)
