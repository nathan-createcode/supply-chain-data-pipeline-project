Dokumen ini mencatat kondisi data mentah di schema `bronze` sebelum dibersihkan menjadi schema `silver`. Setiap temuan menjadi dasar aturan pembersihan.

## Cara membaca dokumen ini

- **Bronze:** data mentah yang dimuat dari berkas CSV dataset Olist. Semua kolom data bertipe teks (`text`).
- **Silver:** hasil pembersihan Bronze. Di Silver, teks dirapikan dan kolom diubah ke tipe data yang sesuai.
- **Standar Silver:** daftar aturan pembersihan yang direncanakan sebelum profiling. Temuan yang bertentangan dengan daftar itu dicatat di bagian "Keputusan yang mengubah standar Silver".
- **Nilai mentah:** hasil hitungan langsung dari Bronze, sebelum teks dirapikan.
- **Kosong:** nilai NULL, string kosong, atau teks yang hanya berisi spasi, tab, atau baris baru. Dihitung setelah spasi, tab, dan baris baru di ujung teks dibuang.
- **Dibiarkan NULL:** nilai kosong tidak diganti dengan nilai bawaan di Silver.
- **Kunci:** kolom (atau pasangan kolom) yang membedakan satu baris dari baris lain di tabel itu.
- **Duplikat persis:** baris yang seluruh kolom datanya sama.
- **Gagal pola:** nilai tidak kosong yang bentuknya tidak sesuai dengan bentuk yang dibutuhkan untuk tipe tujuannya. Nilai seperti itu menjadi NULL saat dikonversi. Hanya nilai tidak kosong yang diperiksa. Bentuk yang dianggap benar:
  - **Bilangan bulat:** angka tanpa pecahan, boleh diawali tanda minus, boleh berakhiran `.0`. Benar: `7`, `-3`, `58.0`. Salah: `7.5`, `+5`, `abc`.
  - **Bilangan desimal:** angka dengan atau tanpa pecahan, boleh diawali tanda minus. Benar: `129.90`, `7`, `-3.5`. Salah: `12,5` (memakai koma), `.5`, `abc`.
  - **Waktu:** format `YYYY-MM-DD HH:MM:SS`. Benar: `2017-10-02 10:56:33`. Salah: `2017-10-02T10:56:33`, `bukan tanggal`.

# Profiling Data Bronze

Catatan temuan profiling sebelum model Silver ditulis. Hasil diisi di langkah 6.2.

## customers

- **Jumlah baris:** 99441
- **Keunikan kunci:** unik; 99441 baris = 99441 `customer_id` berbeda (nilai mentah)
- **NULL/kosong per kolom:** tidak ada; kelima kolom (`customer_id`, `customer_unique_id`, `customer_zip_code_prefix`, `customer_city`, `customer_state`) masing-masing 0 dari 99441 baris
- **Format tidak valid:** tidak berlaku; kelima kolom tetap berupa teks di Silver, sehingga tidak ada konversi tipe yang perlu diperiksa
- **Nilai kategorikal:** `customer_state` (kode negara bagian Brasil) punya 27 nilai berbeda, semuanya dua huruf kapital, tanpa nilai kosong. Terbanyak SP (41746), RJ (12852), MG (11635); tersedikit RR (46), AP (68), AC (81)
- **Anomali:** tidak ditemukan dalam pemeriksaan yang dilakukan (jumlah baris, keunikan kunci, nilai kosong, dan variasi penulisan)
- **Keputusan:** kunci `customer_id`. Teks dirapikan (spasi di ujung dibuang, string kosong menjadi NULL, nama kota huruf kecil, kode negara bagian huruf kapital). Tidak ada penyimpangan dari Standar Silver
- **Diperiksa untuk spasi atau tab di ujung dan variasi huruf besar-kecil:** `customer_state` dan `customer_city` (4119 kota berbeda) masing-masing 0 baris yang berbeda dari versi tanpa spasi ujungnya, dan jumlah nilai berbeda tidak berubah setelah huruf diseragamkan menjadi huruf kecil, sehingga tidak ada variasi

## sellers

