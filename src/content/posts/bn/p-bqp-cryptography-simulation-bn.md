---
title: "P = BQP হলে আসলে কী ভেঙে পড়বে?"
description: "গাণিতিক গুজব, বাস্তব নিরাপত্তা সতর্কতা এবং সিমুলেশন নিয়ে একটি অযৌক্তিক সিদ্ধান্ত।"
lang: bn
slug: p-bqp-cryptography-simulation-bn
translationKey: p-bqp-cryptography-simulation-2026
pubDatetime: 2026-12-05T07:20:00+07:00
draft: false
featured: false
tags: [technology]
---

২০২৬ সালের ৪ ডিসেম্বর ইলন মাস্ক বলেন, আমরা যদি সিমুলেশনে থাকি তবে কোয়ান্টাম কম্পিউটার ক্লাসিক্যাল কম্পিউটারকে ছাড়িয়ে যাবে না। তাঁর উত্তরটি MIT-তে P = BQP প্রমাণিত হওয়ার অযাচাইকৃত গুজব নিয়ে আলোচনার পর আসে। যাচাইয়ের সময় X-এর মূল পোস্ট খোলা যায়নি, তবে উত্তরটি একটি প্রকাশ্য মিররে দেখা গেছে।

## যা নিশ্চিত

২ ডিসেম্বর ONCD, NSA ও CISA জানায় যে অগ্রগামী AI কোম্পানিগুলির কিছু আবিষ্কার বর্তমান ক্রিপ্টোগ্রাফিকে প্রভাবিত করে। তাদের মূল্যায়নে তখনও তা অবিলম্বে ব্যাপক হুমকি ছিল না। NSA জাতীয় নিরাপত্তা ব্যবস্থায় পোস্ট-কোয়ান্টাম ক্রিপ্টোগ্রাফিতে দ্রুত রূপান্তরের আহ্বানও জানায়। কোনো ঘোষণাতেই P = BQP প্রমাণিত হওয়া বা RSA কিংবা ECC ভাঙার কথা নিশ্চিত করা হয়নি। ৫ ডিসেম্বর পর্যন্ত কথিত সমতার প্রকাশ্য প্রমাণ পাওয়া যায়নি।

## সমতার অর্থ

P হলো নির্ধারিত ক্লাসিক্যাল গণনায় বহুপদী সময়ে সমাধানযোগ্য সিদ্ধান্তমূলক সমস্যার শ্রেণি; BQP সীমাবদ্ধ ত্রুটিসহ কোয়ান্টাম গণনার অনুমতি দেয়। P = BQP হলে Shor ১৯৯৫ সালে যে সমস্যাগুলি নিয়ে কাজ করেছিলেন তাদের সিদ্ধান্তমূলক রূপের মাধ্যমে উৎপাদক বিশ্লেষণ ও বিচ্ছিন্ন লগারিদমের জন্য ক্লাসিক্যাল বহুপদী-সময়ের অ্যালগরিদম থাকবে। RSA, উপবৃত্তাকার-বক্ররেখা ক্রিপ্টোগ্রাফি ও সাধারণ Diffie–Hellman-এর কঠিনতার অনুমান বৃহৎ ইনপুটের সীমায় ভেঙে পড়বে। কিন্তু n^100 ধাপও বহুপদী সময় এবং বাস্তব কী আকারে অকেজো হতে পারে।

এই সমতা থেকে P = NP আসে না; AES বা lattice-ভিত্তিক পোস্ট-কোয়ান্টাম পদ্ধতিও আপনা থেকে ভাঙবে না, এবং সব কোয়ান্টাম স্যাম্পলিং দক্ষভাবে ক্লাসিক্যাল গণনায় অনুকরণ করা যায় এমন প্রমাণও হবে না। এটি সিদ্ধান্তমূলক সমস্যায় কোয়ান্টাম গতির একটি প্রধান যুক্তিকে দুর্বল করবে, হার্ডওয়্যারের সব ব্যবহারকে নয়।

## সিমুলেশন কোনো ব্যাখ্যা নয়

বাইরের একটি ক্লাসিক্যাল কম্পিউটার বিপুল ব্যয়ে কোয়ান্টাম মহাবিশ্ব অনুকরণ করতে পারে। তার ভেতরের কোয়ান্টাম কম্পিউটার তখনও ভেতরের ক্লাসিক্যাল কম্পিউটারের চেয়ে দ্রুত হতে পারে। বাইরের সিমুলেটর নিজেই কোয়ান্টাম হতে পারে অথবা ভিন্ন পদার্থবিজ্ঞান মেনে চলতে পারে। মাস্কের ধারণার জন্য তার সম্পদ ও আমাদের গণনার সঙ্গে সম্পর্ক নিয়ে অতিরিক্ত অনুমান প্রয়োজন।

P = BQP বা তার অস্বীকৃতি, কোনোটি থেকেই সিমুলেশনে থাকার সিদ্ধান্ত আসে না।

## বাস্তব করণীয়

AI এই জটিলতা প্রশ্নগুলি না মিটিয়েই বা বড় কোয়ান্টাম কম্পিউটারের অপেক্ষা না করেই দ্রুততর ক্লাসিক্যাল ক্রিপ্টোবিশ্লেষণ আবিষ্কার করতে পারে। এতে রূপান্তরের জরুরিতা বাড়ে, আতঙ্কের কারণ হয় না। ক্রিপ্টোগ্রাফিক নির্ভরতার তালিকা তৈরি করুন, দীর্ঘমেয়াদি গোপন তথ্য রক্ষা করুন এবং NIST-এর ML-KEM, ML-DSA, SLH-DSA-এর মতো মূল্যায়িত মানে উন্নয়নের পরিকল্পনা করুন। এগুলি ভবিষ্যতের সব আবিষ্কারের বিরুদ্ধে নিশ্চয়তা নয়। নিশ্চিত সতর্কতার ভিত্তিতে কাজ করুন; গুজব সম্পর্কে সিদ্ধান্ত স্থগিত রাখুন।

---

- [Elon Musk (@elonmusk), X reply on simulation and quantum computing, 4 December 2026, status 2128761109532287270](https://x.com/elonmusk/status/2128761109532287270) ([mirror](https://nitter.cf/elonmusk/with_replies)).
- [PQprobe, AI Cryptography Rumors: The Response Is Rotation Either Way, 28 November 2026](https://pqprobe.com/blog/ai-cryptography-rumors-rotation).
- [ONCD, NSA and CISA, Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/).
- [NSA, Immediate Transition to Post-Quantum Cryptography, 2 December 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/).
- [Peter W. Shor, Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer, 1995](https://arxiv.org/abs/quant-ph/9508027).
- [NIST, Approval of Three Post-Quantum Cryptography Standards, 13 August 2024](https://csrc.nist.gov/news/2024/postquantum-cryptography-fips-approved).
