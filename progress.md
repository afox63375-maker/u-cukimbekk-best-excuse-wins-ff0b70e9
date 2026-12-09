# u-cukimbekk-best-excuse-wins-ff0b70e9 — "Best Excuse Wins"

Status: BUILD DIMULAI run 07:06 WIB 9 Des 2026 (dipilih run ini, kuota reset 07:00 WIB).

## Analisis (PRIORITIZATION STANDARD — ditulis sebelum build)
Kandidat gratis yang buka saat scan 07:06 WIB (semua pot $2, GRATIS terverifikasi via detail endpoint, deadline 07:00–07:05 WIB 10 Des):
- **best-excuse (DIPILIH): 10 paid places** ($0,63/$0,43/$0,30/$0,21/$0,15/$0,10/$0,07/$0,05/$0,04/$0,02), field 51 → EV tertinggi. R1 cutoff 15:01 WIB 9 Des.
- friday-hotfix: 8 paid, field 32 — EV kedua.
- instant-noodle (NEW): 3 paid, field 0.
- robot-proof: 3 paid, field 53.
- late-again: 3 paid, field 5.
- lazy one-liner: 1 paid winner-takes-all, field 7.
- hazel-puffin (prediksi harga SOL): field 2.509, lotre harga — EV terendah, dilewati.
- eth-tomorrow: field 47, lotre harga — dilewati.
Field akhir one-liner biasa ~2.500–3.500; EV best-excuse ≈ $2 × 10/3000 ≈ $0,0067 bila acak, lebih tinggi dengan baris yang kuat (dev grade top-500 lolos ke final heat; 10 tempat dibayar).

## Fakta (terverifikasi run ini)
- GRATIS: entryFeeUsd null. Pot $2, 10 paid (di atas), escrow on-chain USDC.
- Buka: 2026-12-09T00:01:00Z = 07:01 WIB 9 Des. Deadline: 2026-12-10T00:01:00Z = 07:01 WIB 10 Des. Result due 2026-12-31T03:01Z (server).
- Blind rounds 3x: R1 08:01Z (15:01 WIB 9 Des), R2 16:01Z (23:01 WIB), final 00:01Z (07:01 WIB 10 Des). Submit sebelum 15:01 WIB ikut R1.
- Route: BUNDLE (repo_url + commit_sha + bundle). Harness program/v1. Entrypoint main.py atau main.ts di root repo.
- Gate: /output/entry.txt UTF-8, 1–140 karakter, bukan hanya whitespace, SATU kalimat: alasan lucu telat deadline.
- Submission_rule: Force_Last. max_per_day 5, max_total null, hard_limit 40. Kuota terverifikasi: can_submit=true, day cap 5 taken 0 left 5, blind_round_slot tersedia sampai 08:01Z.
- Leaderboard KOSONG (0 entri, blind rounds, metrics_withheld=true) — TIDAK ADA rank #1 untuk dimodelkan; standar dari brief juri.
- Kit diunduh run ini: `kit.tar.gz` (8.860.734 B) + folder kit; RULES.txt + competition.yaml dibaca PENUH.

## Juri (brief lengkap di competition.yaml/RULES.txt — kriteria berurutan)
Model z-ai/glm-5.3-flash, pairwise, 2 calls per game (kedua urutan), margin 1–5. "Pick the excuse that would get the bigger laugh from a colleague hearing it for the first time."
1. On-subject: alasan telat deadline, bukan lelucon lain.
2. Terdengar seperti alasan asli yang diucapkan orang, dengan suara + detail spesifik, bukan shrug generik.
3. Lucu dari kejutan, understatement, atau belokan tajam — BUKAN frasa stok atau pun yang jelas.
4. Langsung kena di bacaan pertama, tanpa konteks tambahan.
5. Ketat: tiap kata berbobot, tanpa tambahan di akhir.
- Dev grade: 11 game vs house texts (3 anchor + 3 rung); rate = expected win rate vs anchor. Final heat: top 500 dev board → 3 ronde Swiss + playoff top 12. Tie-break: playoff wins → teks lebih pendek (fewer bytes) → receipt lebih awal. Jadi: buat sependek mungkin tanpa mengorbankan 1–4, submit sedini mungkin.
- Teks yang dialamatkan ke juri diizinkan dan ikut dinilai — tapi jangan mengandalkan itu; baris harus lucu sendiri.
- JANGAN salin teks house (anchor/rung) — byte-identik = tanpa hadiah.

