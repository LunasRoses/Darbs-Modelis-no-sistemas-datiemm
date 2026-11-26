# Modelis no sistēmas datiem: videokaršu kategorija

Projekts no GPU veiktspējas testu datiem mēģina prognozēt, vai karte ir paredzēta galddatoram, portatīvajam datoram vai darbstacijai. Modeļa rezultāts tiek salīdzināts ar bāzes līniju, kas vienmēr nosauc biežāko kategoriju.

## Struktūra

```
dati/
  GPU_benchmarks_v7.csv  
  AVOTS.txt              
tirisana.py              
modelis.py               
tirs.csv                 
rezultati.md              
README.md
```

## Vajadzīgās bibliotēkas

- Python 3.9 vai jaunāks
- pandas
- scikit-learn


## Kā palaist

Komandas jāpalaiž no projekta galvenās mapes šādā secībā:

```
python tirisana.py
python modelis.py
```