"""Check Electric exports and netlist structure without simulating the circuit."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
jelib = (root / 'hardware' / '16BITCOUNTER.jelib').read_text(encoding='utf-8')
deck = (root / 'hardware' / '16BITCOUNTER-extracted.spi').read_text(encoding='utf-8')

cells = re.findall(r'^C16BITCOUNTER;1\{(lay|sch)\}', jelib, flags=re.M)
assert sorted(cells) == ['lay', 'sch'], cells
layout = jelib.split('C16BITCOUNTER;1{lay}', 1)[1].split('C16BITCOUNTER;1{sch}', 1)[0]
exports = set(re.findall(r'^E([^|]+)\|', layout, flags=re.M))
expected = {f'Q{i}{suffix}' for i in range(16) for suffix in ('', 'B')}
assert expected <= exports, f'missing outputs: {sorted(expected - exports)}'
assert {'CLK', 'UAD'} <= exports, f'missing inputs: {sorted({"CLK", "UAD"} - exports)}'
mos = [line.split()[0] for line in deck.splitlines() if line.startswith(('Mnmos', 'Mpmos'))]
nmos = sum(name.startswith('Mnmos') for name in mos)
pmos = sum(name.startswith('Mpmos') for name in mos)
assert (nmos, pmos) == (425, 425), (nmos, pmos)
assert '.include "models/C5_models.txt"' in deck
assert not re.search(r'(?i)(?:[a-z]:\\|/users/)', deck)
assert not re.search(r'(?i)(?:[a-z]:\\|/users/)', jelib)
assert jelib.count('models/C5_models.txt') == 2
print('PASS: 2 Electric cells; 16 Q/QB pairs; 425 NMOS + 425 PMOS; relative model include')
print('Static file checks only: no circuit simulation, DRC, well check, or timing validation.')
