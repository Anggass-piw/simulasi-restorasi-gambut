# simulasi-restorasi-gambut

Simulasi restorasi gambut: dinamika muka air (ODE), emisi CO2/CH4 dari kedalaman muka air, dan perbandingan skenario drainase, pembasahan kanal, serta paludikultur.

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
