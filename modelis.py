# Nolasa tirs.csv, sadala datus treniņa un testa daļā, apmāca lēmumu koku
# Salīdzina tā precizitāti ar bāzes līniju.

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# Nolasa tirs.csv
df = pd.read_csv("tirs.csv")

# Pazīmes (X) – tas, no kā prognozē; mērķis (y) – tas, ko prognozē.
pazimes = ["G3Dmark", "G2Dmark", "TDP", "testDate"]
X = df[pazimes]
y = df["category"]

# Sadalām: 80% treniņam, 20% testam. stratify=y nodrošina, ka katras kategorijas īpatsvars abās daļās ir līdzīgs. random_state=42 padara rezultātu atkārtojamu.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Modelis: lēmumu koks ar ierobežotu dziļumu, lai tas neiemācītos treniņa datus no galvas.
modelis = DecisionTreeClassifier(max_depth=5, random_state=42)
modelis.fit(X_train, y_train)
prognozes = modelis.predict(X_test)
modela_precizitate = accuracy_score(y_test, prognozes)

# Bāzes līnija: biežāko kategoriju nosakām no TREŅIŅA datiem
# un tad skatāmies, cik bieži tā būtu pareiza uz TESTA datiem.
biezaka = y_train.value_counts().idxmax()
bazes_precizitate = (y_test == biezaka).mean()

print(f"Rindas kopā: {len(df)}  (treniņš: {len(X_train)}, tests: {len(X_test)})")
print(f"Biežākā kategorija treniņa datos: {biezaka}")
print()
print(f"Bāzes līnija (vienmēr '{biezaka}'): {bazes_precizitate:.3f}")
print(f"Modeļa precizitāte (lēmumu koks):   {modela_precizitate:.3f}")
print()

if modela_precizitate > bazes_precizitate:
    print(f"Modelis pārspēj bāzes līniju par {modela_precizitate - bazes_precizitate:.3f}.")
else:
    print("Modelis NEPĀRSPĒJ bāzes līniju – tas nav labāks par vienkāršu minēšanu.")

# Pārpratumu matrica parāda, kuras kategorijas modelis jauc savā starpā
# (rindas = patiesā kategorija, kolonnas = prognozētā).
klases = sorted(y.unique())
matrica = pd.DataFrame(
    confusion_matrix(y_test, prognozes, labels=klases),
    index=[f"patiesi {k}" for k in klases],
    columns=[f"prognoze {k}" for k in klases],
)
print()
print("Pārpratumu matrica:")
print(matrica)