- **Jumlah baris:** 3095
- **Keunikan kunci:** unik; 3095 baris = 3095 `seller_id` berbeda (nilai mentah)
- **NULL/kosong per kolom:** tidak ada; keempat kolom (`seller_id`, `seller_city`, `seller_state`, `seller_zip_code_prefix`) masing-masing 0 dari 3095 baris
- **Format tidak valid:** tidak berlaku; keempat kolom tetap berupa teks di Silver, sehingga tidak ada konversi tipe yang perlu diperiksa
- **Nilai kategorikal:** `seller_state` (kode negara bagian Brasil) punya 23 nilai berbeda, semuanya dua huruf kapital, tanpa nilai kosong. Terbanyak SP (1849), PR (349), MG (244). Empat kode yang ada di tabel pelanggan tidak muncul di sini: AL, TO, AP, RR
- **Anomali:** tidak ditemukan dalam pemeriksaan yang dilakukan (jumlah baris, keunikan kunci, nilai kosong, dan variasi penulisan)
- **Keputusan:** kunci `seller_id`. Teks dirapikan dengan cara yang sama seperti tabel customers. Tidak ada penyimpangan dari Standar Silver
- **Diperiksa untuk spasi atau tab di ujung dan variasi huruf besar-kecil:** `seller_state` dan `seller_city` (611 kota berbeda) masing-masing 0 baris yang berbeda dari versi tanpa spasi ujungnya, dan jumlah nilai berbeda tidak berubah setelah huruf diseragamkan menjadi huruf kecil, sehingga tidak ada variasi

## products

- **Jumlah baris:** 32951
- **Keunikan kunci:** unik; 32951 baris = 32951 `product_id` berbeda (nilai mentah)
- **NULL/kosong per kolom:** `product_id` 0. `product_category_name`, `product_name_lenght`, `product_description_lenght`, dan `product_photos_qty` masing-masing 610 dari 32951 baris (sekitar 1,9%). `product_weight_g`, `product_length_cm`, `product_height_cm`, dan `product_width_cm` masing-masing 2. Nilai kosong ini dibiarkan NULL di Silver
- **Format tidak valid:** tujuh kolom yang akan dikonversi ke bilangan bulat (`product_name_lenght`, `product_description_lenght`, `product_photos_qty`, `product_weight_g`, `product_length_cm`, `product_height_cm`, `product_width_cm`; ejaan `lenght` mengikuti nama kolom di Bronze) masing-masing 0 nilai gagal pola dari 32951 baris. Tidak ada nilai berakhiran `.0` (misalnya `58.0`); semua nilai tidak kosong berupa angka tanpa pecahan
- **Nilai kategorikal:** `product_category_name` punya 73 nilai berbeda ditambah 610 baris kosong. Semua nilai berhuruf kecil dengan garis bawah. Terbanyak `cama_mesa_banho` (3029), `esporte_lazer` (2867), `moveis_decoracao` (2657); tersedikit `cds_dvds_musicais` (1). Ada pasangan nama mirip yang merupakan kategori berbeda, bukan variasi penulisan: `eletrodomesticos` dengan `eletrodomesticos_2`, dan `casa_conforto` dengan `casa_conforto_2`. Karena kategori produk (73) lebih banyak dari baris tabel terjemahan (71), minimal 2 kategori tidak punya terjemahan; nama pastinya diperiksa terpisah
- **Anomali:** dua kategori produk tidak punya terjemahan di tabel terjemahan: `portateis_cozinha_e_preparadores_de_alimentos` (10 produk) dan `pc_gamer` (3 produk), total 13 produk. Selain itu, 610 produk tidak punya kategori sama sekali (kosong) dan tidak dihitung sebagai "tanpa terjemahan"
- **Keputusan:** kunci `product_id`. Dua kolom yang salah eja diganti namanya: `product_name_lenght` menjadi `product_name_length` dan `product_description_lenght` menjadi `product_description_length`. Tujuh kolom bilangan bulat dikonversi tanpa penanganan khusus. Nilai kosong dibiarkan NULL. Tidak ada penyimpangan dari Standar Silver
- **Diperiksa untuk spasi atau tab di ujung dan variasi huruf besar-kecil:** `product_category_name` 0 baris yang berbeda dari versi tanpa spasi ujungnya, dan tetap 73 nilai berbeda setelah huruf diseragamkan, sehingga tidak ada variasi

## product_category_translation

