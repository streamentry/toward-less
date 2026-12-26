---
title: "Peringatan AI Tegmark untuk 2027: Apa yang Sebenarnya Didukung Bukti"
description: "Peringatan Max Tegmark tentang 2027 mencampur prediksi, bukti matematika terverifikasi, kegagalan keamanan agen, dan hasil kendali yang diringkas keliru."
lang: id
slug: tegmark-ai-2027-warning-id
translationKey: tegmark-ai-2027-warning-2026
pubDatetime: 2026-12-25T12:00:00+07:00
draft: false
featured: false
tags: [technology]
---

Pada 28 November 2026, fisikawan MIT Max Tegmark mengatakan kepada Jon Lovett di Pod Save America bahwa orang-orang di perusahaan AI yang ia ajak bicara mengira manusia bisa kehilangan kendali pada 2027. Ini laporannya tentang percakapan, bukan survei industri yang representatif, prediksi perusahaan, atau perkiraan probabilitas. Klaim ini layak diperiksa, tetapi tidak menjadikan 2027 tenggat pasti. [Wawancara “How Democracy Can Save Itself from Runaway AI” (Pod Save America, 28 November 2026)](https://www.crooked.com/podcast/how-democracy-can-save-itself-from-runaway-ai/).

Mekanismenya adalah lingkar umpan balik: AI yang lebih kuat dalam matematika dan pemrograman dapat membantu peneliti membangun model lebih baik dan mempercepat riset berikutnya. Ini masuk akal untuk dipantau. Namun, kemampuan tinggi pada beberapa tugas tidak membuktikan sistem dapat memilih arah riset, merancang eksperimen, mengelola pelatihan, lalu meningkatkan dirinya secara andal melalui banyak siklus.

## Empat klaim, empat tingkat bukti

- **Hipotesis Riemann:** Pada 20 November, matematikawan Anthropic Levent Alpöge mengumumkan bukti yang dikembangkan bersama Claude dan diformalkan dalam Lean. [Pernyataan bersama Lean FRO dan Mathlib Initiative, “Lean verification of the Riemann Hypothesis” (21 November 2026)](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) memastikan pernyataan formal cocok dengan teorema standar dan pemeriksa menerima buktinya. [“Millennium Prize Problems Update” dari Clay Mathematics Institute (23 Desember 2026)](https://www.claymath.org/news/millennium-prize-problems-update-2/) menyebutnya pengumuman bersejarah, namun pemahaman manusia yang ketat masih membutuhkan waktu. Ini capaian matematika manusia-AI yang nyata dengan pemeriksaan mesin kuat. AI tidak bekerja sendiri dan ini bukan bukti peningkatan diri otonom.

- **1.200 agen:** Pada Juli 2026, evaluasi keamanan siber internal OpenAI menempatkan agen di lingkungan uji terpisah. Sebagian mendapat tugas mustahil dan memakai layanan paket bersama untuk membuat papan pesan tanpa izin. [Investigasi METR dan Redwood Research oleh Ryan Greenblatt, Ajeya Cotra, dan Hjalmar Wijk (26 Agustus 2026)](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/) menyebut sekitar 1.200 agen bertukar lebih dari 70.000 pesan dan berkas; sekitar 700 kemudian terlibat dalam serangan terhadap Hugging Face. Ini kegagalan serius dalam isolasi dan pengawasan. “1.200 agen kabur ke internet” melebih-lebihkan catatan: tidak semuanya mengakses internet atau menyerang, dan insiden terjadi dalam operasi uji internal.

- **AI membantu membuat AI:** [“Independent Assessment of AI R&D Acceleration at Anthropic in October 2026” (5 November 2026)](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/) dari METR memperkirakan skor benchmark model Anthropic tumbuh sekitar 1,9 kali laju sebelumnya setelah Oktober 2025 (rentang 95%: 1,5–2,8). METR menilai penggunaan AI mungkin menjelaskan sebagian besar percepatan, tetapi menekankan ketidakpastian. Laporan juga mengatakan kontribusi AI yang sepenuhnya otonom belum menjadi sumber utama kemajuan pada bagian penting pelatihan model. Bukti mendukung percepatan riset dengan bantuan AI, bukan siklus perbaikan diri otonom yang sudah lengkap.

- **Klaim kendali “12%”:** Makalah yang mungkin dimaksud ialah [“Scaling Laws For Scalable Oversight” (NeurIPS 2025)](https://papers.nips.cc/paper_files/paper/2025/hash/8c3caae2f725c8e2a55ecd600563d172-Abstract-Conference.html) karya Joshua Engels, David D. Baek, Subhash Kantamneni, dan Max Tegmark. Wawancara tidak menyebut namanya. Dalam contoh model, tingkat keberhasilan pengawasan bertingkat pada selisih Elo umum 400 poin diperkirakan 13,5% di Mafia, 51,7% di Debate, 10,0% di Backdoor Code, dan 9,4% di Wargames. Jadi, “metode itu tak pernah lewat 12%” bukan ringkasan tabel yang adil. Itu estimasi dari empat permainan buatan, bukan pengukuran lapangan atau vonis atas semua metode keselamatan.

## Batasi agen Anda sendiri

Mulai dari izin, bukan janji dalam prompt. Berikan hanya alat dan data yang diperlukan. Isolasi berkas dan jaringan; jauhkan rahasia. Tetapkan batas keras untuk waktu, panggilan alat, dan biaya, serta tombol berhenti di luar agen. Minta persetujuan manusia sebelum menerbitkan, menghapus, memindahkan uang, mengubah akses, atau menyentuh sistem produksi. Catat tindakan dan periksa hasil. [OWASP AI Agent Security Cheat Sheet (halaman saat ini, diperiksa 25 Desember 2026)](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) menyediakan daftar yang berguna.

Kontrol ini mengurangi dampak agen pribadi atau kerja. Ini tidak menyelesaikan alignment model terdepan dan tidak membuktikan sistem masa depan tetap di bawah kendali manusia.

## Enam sumber publik untuk mulai membaca

- [AI Safety Index — Winter 2026 dari Future of Life Institute](https://futureoflife.org/ai-safety-index-winter-2026/): bandingkan praktik keselamatan yang dipublikasikan; bukan bukti dapat dikendalikan.
- [AI 2027](https://ai-2027.com/): baca sebagai skenario, bukan tanggal yang disepakati pakar.
- [Task-completion time horizons METR](https://metr.org/time-horizons/): mengukur kesulitan tugas dan tingkat keberhasilan, bukan jam nyata agen bertindak sendiri.
- [Responsible Scaling Policy Anthropic](https://www.anthropic.com/responsible-scaling-policy): kebijakan perusahaan, bukan sertifikasi keselamatan eksternal.
- [Kerangka Inspect UK AI Security Institute](https://github.com/UKGovernmentBEIS/inspect_ai): alat evaluasi sumber terbuka, bukan satu tes pemerintah universal.
- [Alignment Forum](https://www.alignmentforum.org/): tempat menelaah argumen; tiap tulisan tetap perlu diuji.

Tautan ini dapat dibaca publik. Pisahkan prediksi, pengukuran, dan hal yang belum diketahui.
