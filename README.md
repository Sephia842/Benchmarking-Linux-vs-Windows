# Benchmarking Performa Sistem Operasi (Linux vs Windows)

Project Akhir Sistem Operasi - Kelompok 2

## Anggota
| Nama | NIM |
|---|---|
| Silviana Ayu Susilawati | 2501020021 |
| Shelina Anggraini | 2501020033 |
| Thara De Seniamarcahanda | 2501020037 |
| Sephia Ramadhani | 2501020043 |
| Raisya Zalfa Kirana | 2101020108 |

## Latar Belakang
Linux dan Windows memiliki arsitektur dan manajemen sumber daya yang berbeda, sehingga performanya bisa berbeda pada beban kerja yang sama. Project ini membandingkan keduanya secara terukur.

## Tujuan
1. Mengukur performa CPU, memori, disk, dan waktu boot pada Linux dan Windows.
2. Membandingkan hasilnya dan menganalisis penyebab perbedaannya.

## Lingkungan Uji
| Item | Linux | Windows |
|---|---|---|
| OS / Versi | Ubuntu 22.04 | Windows 11 |
| Mode | Virtual Machine | Virtual Machine |
| CPU / RAM / Disk | Disamakan | Disamakan |

## Aspek dan Tools
| Aspek | Linux | Windows |
|---|---|---|
| CPU | sysbench | 7-Zip benchmark |
| Memori | sysbench, free -h | Task Manager |
| Disk | fio | CrystalDiskMark |
| Boot time | systemd-analyze | Task Manager (Startup) |

## Metode
- Kondisi uji disamakan (spesifikasi, tidak ada aplikasi lain berjalan).
- Tiap tes diulang 3-5 kali, lalu diambil rata-rata.
- Hasil dicatat dalam tabel dan grafik.

## Jadwal Progres
| Progres | Tanggal | Target |
|---|---|---|
| 1 | 6 Des 2026 | Rancangan, setup lingkungan uji |
| 2 | 13 Des 2026 | Uji CPU dan memori |
| 3 | 20 Des 2026 | Uji disk dan boot time |
| 4 | 27 Des 2026 | Analisis dan grafik |
| Final | 30 Des 2026 | Laporan akhir |