- **Jumlah baris:** 71
- **Keunikan kunci:** unik; 71 baris = 71 `product_category_name` berbeda (nilai mentah)
- **NULL/kosong per kolom:** tidak ada; `product_category_name` dan `product_category_name_english` masing-masing 0 dari 71 baris
- **Format tidak valid:** tidak berlaku; kedua kolom berupa teks dan tetap teks di Silver
- **Nilai kategorikal:** tidak ada pemeriksaan nilai berbeda untuk tabel ini; isinya 71 nama kategori yang masing-masing muncul sekali (lihat baris keunikan kunci)
- **Anomali:**  tidak ada. Seluruh 71 kategori terpakai oleh produk; tidak ada baris terjemahan yang tidak dipakai
- **Keputusan:** kunci `product_category_name`. Tidak ada penyimpangan dari Standar Silver
- **Diperiksa untuk spasi atau tab di ujung dan variasi huruf besar-kecil:** `product_category_name` dan `product_category_name_english` masing-masing 0 baris yang berbeda dari versi tanpa spasi ujungnya, dan masing-masing tetap 71 nilai berbeda setelah huruf diseragamkan, sehingga tidak ada variasi

## orders

- **Jumlah baris:** 99441
- **Keunikan kunci:** unik; 99441 baris = 99441 `order_id` berbeda (nilai mentah)
- **NULL/kosong per kolom:** `order_id`, `customer_id`, `order_status`, `order_purchase_timestamp`, dan `order_estimated_delivery_date` 0. `order_approved_at` 160, `order_delivered_carrier_date` 1783, `order_delivered_customer_date` 2965, dari 99441 baris. Nilai kosong ini dibiarkan NULL di Silver
- **Format tidak valid:** kelima kolom waktu (`order_purchase_timestamp`, `order_approved_at`, `order_delivered_carrier_date`, `order_delivered_customer_date`, `order_estimated_delivery_date`) masing-masing 0 nilai gagal pola waktu dari 99441 baris. Semua nilai tidak kosong juga berhasil dikonversi ke tipe waktu tanpa error (99441, 99281, 97658, 96476, dan 99441 nilai, berurutan sesuai daftar kolom), sehingga tidak ada tanggal yang bentuknya benar tetapi mustahil (misalnya bulan 13)
- **Nilai kategorikal:** `order_status` punya 8 nilai, semuanya huruf kecil, tanpa nilai kosong: `delivered` 96478, `shipped` 1107, `canceled` 625, `unavailable` 609, `invoiced` 314, `processing` 301, `created` 5, `approved` 2
- **Anomali:** tidak ada kunci asing yatim: 0 baris `customer_id` tanpa induk di tabel customers (nilai mentah). Urutan waktu, dihitung hanya pada baris yang kedua waktunya terisi: `order_approved_at` lebih awal dari `order_purchase_timestamp` 0 baris; `order_delivered_carrier_date` lebih awal dari `order_approved_at` 1359 baris (sekitar 1,4% dari 99441); `order_delivered_customer_date` lebih awal dari `order_delivered_carrier_date` 23 baris; `order_delivered_customer_date` lebih awal dari `order_purchase_timestamp` 0 baris; `order_estimated_delivery_date` lebih awal dari `order_purchase_timestamp` 0 baris. Baris yang melanggar urutan tidak dibuang, hanya ditandai; jumlah baris bertanda antara 1359 dan 1382 tergantung tumpang tindih kedua pelanggaran.
Di tabel Silver, 1382 pesanan ditandai has_timestamp_anomaly bernilai benar, yaitu pesanan yang urutan waktunya tidak masuk akal: 1359 diserahkan ke kurir sebelum disetujui, dan 23 diterima pelanggan sebelum diserahkan ke kurir.
- **Keputusan:** kunci `order_id`. Lima kolom waktu dikonversi ke tipe waktu tanpa zona (dianggap waktu Brasil). Pesanan yang melanggar urutan waktu ditandai oleh kolom penanda anomali, tidak dibuang (aturannya ada di bagian keputusan di bawah). Nilai kosong dibiarkan NULL. Tidak ada penyimpangan dari Standar Silver
- **Diperiksa untuk spasi atau tab di ujung dan variasi huruf besar-kecil:** `order_status` 0 baris yang berbeda dari versi tanpa spasi ujungnya, dan tetap 8 nilai berbeda setelah huruf diseragamkan, sehingga tidak ada variasi

## order_items

