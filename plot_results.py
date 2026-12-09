import matplotlib.pyplot as plt
import numpy as np

tokens = [50_000, 100_000, 250_000, 500_000]
val_loss = [2.0536, 1.9061, 1.8761, 1.8758]
ppl = [np.exp(v) for v in val_loss]

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

axes[0].plot(tokens, val_loss, 'o-', color='blue', linewidth=2, markersize=8)
axes[0].set_xscale('log')
axes[0].set_xlabel('Training tokens (log scale)')
axes[0].set_ylabel('Validation loss')
axes[0].set_title('Validation loss vs Training tokens')
axes[0].grid(True, alpha=0.3)

axes[1].plot(tokens, ppl, 's-', color='red', linewidth=2, markersize=8)
axes[1].set_xscale('log')
axes[1].set_xlabel('Training tokens (log scale)')
axes[1].set_ylabel('Perplexity')
axes[1].set_title('Perplexity vs Training tokens')
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('results_plot.png', dpi=150)
plt.show()
print("Сохранено: results_plot.png")