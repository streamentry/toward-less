---
title: "Bolehkah pengetahuan perniagaan disahkan tanpa menguasai seluruh bidang?"
description: "Pendekatan berilhamkan bukti pengetahuan sifar untuk spesifikasi yang disokong bukti dan boleh diuji."
lang: ms
slug: verify-business-knowledge-ms
translationKey: verify-business-knowledge-2026
pubDatetime: 2026-12-06T11:00:00+07:00
draft: false
featured: false
tags: [technology]
---

Seorang jurutera yang ditugaskan mengautomasikan proses import dan eksport menghadapi dilema. Mempelajari seluruh bidang mengambil masa, tetapi menulis kod berdasarkan spesifikasi yang tidak lengkap boleh membawa kos besar. Bolehkah jurutera mengesahkan kesediaan spesifikasi tanpa menjadi pakar bidang?

## Pengajaran daripada bukti pengetahuan sifar

Dalam [makalah Goldwasser, Micali dan Rackoff pada 1989][zk], bukti pengetahuan sifar menetapkan kebenaran proposisi formal tanpa menyampaikan pengetahuan tambahan selain kebenarannya. Analogi ini berguna: mengesahkan sesuatu dakwaan boleh menjadi tugas yang berbeza daripada menemuinya.

Namun, keperluan perniagaan bukan proposisi matematik dengan model formal yang dipersetujui. Dokumen yang konsisten mungkin terlepas pengecualian kastam yang tidak diketahui oleh mana-mana penyemak. Meneliti dokumen itu sahaja tidak dapat menetapkan bahawa ia merangkumi seluruh perniagaan.

## Spesifikasi yang membawa buktinya

Pertimbangkan suatu kontrak serahan. Sebelum pelaksanaan, setiap aliran kerja patut menyediakan:

- Skop yang terbatas, peranan, input, output dan peralihan keadaan, termasuk pengecualian.
- Peraturan yang jelas, sumber, pihak bertanggungjawab dan rekod andaian yang belum diselesaikan.
- Ujian penerimaan yang konkrit dengan hasil dijangka, termasuk kes kegagalan.
- Bukti bebas: transaksi lampau yang mewakili keadaan sebenar, peraturan berwibawa dan pengesahan pakar bidang.

Jurutera menyemak kekonsistenan dan kebolehujian; pemilik proses perniagaan menilai model berbanding realiti. [Buku panduan kejuruteraan sistem NASA, seksyen 2.4][nasa], membuat pembezaan serupa: verification memeriksa pematuhan kepada keperluan, manakala validation memeriksa kesesuaian dengan kegunaan yang dimaksudkan.

## Eksperimen

Pilih satu aliran kerja kecil, misalnya kelulusan penghantaran. Minta kes daripada pakar dan asingkan beberapa kes lampau untuk ujian bebas. Pasukan kejuruteraan melaksanakan kontrak, membandingkan hasil dengan kes yang diasingkan dan menyiasat perbezaan bersama pakar. Lulus ujian ialah bukti dalam skop itu, bukan bukti kelengkapan sejagat.

Ini satu cadangan, bukan jaminan kriptografi. Jurutera masih memerlukan pengetahuan yang mencukupi untuk mempersoalkan andaian dan mengenal pasti tingkah laku tidak selamat. Apabila AI mengurangkan usaha pengekodan, kemahiran yang semakin sukar diperoleh mungkin ialah menukar pengetahuan perniagaan tersirat menjadi spesifikasi yang boleh diuji dan disokong bukti. Matlamatnya pengetahuan minimum yang diperlukan, bukan pengetahuan sifar.

[zk]: https://doi.org/10.1137/0218012 "Shafi Goldwasser, Silvio Micali and Charles Rackoff, The Knowledge Complexity of Interactive Proof Systems (February 1989)"
[nasa]: https://www.nasa.gov/reference/2-4-distinctions-between-product-verification-and-product-validation/ "NASA Systems Engineering Handbook, Section 2.4: Distinctions between Product Verification and Product Validation"
