---
title: "Jika P = BQP, apakah yang sebenarnya akan runtuh?"
description: "Khabar angin matematik, amaran keselamatan sebenar dan kesimpulan yang tidak berasas tentang simulasi."
lang: ms
slug: p-bqp-kriptografi-dan-simulasi-ms
translationKey: p-bqp-cryptography-simulation-2026
pubDatetime: 2026-12-05T07:20:00+07:00
draft: false
featured: false
tags: [technology]
---

Pada 4 Disember 2026, Elon Musk mencadangkan bahawa komputer kuantum tidak akan mengatasi komputer klasik jika kita hidup dalam simulasi. Balasannya muncul dalam perbincangan tentang khabar angin belum disahkan bahawa MIT telah membuktikan P = BQP. Catatan asal di X tidak dapat diakses semasa semakan, tetapi balasan tersebut kelihatan dalam salinan cermin awam.

## Perkara yang disahkan

Pada 2 Disember, ONCD, NSA dan CISA mengumumkan bahawa syarikat AI termaju telah mendedahkan penemuan yang menjejaskan sebahagian kriptografi sedia ada. Penilaian mereka mendapati ia belum menjadi ancaman segera dan meluas. NSA turut menggesa sistem keselamatan negara mempercepat peralihan kepada kriptografi pascakuantum. Tiada pengumuman mengesahkan bukti P = BQP atau pemecahan RSA atau ECC. Setakat 5 Disember, tiada bukti awam bagi persamaan tersebut ditemui.

## Maksud persamaan

P merangkumi masalah keputusan yang boleh diselesaikan dalam masa polinomial klasik deterministik; BQP membenarkan pengiraan kuantum dengan ralat terbatas. Jika P = BQP, algoritma klasik masa polinomial akan wujud untuk pemfaktoran dan logaritma diskret melalui versi keputusan bagi masalah yang dikaji Shor pada 1995. Andaian kesukaran RSA, kriptografi lengkung eliptik dan Diffie–Hellman konvensional akan gagal secara asimptotik. Namun masa polinomial tidak semestinya praktikal: n^100 langkah mungkin tidak berguna pada saiz kunci sebenar.

Persamaan itu tidak membayangkan P = NP, tidak secara automatik memecahkan AES atau skim pascakuantum berasaskan kekisi, dan tidak membuktikan semua tugas pensampelan kuantum boleh disimulasikan secara klasik dengan cekap. Ia melemahkan hujah utama tentang kelebihan kelajuan kuantum bagi masalah keputusan, bukan semua kegunaan perkakasan kuantum.

## Simulasi bukan penjelasan

Komputer klasik luar boleh mensimulasikan alam semesta kuantum dengan kos yang amat besar. Komputer kuantum di dalamnya masih boleh mengatasi komputer klasik dalaman. Simulator luar mungkin sendiri bersifat kuantum atau mengikut fizik yang berlainan. Intuisi Musk memerlukan andaian tambahan tentang sumber simulator dan hubungannya dengan pengiraan kita.

P = BQP mahupun penafiannya tidak menentukan sama ada kita hidup dalam simulasi.

## Kesan praktikal

AI boleh menemui algoritma kriptoanalisis klasik yang lebih pantas tanpa menyelesaikan persoalan kerumitan tersebut atau menunggu komputer kuantum besar. Ini menjadikan peralihan lebih mendesak, bukan alasan untuk panik. Inventorikan kebergantungan kriptografi, lindungi rahsia jangka panjang dan rancang naik taraf menggunakan piawaian dinilai seperti ML-KEM, ML-DSA dan SLH-DSA NIST. Ia bukan jaminan terhadap semua penemuan masa hadapan. Bertindak mengikut amaran disahkan; tangguhkan penilaian terhadap khabar angin.

---

- [Elon Musk (@elonmusk), X reply on simulation and quantum computing, 4 December 2026, status 2128761109532287270](https://x.com/elonmusk/status/2128761109532287270) ([mirror](https://nitter.cf/elonmusk/with_replies)).
- [PQprobe, AI Cryptography Rumors: The Response Is Rotation Either Way, 28 November 2026](https://pqprobe.com/blog/ai-cryptography-rumors-rotation).
- [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/).
- [NSA, Immediate Transition to Post-Quantum Cryptography, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/).
- [Peter W. Shor, Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer, 1995](https://arxiv.org/abs/quant-ph/9508027).
- [NIST, Approval of Three Post-Quantum Cryptography Standards, 13 August 2024](https://csrc.nist.gov/news/2024/postquantum-cryptography-fips-approved).
