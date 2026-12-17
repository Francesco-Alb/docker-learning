
from pathlib import Path

import pandas as pd

from research_workflow.text_analysis import analyze_dataset


ROOT = Path(__file__).resolve().parents[2]

data_path = ROOT / "data" / "texts.csv"
output_path = ROOT / "outputs" / "text_analysis.csv"

df = pd.read_csv(data_path)
results = analyze_dataset(df)

output_path.parent.mkdir(parents=True, exist_ok=True)
results.to_csv(output_path, index=False)

print(results)
print(f"\nResults saved to: {output_path}")
