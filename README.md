# 16-bit CMOS Counter

An Electric VLSI schematic and physical layout for a 16-bit up/down counter, with a transistor-level SPICE deck extracted from the layout. The design exposes clock and up/down control, 16 outputs and their complements. The extracted deck contains 425 NMOS and 425 PMOS instances.

![Historical Electric layout of the 16-bit counter](assets/counter-layout.png)

*Historical layout image associated with this project; the exact source revision shown has not been established.*

## Contributors

Yusuf Dirawi and I collaborated on this course project. We each created a schematic and layout.

## Repository contents

- `hardware/16BITCOUNTER.jelib` — Electric VLSI 9.08 library containing the counter schematic and layout.
- `hardware/16BITCOUNTER-extracted.spi` — extracted transistor-level deck and a small transient testbench.
- `assets/counter-layout.png` — historical image of the layout.
- `tests/check_artifacts.py` — dependency-free structural checks.

Open the JELIB in Electric VLSI 9.08 or a compatible version and inspect the `16BITCOUNTER{sch}` and `16BITCOUNTER{lay}` cells.

To run the SPICE deck from `hardware/`, supply a compatible C5 model file at `hardware/models/C5_models.txt` defining `NMOS` and `PMOS`. The model file is not included.

To check the retained artifacts with Python 3:

```sh
python tests/check_artifacts.py
```

Expected output includes:

```text
PASS: 2 Electric cells; 16 Q/QB pairs; 425 NMOS + 425 PMOS; relative model include
```

This checks file structure and named exports; it does **not** simulate the circuit or verify that it counts correctly.