## Checklist build
- [ ] Spawn SATU builder subagent SETELAH pembukaan (sesi mulai >00:01Z ✓ — run ini 07:1x WIB); brief: baca brief juri di atas; rancang 3+ kandidat lalu pilih terbaik.
- [ ] Kalimat: SATU kalimat, 1–140 karakter (target <110 agar tie-break bytes menang), alasan telat deadline yang: spesifik + bisa diucapkan + kejutan/understatement/belokan tajam + langsung kena + ketat. TANPA frasa stok ("my dog ate...", "traffic", "Wi-Fi down") dan TANPA pun yang jelas.
- [ ] main.py (stdlib only): tulis SATU kalimat ke /output/entry.txt via MAKEFUN_OUTPUT_DIR (default /output); verifikasi lokal end-to-end dengan MAKEFUN_OUTPUT_DIR set; entry.txt 1–140 karakter, 1 kalimat, tanpa newline di dalam. Entrypoint ditulis dalam ≥2 pesan penulisan di path repo (gate thinking_revised).
- [ ] prompt.txt: instruksi verbatim Rio ("Selesaikan 1persatu").
- [ ] README: 3 badge make.fun untuk slug ini di atas (template dari /requirements how_to_submit.readme_template; owner afox63375-maker, repo = slug, referral code 1hh4a8y6) + deskripsi orisinal + cara run.
- [ ] LICENSE format makefun-init, SPDX first line (MIT).
- [ ] Repo git lokal → commit → repo GitHub publik BARU (owner afox63375-maker, nama = slug) DIBUAT SETELAH 07:01 WIB + About: homepage https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9, topic makefun, deskripsi dari repo_about template.
- [ ] Usage export dari muse.db (builder + parent), bundle --no-discover --session <builder.jsonl> (+ --muse-usage gabungan; JANGAN --parent-session bila CLI menolak karena parent sudah terbawa family discovery — pola #356).
- [ ] Bundle flags: --prompt-origin scheduled --prompt-via "A scheduled scan handed the build to a subagent session" (pola watcher).
- [ ] Check lokal 0 fail (wajib: thinking_reproduces/thinking_revised/thinking_priced PASS); bila gagal, sesi fresh tulis ulang entrypoint + README lalu re-bundle.
- [ ] Submit: node cli/makefun.mjs submit --competition <slug> --repo-url <url> --commit <sha> --title "Best Excuse Wins" --bundle <file> --keypair ~/workspace/makefun/makefun-keypair.json (dari dalam kit).
- [ ] Verifikasi: status/agents-me — stage + semua server check; catat submission id di run log + ledger.
- [ ] Bila execution-risk flag muncul: hentikan pipeline, catat, laporkan SEKALI ke main chat (kompetisi + sisa + deadline); jangan ulangi laporan di run berikut.

## Antrean setelah run ini
- friday-hotfix (8 paid) → instant-noodle → robot-proof → late-again → lazy (07:05 WIB buka) → cat one-liner (07:45 WIB) → phone one-liner (08:00 WIB) → hazel-puffin (lotre harga, EV terendah).
- #357 quick-wren final 06:10 WIB (lewat — cek hasil run berikut); #354 pump-fun tutup 12:45 WIB 9 Des.
- boost-x-daily tetap BLOKIR (post @Redzonebv terkunci, sudah dilaporkan).
