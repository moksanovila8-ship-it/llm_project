import numpy as np
import os

base = os.path.dirname(__file__)
data = np.memmap(os.path.join(base, 'train.bin'), dtype=np.uint16, mode='r')
print(f"Всего train токенов: {len(data):,}")

for size in [50_000, 100_000, 250_000, 500_000]:
    if size > len(data):
        print(f"Пропуск {size}: только {len(data)} токенов")
        continue
    slice_data = data[:size].copy()
    out = os.path.join(base, f'train_{size//1000}k.bin')
    slice_data.tofile(out)
    print(f"Сохранён {size:,} → {out}")