- **Jumlah baris:** 112650
- **Keunikan kunci:** unik; 112650 baris = 112650 pasangan `(order_id, order_item_id)` berbeda (nilai mentah)
- **NULL/kosong per kolom:** tidak ada; ketujuh kolom data (`order_id`, `order_item_id`, `product_id`, `seller_id`, `shipping_limit_date`, `price`, `freight_value`) masing-masing 0 dari 112650 baris
- **Format tidak valid:** 0 nilai gagal pola, dari 112650 baris, pada empat kolom yang akan dikonversi: `order_item_id` (bilangan bulat), `price` dan `freight_value` (bilangan desimal), serta `shipping_limit_date` (waktu). Seluruh 112650 nilai `shipping_limit_date` juga berhasil dikonversi ke tipe waktu tanpa error, sehingga tidak ada tanggal mustahil
- **Nilai kategorikal:** tidak ada kolom kategorikal di tabel ini
- **Anomali:** tidak ada kunci asing yatim: 0 baris tanpa induk untuk `order_id` (terhadap tabel orders), `product_id` (terhadap tabel products), dan `seller_id` (terhadap tabel sellers), diperiksa dengan nilai mentah
- **Keputusan:** kunci pasangan (`order_id`, `order_item_id`). `order_item_id` menjadi bilangan bulat; `price` dan `freight_value` menjadi bilangan desimal dengan dua angka di belakang koma; `shipping_limit_date` menjadi waktu tanpa zona. Tidak ada penyimpangan dari Standar Silver

## order_payments

- **Jumlah baris:** 103886
- **Keunikan kunci:** unik; 103886 baris = 103886 pasangan `(order_id, payment_sequential)` berbeda (nilai mentah)
- **NULL/kosong per kolom:** tidak ada; kelima kolom data (`order_id`, `payment_sequential`, `payment_type`, `payment_installments`, `payment_value`) masing-masing 0 dari 103886 baris
- **Format tidak valid:** 0 nilai gagal pola, dari 103886 baris, pada tiga kolom yang akan dikonversi: `payment_sequential` dan `payment_installments` (bilangan bulat) serta `payment_value` (bilangan desimal)
- **Nilai kategorikal:** `payment_type` punya 5 nilai, semuanya huruf kecil, tanpa nilai kosong: `credit_card` 76795, `boleto` 19784, `voucher` 5775, `debit_card` 1529, `not_defined` 3. Nilai `not_defined` adalah nilai nyata di data, bukan kosong
- **Anomali:** tidak ada kunci asing yatim: 0 baris `order_id` tanpa induk di tabel orders, diperiksa dengan nilai mentah
- **Keputusan:** kunci pasangan (`order_id`, `payment_sequential`). `payment_sequential` dan `payment_installments` menjadi bilangan bulat; `payment_value` menjadi bilangan desimal dengan dua angka di belakang koma. Nilai `not_defined` pada `payment_type` dipertahankan sebagai nilai sah. Tidak ada penyimpangan dari Standar Silver
- **Diperiksa untuk spasi atau tab di ujung dan variasi huruf besar-kecil:** `payment_type` 0 baris yang berbeda dari versi tanpa spasi ujungnya, dan tetap 5 nilai berbeda setelah huruf diseragamkan, sehingga tidak ada variasi

## order_reviews

- **Jumlah baris:** 99224
- **Keunikan kunci:** `review_id` saja tidak unik (98410 nilai berbeda dari 99224 baris); pasangan (`review_id`, `order_id`) unik (99224 pasangan berbeda), sehingga kunci tabel ini adalah pasangan tersebut (nilai mentah)
- **NULL/kosong per kolom:** `review_id`, `order_id`, `review_score`, `review_creation_date`, dan `review_answer_timestamp` 0. `review_comment_title` 87658 (sekitar 88,3%) dan `review_comment_message` 58274 (sekitar 58,7%) dari 99224 baris. Nilai kosong ini dibiarkan NULL di Silver. Karena `review_id` tidak pernah kosong, selisih antara jumlah baris (99224) dan jumlah `review_id` berbeda (98410) berasal dari `review_id` yang muncul lebih dari sekali
- **Format tidak valid:** 0 nilai gagal pola, dari 99224 baris, pada tiga kolom yang akan dikonversi: `review_score` (bilangan bulat) serta `review_creation_date` dan `review_answer_timestamp` (waktu). Seluruh 99224 nilai pada masing-masing kolom waktu juga berhasil dikonversi tanpa error, sehingga tidak ada tanggal mustahil
- **Nilai kategorikal:** `review_score` hanya bernilai 1 sampai 5 (tidak ada nilai lain): 5 sebanyak 57328, 4 sebanyak 19142, 1 sebanyak 11424, 3 sebanyak 8179, 2 sebanyak 3151
- **Anomali:** tidak ada kunci asing yatim: 0 baris `order_id` tanpa induk di tabel orders, diperiksa dengan nilai mentah
- **Keputusan:** kunci pasangan (`review_id`, `order_id`), terbukti unik. `review_score` menjadi bilangan bulat; dua kolom waktu dikonversi ke tipe waktu tanpa zona; komentar hanya dirapikan di ujung teks dan yang kosong menjadi NULL. Tidak ada penyimpangan dari Standar Silver

