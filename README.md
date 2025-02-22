# SolarGrid energy monitor

[![tests](https://github.com/afnanamirruddin/python-solargrid-energy-monitor/actions/workflows/tests.yml/badge.svg)](https://github.com/afnanamirruddin/python-solargrid-energy-monitor/actions/workflows/tests.yml)
[![Open solargrid_energy_monitor.ipynb in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/afnanamirruddin/python-solargrid-energy-monitor/blob/main/solargrid_energy_monitor.ipynb)

A nested-loop program that monitors three solar stations. For each station it reads the panel capacity, computes the energy for one to five hours of sunlight, rates each reading, and prints the station's total and average. It uses no lists, tuples, dictionaries or functions.

## Rules

*Energy (kWh) = panel capacity (kW) × sunlight hours*, for hours 1 to 5.

| Energy | Status |
|---|---|
| below 20 kWh | Low Generation |
| 20 to below 50 kWh | Moderate Generation |
| 50 kWh and above | High Generation |

## Sample run

```text
========================================================
SOLARGRID - SMART SOLAR ENERGY MONITORING SYSTEM
========================================================

Enter station name    : Kuantan Roof
Enter panel capacity  : 8

====================== STATION 1 =======================
Station Name   : Kuantan Roof
Panel Capacity : 8.00 kW
--------------------------------------------------------
Hour      Energy (kWh)      Status
--------------------------------------------------------
1         8.00              Low Generation
2         16.00             Low Generation
3         24.00             Moderate Generation
4         32.00             Moderate Generation
5         40.00             Moderate Generation
--------------------------------------------------------
Total Energy   : 120.00 kWh
Average Energy : 24.00 kWh
========================================================

Enter station name    : Ipoh Farm
Enter panel capacity  : 12.5

====================== STATION 2 =======================
Station Name   : Ipoh Farm
Panel Capacity : 12.50 kW
--------------------------------------------------------
Hour      Energy (kWh)      Status
--------------------------------------------------------
1         12.50             Low Generation
2         25.00             Moderate Generation
3         37.50             Moderate Generation
4         50.00             High Generation
5         62.50             High Generation
--------------------------------------------------------
Total Energy   : 187.50 kWh
Average Energy : 37.50 kWh
========================================================

Enter station name    : Lumut Bay
Enter panel capacity  : -3
Invalid capacity! Enter a positive value.
Enter panel capacity  : 20

====================== STATION 3 =======================
Station Name   : Lumut Bay
Panel Capacity : 20.00 kW
--------------------------------------------------------
Hour      Energy (kWh)      Status
--------------------------------------------------------
1         20.00             Moderate Generation
2         40.00             Moderate Generation
3         60.00             High Generation
4         80.00             High Generation
5         100.00            High Generation
--------------------------------------------------------
Total Energy   : 300.00 kWh
Average Energy : 60.00 kWh
========================================================

END OF MONITORING
========================================================
```

## Worked check

Capacity 8 kW gives 8, 16, 24, 32 and 40 kWh. Total = 8 × (1 + 2 + 3 + 4 + 5) = 120 kWh, average 120 / 5 = 24.00 kWh. Capacity 12.5 kW gives 50 kWh at hour 4, which is High (50 and above).

## Design

| Input | Process | Output |
|---|---|---|
| station name, panel capacity, three times | validation loop; outer `for` per station; inner `for` over hours 1 to 5; `if/elif/else` status; running total | hourly table, total and average per station |

## Test cases

| ID | Input | Expected |
|---|---|---|
| SG-01 | capacity 8 | Low, Low, Moderate, Moderate, Moderate; total 120.00, average 24.00 |
| SG-02 | capacity 12.5 | 50.00 at hour 4 is High; total 187.50, average 37.50 |
| SG-03 | capacity 20 | 20.00 at hour 1 is Moderate (edge) |
| SG-04 | capacity 0, then -3, then 8 | two error messages, then accepted |
| SG-05 | three stations | three tables, totals reset each time, ends with END OF MONITORING |

## Limitations

- Non-numeric capacity raises `ValueError`.
- The model is linear (energy grows with hours), as the brief defines it; it is not a real solar yield model.

## Run it

**In the browser:** click the Colab badge above, then run the code cell and answer the prompts.

**On your computer** (Python 3.8 or later):

```bash
pip install notebook
jupyter notebook solargrid_energy_monitor.ipynb
```

Open `solargrid_energy_monitor.ipynb`, run the code cell and type your answers when asked.

## Tests

The tests run each notebook's code with scripted keyboard input and check what it prints.

```bash
pip install -r requirements-dev.txt
pytest -q
```

GitHub Actions runs the same tests on every push.

## License

© Afnan Amirruddin. All rights reserved. Shared for viewing and learning.
