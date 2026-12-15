# 16-bit CMOS Counter

An Electric VLSI schematic and physical layout for a 16-bit up/down counter, with a transistor-level SPICE deck extracted from the layout. The design exposes clock and up/down control, 16 outputs and their complements. The extracted deck contains 425 NMOS and 425 PMOS instances.

![Historical Electric layout of the 16-bit counter](assets/counter-layout.png)

*Historical layout image associated with this project; the exact source revision shown has not been established.*

## Contributors

Jason Perez and Yusuf Dirawi collaborated on this course project. Each created a schematic and layout; the available files do not establish which person authored this particular recovered version. Jason reports that the instructor did not provide the project materials. The circuit-style assignment for the two individual designs has not been verified, so this repository does not claim that this recovered version uses a particular logic style.

## Repository contents

- `hardware/16BITCOUNTER.jelib` — Electric VLSI 9.08 library containing the counter schematic and layout.
- `hardware/16BITCOUNTER-extracted.spi` — extracted transistor-level deck and a small transient testbench.
- `assets/counter-layout.png` — historical image of the layout.
- `tests/check_artifacts.py` — dependency-free structural checks.

Open the JELIB in Electric VLSI 9.08 or a compatible version and inspect the `16BITCOUNTER{sch}` and `16BITCOUNTER{lay}` cells. Electric is not bundled, and opening this copy has not been tested in a fresh installation.

To check the retained artifacts with Python 3:

```sh
python tests/check_artifacts.py
```

Expected output includes:

```text
PASS: 2 Electric cells; 16 Q/QB exports; 425 NMOS + 425 PMOS; relative model include
```

This checks file structure and named exports; it does **not** simulate the circuit or verify that it counts correctly.

## Simulation and evidence limits

The deck references `models/C5_models.txt`, which is not included because redistribution terms for that technology model have not been established. Three machine-specific model paths in the recovered files were replaced with this relative path. Model-path resolution has not been tested in Electric or SPICE. A compatible, appropriately licensed model and SPICE installation are needed to attempt simulation.

The retained testbench saves only clock and Q0, so it cannot establish complete 16-bit counting. Historical LTspice records include negative propagation-delay values and an undefined power-measurement symbol; those values are not reliable timing or power results. A historical screenshot names the same layout cell and reports zero DRC and well-check errors, but its exact source revision is unverified. No new DRC, well check, transistor-level simulation, or hardware measurement was performed for this release. No frequency, area, power, or full functional-correctness claim is made.