## geolocation

- **Jumlah baris:** 1000163
- **Keunikan kunci:** tidak ada kunci alami. Dari 5 kolom data (`geolocation_zip_code_prefix`, `_lat`, `_lng`, `_city`, `_state`) hanya 738332 baris unik; 261831 baris adalah duplikat persis. `_source_file` dan `_ingested_at` bernilai tunggal sehingga tidak memengaruhi hitungan (nilai mentah)
- **NULL/kosong per kolom:** tidak ada; kelima kolom data masing-masing 0 dari 1000163 baris
- **Format tidak valid:** `geolocation_lat` dan `geolocation_lng` masing-masing 0 nilai gagal pola bilangan desimal dari 1000163 baris. Aturan konversi koordinat ke tipe `double precision` belum ditentukan; diputuskan saat model Silver ditulis
- **Nilai kategorikal:** `geolocation_state` (kode negara bagian Brasil) punya 27 nilai berbeda, semuanya dua huruf kapital, tanpa nilai kosong. Terbanyak SP (404268), MG (126336), RJ (121169); tersedikit RR (646)
- **Anomali:** 261831 dari 1000163 baris adalah duplikat persis (738332 baris unik pada lima kolom data, dihitung pada nilai mentah). Satu kode pos punya banyak titik koordinat (19015 kode pos berbeda untuk 738332 baris unik); wajar karena kolomnya hanya awalan kode pos. Satu baris kota tertulis `salvador ` dengan spasi di belakang.
Di tabel Silver, jumlah baris menjadi 738332 dari 1000163 baris mentah. Sebanyak 261831 baris yang merupakan duplikat persis dibuang, dan tiap baris yang tersisa memiliki kunci pengganti geolocation_sk yang unik.
- **Keputusan:** duplikat persis dibuang di Silver, dan setiap baris diberi kunci buatan `geolocation_sk` (hasil hash dari kolom yang sudah dirapikan). Karena kunci dibuat dari nilai yang sudah dirapikan, duplikat dihitung dan dibuang setelah nama kota dirapikan (spasi di ujung dibuang, semua huruf menjadi huruf kecil). Dampak pada data ini kecil: hanya 1 baris kota berspasi (`salvador `) yang bisa menjadi duplikat baru, dan hanya jika kolom lainnya sama dengan salah satu baris `salvador`
- **Diperiksa untuk spasi atau tab di ujung dan variasi huruf besar-kecil:** `geolocation_state` 0 baris yang berbeda dari versi tanpa spasi ujungnya dan tetap 27 nilai berbeda. `geolocation_city` punya 1 baris dengan spasi di ujung (`salvador ` dengan satu spasi di belakang, sedangkan baris lain menulis `salvador`), sehingga jumlah nilai berbeda turun dari 8011 menjadi 8010 setelah dirapikan. Tidak ditemukan variasi huruf besar-kecil pada kolom kota

## Keputusan yang mengubah standar Silver

Tidak ada temuan yang bertentangan dengan Standar Silver. Temuan berikut menambah rincian pelaksanaan dan menjadi dasar keputusan di tahap pembuatan model:

