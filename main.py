import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Kaggle_AMR_Dataset.csv")

gene_columns = [col for col in df.columns if col.startswith("gene_")]

gene_counts = df[gene_columns].sum()

variable_genes = gene_counts[
    (gene_counts > 0) &
    (gene_counts < len(df))

]


print(variable_genes.sort_values(ascending=False).head(20))

most_resistant = df.loc[df["total_amr_genes"].idxmax()]

print("\nMost Resistant Isolate: ")

print(
    most_resistant[
        [
            "Isolate_ID",
            "total_amr_genes",
            "total_resistance_classes"
        ]
    ]
)

top_genes = variable_genes.sort_values(
    ascending=False
).head(10)

plt.figure(figsize=(10,6))

top_genes.plot(
    kind="bar"
)

plt.title(
    "Top Variable Antibiotic Resistant Genes"
)

plt.xlabel("Gene")
plt.ylabel("Number of Isolates")

plt.xticks(rotation=45)
plt.tight_layout()

plt.show()

print("Number of isolates:", len(df))
print("Number of resistance genes:", len(gene_columns))
print()