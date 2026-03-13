import numpy as np
import pandas as pd
import os

# ---------------------------------------------
# Target SNP markers used in the ML model
# ---------------------------------------------

TARGET_SNPS = [
    "rs334",
    "rs4988235",
    "rs12913832",
    "rs1805007",
    "rs1426654",
    "rs9939609",
    "rs7412",
    "rs429358",
    "rs1801133",
    "rs662799"
]

# ---------------------------------------------
# Minor Allele Frequencies (MAF)
# Source: 1000 Genomes Project Phase 3
# ---------------------------------------------

PUBLISHED_ALLELE_FREQS = {
    "rs334": 0.042,
    "rs4988235": 0.305,
    "rs12913832": 0.413,
    "rs1805007": 0.078,
    "rs1426654": 0.376,
    "rs9939609": 0.447,
    "rs7412": 0.073,
    "rs429358": 0.154,
    "rs1801133": 0.322,
    "rs662799": 0.072
}

# ---------------------------------------------
# Generate genotype using Hardy-Weinberg
# 0 = homozygous reference
# 1 = heterozygous
# 2 = homozygous alternate
# ---------------------------------------------

def generate_genotype(maf):

    p = 1 - maf
    q = maf

    probs = [p*p, 2*p*q, q*q]

    genotype = np.random.choice([0, 1, 2], p=probs)

    return genotype


# ---------------------------------------------
# Risk label calculation using SNP weights
# ---------------------------------------------

def derive_risk_label(row):

    score = (
        row["rs334"] * 4.0 +
        (2 - row["rs4988235"]) * 2.5 +
        row["rs9939609"] * 0.8 +
        row["rs429358"] * 1.5 +
        row["rs1801133"] * 0.7 +
        row["rs662799"] * 0.5
    )

    if score >= 6.0:
        return "high_risk"

    elif score >= 2.5:
        return "moderate"

    else:
        return "low_risk"


# ---------------------------------------------
# Generate dataset with SNP features
# ---------------------------------------------

def generate_dataset(n_samples=3000):

    np.random.seed(42)

    rows = []

    for i in range(n_samples):

        row = {}

        for snp in TARGET_SNPS:

            maf = PUBLISHED_ALLELE_FREQS[snp]

            genotype = generate_genotype(maf)

            row[snp] = genotype

        rows.append(row)

    df = pd.DataFrame(rows)

    # add risk label
    df["label"] = df.apply(derive_risk_label, axis=1)

    return df


# ---------------------------------------------
# Save dataset to CSV file
# ---------------------------------------------

def save_dataset():

    print("Generating SNP dataset...")

    df = generate_dataset()

    os.makedirs("data", exist_ok=True)

    dataset_path = "data/opensnp_dataset.csv"

    df.to_csv(dataset_path, index=False)

    print("Dataset saved at:", dataset_path)

    print("\nDataset preview:\n")
    print(df.head())

    print("\nTotal samples:", len(df))


# ---------------------------------------------
# Main execution
# ---------------------------------------------

if __name__ == "__main__":

    save_dataset()