1. **Kunci order_reviews:** kunci tabel ini adalah pasangan (`review_id`, `order_id`), sesuai Standar Silver. `review_id` saja tidak unik: 98410 nilai berbeda dari 99224 baris, dan selisih 814 berasal dari `review_id` yang muncul lebih dari sekali (bukan dari nilai kosong).
2. **Duplikat geolocation:** 261831 dari 1000163 baris adalah duplikat persis (738332 baris unik, dihitung pada nilai mentah). Duplikat dibuang setelah nama kota dirapikan, karena kunci buatan `geolocation_sk` dibuat dari nilai yang sudah dirapikan.
3. **Penanda anomali waktu di orders (usulan):** sebuah pesanan ditandai anomali bila salah satu dari lima urutan waktu terlanggar. Saat ini hanya dua yang terjadi: `order_delivered_carrier_date` lebih awal dari `order_approved_at` (1359 baris) dan `order_delivered_customer_date` lebih awal dari `order_delivered_carrier_date` (23 baris). Tiga lainnya saat ini 0 baris: `order_approved_at` sebelum `order_purchase_timestamp`, `order_delivered_customer_date` sebelum `order_purchase_timestamp`, dan `order_estimated_delivery_date` sebelum `order_purchase_timestamp`. Baris bertanda tetap dipertahankan.
4. **Nilai kosong tetap NULL:** tidak diganti nilai bawaan. Kolom yang terdampak: di products, `product_category_name`, `product_name_lenght`, `product_description_lenght`, dan `product_photos_qty` (610 baris), serta empat kolom ukuran dan berat (2 baris); di orders, `order_approved_at` (160), `order_delivered_carrier_date` (1783), dan `order_delivered_customer_date` (2965); di order_reviews, `review_comment_title` (87658) dan `review_comment_message` (58274).
5. **Konversi tipe:** semua nilai tidak kosong pada 24 kolom yang akan dikonversi cocok dengan bentuk yang diharapkan, dan seluruh nilai pada delapan kolom waktu berhasil dikonversi tanpa error (tidak ada tanggal mustahil). Tidak ada nilai berakhiran `.0` pada kolom bilangan bulat produk. Aturan konversi yang sudah dibuat tidak perlu diubah.
6. **Koordinat:** belum ada aturan konversi untuk `geolocation_lat` dan `geolocation_lng` ke tipe `double precision`; ditentukan saat model geolocation ditulis. Semua nilainya sudah cocok dengan bentuk bilangan desimal.
7. **Tes hubungan produk ke terjemahan (usulan):** 13 produk (kategori `portateis_cozinha_e_preparadores_de_alimentos` 10 produk dan `pc_gamer` 3 produk) tidak punya terjemahan, sehingga tes hubungan akan gagal untuk mereka. Baris tidak dibuang. Penanganannya diputuskan di tahap tes: diturunkan menjadi peringatan disertai alasan, atau diterima dan dicatat. Produk berkategori kosong (610) tidak ikut dihitung.
8. **`payment_type` bernilai `not_defined`:** 3 baris. Nilai ini nyata di data dan dimasukkan ke daftar nilai sah.
9. **Kota berspasi:** satu baris kota di geolocation tertulis `salvador ` (spasi di belakang) dan dirapikan menjadi `salvador`.

## Daftar nilai sah untuk tes

Daftar ini berasal dari hasil pemeriksaan nilai berbeda, dalam bentuk setelah dirapikan (kode negara bagian huruf kapital, nilai lain huruf kecil).

- **`order_status`:** `delivered`, `shipped`, `canceled`, `unavailable`, `invoiced`, `processing`, `created`, `approved` (8 nilai).
- **`payment_type`:** `credit_card`, `boleto`, `voucher`, `debit_card`, `not_defined` (5 nilai).
- **`review_score`:** 1, 2, 3, 4, 5.
- **Kode negara bagian** (`customer_state`, `seller_state`, `geolocation_state`): `AC`, `AL`, `AM`, `AP`, `BA`, `CE`, `DF`, `ES`, `GO`, `MA`, `MG`, `MS`, `MT`, `PA`, `PB`, `PE`, `PI`, `PR`, `RJ`, `RN`, `RO`, `RR`, `RS`, `SC`, `SE`, `SP`, `TO` (27 nilai). Daftar penjual hanya memakai 23 di antaranya (tanpa `AL`, `TO`, `AP`, `RR`), tetapi daftar sah memakai 27 nilai penuh.
- **`product_category_name`:** tidak dibuatkan daftar nilai sah karena terlalu panjang (73 nilai) dan lebih tepat diperiksa lewat tes hubungan ke tabel terjemahan.