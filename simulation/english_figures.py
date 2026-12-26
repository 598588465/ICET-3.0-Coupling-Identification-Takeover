"""Render only the English plots from archived numeric data, without re-running the models."""
from pathlib import Path
import json
from icet_simulation import plot_figures


def main():
    base = Path(__file__).resolve().parent
    saved = json.loads((base / 'results' / 'icet_simulation_details.json').read_text(encoding='utf8'))
    plot_figures(saved['b1'], saved['d1'], saved['h3'], base.parent / 'English' / 'figures', force_english=True)


if __name__ == '__main__':
    main()
