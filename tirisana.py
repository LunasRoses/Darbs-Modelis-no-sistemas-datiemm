# Nolasa neapstrādātos GPU testu datus un saglabā sakārtotu failu tirs.csv.

import pandas as pd

IEEJAS_FAILS = "dati\GPU_benchmarks_v7.csv"
IZEJAS_FAILS = "tirs.csv"

# Nolasa oriģinālos datus
df = pd.read_csv(IEEJAS_FAILS)
rindas_sakuma = len(df)
print(f"Rindu skaits sākumā: {rindas_sakuma}")

# noņem liekās atstarpes teksta kolonnās, jo kategoriju un nosaukumu salīdzināšana citādi var kļūdīties, ja kādā šūnā ir atstarpe sākumā vai beigās.
df["gpuName"] = df["gpuName"].str.strip()
df["category"] = df["category"].str.strip()

# izmet dublikātus pēc videokartes nosaukuma.
pirms = len(df)
df = df[~df["gpuName"].str.lower().duplicated()]
print(f"  Izmesti dublikāti: {pirms - len(df)}")

# izmet kolonnas price un gpuValue, jo cena trūkst ~76% rindām
df = df.drop(columns=["price", "gpuValue"])

# izmet powerPerformance, jo nesatur jaunu informāciju.
df = df.drop(columns=["powerPerformance"])

# izmet rindas ar kategoriju "Unknown", jo tā ir slēpta trūkstošā vērtība.
pirms = len(df)
df = df[df["category"] != "Unknown"]
print(f"  Izmestas rindas ar kategoriju 'Unknown': {pirms - len(df)}")

# izmet rindas ar jauktu kategoriju, jo nepieciešama viena skaidra atbildi.
pirms = len(df)
df = df[~df["category"].str.contains(",")]
print(f"  Izmestas rindas ar jauktu kategoriju: {pirms - len(df)}")

# izmet rindas bez TDP, jo enerģijas patēriņš ir svarīga pazīme, un trūkstošo vērtību aizpildīšana ar vidējo to bojātu.
pirms = len(df)
df = df.dropna(subset=["TDP"])
print(f"  Izmestas rindas bez TDP vērtības: {pirms - len(df)}")

# pārbauda, ka rezultāti un TDP ir lielaki par nulli, jo nulle vai negatīvs skaitlis veiktspējai vai patēriņam fiziski nav iespējama
pirms = len(df)
df = df[(df["G3Dmark"] > 0) & (df["G2Dmark"] > 0) & (df["TDP"] > 0)]
print(f"  Izmestas rindas ar nederīgām skaitliskām vērtībām: {pirms - len(df)}")

# pārvērš skaitli par veselu skaitli, jo gads ir vesels skaitlis un pēc rindu izmešanas kolonnas tipam jābūt skaidri noteiktam.
df["testDate"] = df["testDate"].astype(int)

# Saglabā tīros datus jaunā failā.
df.to_csv(IZEJAS_FAILS, index=False)

print(f"Rindu skaits beigās: {len(df)}")
print(f"Saglabāts fails: {IZEJAS_FAILS}")
