"""Menghitung rata-rata, simpangan baku (sampel), CV, dan uji t Welch dari CSV hasil benchmark.
Pemakaian: python analisis_statistik.py <folder_csv>   (hasil: ringkasan_statistik.csv)"""
import sys, os
import pandas as pd
from scipy import stats

d = sys.argv[1] if len(sys.argv) > 1 else "."
p = lambda f: os.path.join(d, f)
rows = []

def ringkas(komponen, uji, os_, nilai, satuan):
    nilai = pd.Series(nilai, dtype=float)
    rows.append(dict(komponen=komponen, uji=uji, os=os_, n=len(nilai), rata2=round(nilai.mean(), 2),
                     sd=round(nilai.std(ddof=1), 2), cv_persen=round(nilai.std(ddof=1) / nilai.mean() * 100, 2), satuan=satuan))
    return nilai

def welch(komponen, uji, a, b):
    rows.append(dict(komponen=komponen, uji=uji, os="p (Welch) Ubuntu vs Windows", p_value=round(stats.ttest_ind(a, b, equal_var=False).pvalue, 4)))

# Disk (fio) - Windows memakai uji ulang sebagai data utama
du, dw = pd.read_csv(p("hasil_disk.csv")), pd.read_csv(p("hasil_disk_windows_ulang.csv"))
for t in ["seq_read", "seq_write", "rand_read_4k", "rand_write_4k"]:
    a = ringkas("disk", t, "ubuntu", du[du.uji == t].bw_kibps / 1024, "MiB/s")
    b = ringkas("disk", t, "windows", dw[dw.uji == t].bw_kibps / 1024, "MiB/s")
    welch("disk", t, a, b)
# RAM (salin memori Python)
ru, rw = pd.read_csv(p("hasil_ram_python.csv")), pd.read_csv(p("hasil_ram_python_windows.csv"))
a = ringkas("ram", "python_memcpy", "ubuntu", ru.hasil_mibps, "MiB/s")
b = ringkas("ram", "python_memcpy", "windows", rw.hasil_mibps, "MiB/s")
welch("ram", "python_memcpy", a, b)
# Stress test
su, sw = pd.read_csv(p("hasil_stress_ubuntu.csv")), pd.read_csv(p("hasil_stress_windows.csv"))
for j in ["cpu", "ram"]:
    ringkas("stress_" + j, "waktu_nyata", "ubuntu", su[su.jenis == j].waktu_nyata_detik, "detik")
    ringkas("stress_" + j, "bogo_ops_usr_sys", "ubuntu", su[su.jenis == j].bogo_ops_per_detik_usr_sys, "bogo ops/s")
    ringkas("stress_" + j, "waktu", "windows", sw[sw.jenis == j].waktu_detik, "detik")
    ringkas("stress_" + j, "operasi_per_detik", "windows", sw[sw.jenis == j].operasi_per_detik, "operasi/s")
pd.DataFrame(rows).to_csv("ringkasan_statistik.csv", index=False)
print(pd.DataFrame(rows).to_string())
