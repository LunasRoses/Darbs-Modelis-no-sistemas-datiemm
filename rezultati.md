# Kas ir šie dati un no kurienes tie nāk?

Dati ir no Kaggle datu kopas "GPU Benchmarks", orģinālais fails ir `GPU_benchmarks_v7.csv`. Saite un lejupielādes datums ir failā `dati/AVOTS.txt`. Kolonnas ir šādas:

`gpuName`: GPU nosaukums;
`G3Dmark` un `G2Dmark`: 3D un 2D veiktspējas testa rezultāti;
`price`: cena;
`gpuValue`: GPU vērtība salīdzinoši ar veiktspēju;
`TDP`: maksimālais enerģijas patēriņš vatos;
`powerPerformance`: veiktspēja uz vatu;
`testDate`: testa datums;
`category`: Desktop, Mobile vai Workstation.

# Kas ar datiem bija nepareizi un ko es ar tiem izdarīju?
Trūkstošas vērtības. `price` un `gpuValue` trūka vairākās rindās, tāpēc šīs kolonnas noņēmu. `TDP` trūka daudzās rindās. Pēc citu filtru piemērošanas tas vēl trūka 281 rindā, un šīs rindas noņēmu.
Slēpta trūkstošā vērtība. 1351 rindai kategorija bija `Unknown`. Tā kā kategoriju prognozē, šīs rindas apmācībai neder, un tās noņēmu.
Nesakārtots formāts. vairākām rindām bija vairākas kategorijas, tāpēc tās noņēmu.
Atvasināta kolonna. `powerPerformance` ir aprēķināts kā G3Dmark / TDP, tāpēc tas nedod jaunu informāciju, un to noņēmu.
Pārbaudes bez atrastām problēmām. Pārbaudīju arī dublikātus pēc nosaukuma un nederīgas, nulles vai negatīvas, vērtības. Tādu nebija.

Rezultātā no 2317 rindām palika 661 rindas

# Ko modelis prognozē un cik labi?

Modelis prognozē videokartes kategoriju no četrām pazīmēm: G3Dmark, G2Dmark, TDP un testa gada. Dati sadalīti 80/20: 528 rindas treniņam un 133 testam.

Precizitāte uz testa datiem
Bāzes līnija (vienmēr "Desktop") 0,436
Lēmumu koks 0,489 

Modelis pārspēj bāzes līniju tikai par ~5 procentpunktiem, tātad vāji.

# Ja modelis strādātu reālā sistēmā, ko es ar prognozi darītu?

IT inventāra sistēmā ir daudz ierīču, kurām videokartes kategorija nav norādīta.

# Kas notiek, ja modelis kļūdās?

Nepamatota trauksme.
Modelis saka "Workstation", bet tā ir parasta Desktop vai Mobile GPU.
Izmaksas: tehniķis velti tērē laiku.

Nepamanīta problēma.
Karte patiesībā ir Workstation, bet modelis saka Desktop vai Mobile. Testa datos tas notika 27 reizes no 34.
Izmaksas: datorā var instalēt nepareizos draiverus.

Kurš ir sliktāks?
Sliktāka ir nepamanīta problēma. Nepareizi noteikta Workstation karte var apturēt cilvēka darbu.

# Ko ar šo modeli NEDRĪKST darīt?

Nedrīkst automātiski izvēlēties un instalēt draiverus, pamatojoties uz modeļa prognozēto kategoriju. Precizitāte ir tikai ~49%, tātad apmēram katrā otrajā gadījumā tiktu instalēts nepareizs draivera tips.

# Pašvērtējums

Neizdevās izveidot modeli, kas būtiski pārspētu bāzes līniju, jo no veiktspējas un patēriņa skaitļiem vien Desktop un Workstation kartes gandrīz nevar atšķirt. Kā arī darbu būtu ļoti sarežģīti paveikt bez MI palīdzības.