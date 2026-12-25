# simulasi-restorasi-gambut

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Lingkungan%20%26%20Sampah-14B8A6?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Simulasi restorasi gambut: dinamika muka air (ODE), emisi CO2/CH4 dari kedalaman muka air, dan perbandingan skenario drainase, pembasahan kanal, serta paludikultur.

![Preview simulasi-restorasi-gambut](assets/preview.png)

## Struktur Proyek

```
simulasi-restorasi-gambut/
├── .gitignore
├── requirements.txt
├── configs/
│   ├── peat_blocks.yaml
├── src/
│   ├── carbon_emission.py
│   ├── scenario_runner.py
│   ├── visualize.py
│   ├── water_table_ode.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/scenario_runner.py
python src/visualize.py
```

Skenario diatur di `configs/peat_blocks.yaml`; grafik di `restorasi_gambut.png`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
