import pandas as pd
import numpy as np
import io

# ------------------------------------------------
# Target SNP markers used in prediction
# ------------------------------------------------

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

# ------------------------------------------------
# Genotype encoding rules
# ------------------------------------------------

GENOTYPE_MAP = {
    "AA": 0, "TT": 0, "CC": 0, "GG": 0,
    "AG": 1, "GA": 1,
    "CT": 1, "TC": 1,
    "AT": 1, "TA": 1,
    "CG": 1, "GC": 1,
    "GT": 1, "TG": 1,
}

# homozygous alt handled separately


# ------------------------------------------------
# Encode genotype into numeric form
# ------------------------------------------------

def encode_genotype(genotype):

    genotype = genotype.upper()

    if genotype in GENOTYPE_MAP:
        return GENOTYPE_MAP[genotype]

    if len(genotype) == 2 and genotype[0] == genotype[1]:
        return 2

    return -1


# ------------------------------------------------
# Parse genotype file (CSV / TXT / VCF)
# ------------------------------------------------

def parse_genotype_file(content: bytes, filename: str):

    try:

        text = content.decode("utf-8")

        lines = text.splitlines()

        # remove comment lines (VCF or 23andMe)
        lines = [l for l in lines if not l.startswith("#")]

        data = "\n".join(lines)

        # detect separator
        if "\t" in lines[0]:
            df = pd.read_csv(io.StringIO(data), sep="\t")
        else:
            df = pd.read_csv(io.StringIO(data), sep=",")

        # normalize column names
        df.columns = [c.lower() for c in df.columns]

        rename_map = {}

        if "rsid" in df.columns:
            rename_map["rsid"] = "rsid"

        if "chromosome" in df.columns:
            rename_map["chromosome"] = "chromosome"

        if "position" in df.columns:
            rename_map["position"] = "position"

        if "genotype" in df.columns:
            rename_map["genotype"] = "genotype"

        df = df.rename(columns=rename_map)

        return df

    except Exception as e:

        print("Error parsing genotype file:", e)

        return pd.DataFrame()


# ------------------------------------------------
# Extract SNP features from dataframe
# ------------------------------------------------

def extract_snp_features(df):

    features = {}

    for snp in TARGET_SNPS:

        match = df[df["rsid"].str.lower() == snp.lower()]

        if not match.empty:

            genotype = str(match.iloc[0]["genotype"])

            features[snp] = encode_genotype(genotype)

        else:

            features[snp] = -1

    return features


# ------------------------------------------------
# Combine mother + father SNP features
# ------------------------------------------------

def combine_parent_features(mother, father):

    vector = []

    for snp in TARGET_SNPS:

        m = mother.get(snp, 1)
        f = father.get(snp, 1)

        if m == -1:
            m = 1
        if f == -1:
            f = 1

        avg = (m + f) / 2.0

        vector.append(avg)

    return np.array(vector).reshape(1, -1)
    
if __name__ == "__main__":

    import pandas as pd

    df = pd.read_csv("data/demo_mother_genotype.csv")

    print("File Loaded Successfully\n")

    print(df)

    features = extract_snp_features(df)

    print("\nExtracted SNP Features:\n")

    print(features)