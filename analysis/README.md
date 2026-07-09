

# Modificari aduse proiectului

Acest document descrie toate modificarile efectuate asupra fisierelor din proiect. Obiectivul principal a fost imbunatatirea lizibilitatii, robustetii si mentenabilitatii codului, fara modificarea functionalitatii existente.

---

# Modificari comune

Majoritatea scripturilor au primit aceleasi imbunatatiri deoarece urmau acelasi stil de implementare.

## 1. Actualizarea shebang-ului

### Inainte

```python
#!/usr/bin/env python
```

### Dupa

```python
#!/usr/bin/env python3
```

### Motiv

Scripturile folosesc Python 3. Pe multe sisteme Linux, comanda `python` poate lipsi sau poate indica Python 2. Folosirea explicita a `python3` elimina aceasta problema.

---

## 2. Eliminarea importurilor nefolosite

Au fost eliminate importuri precum:

```python
import glob
import os
import re
```

atunci cand acestea nu erau folosite.

### Motiv

- cod mai curat;
- reducerea warning-urilor;
- respectarea bunelor practici.

---

## 3. Inlocuirea `open()` / `close()` cu `with open()`

### Inainte

```python
csvfile = open(...)
...
csvfile.close()
```

### Dupa

```python
with open(...) as csvfile:
```

### Motiv

`with` inchide automat fisierul chiar daca apare o exceptie si reprezinta metoda recomandata de lucru cu fisierele in Python.

---

## 4. Verificarea liniilor incomplete

In toate scripturile care citesc fisiere CSV au fost adaugate verificari de forma:

```python
if len(row) < X:
    continue
```

### Motiv

Previne aparitia exceptiilor `IndexError` atunci cand fisierul contine:

- linii goale;
- linii incomplete;
- date corupte.

---

## 5. Adaugarea comentariilor

Au fost introduse comentarii sugestive pentru:

- verificarea argumentelor;
- citirea fisierelor;
- procesarea datelor;
- sortare;
- afisarea rezultatelor.

### Motiv

Comentariile explica logica programului si usureaza intelegerea codului.

---

## 6. Imbunatatirea lizibilitatii

Au fost introduse variabile intermediare precum:

```python
data = courses[course]
```

sau

```python
data = profs[prof]
```

in locul accesarii repetate a dictionarelor.

### Motiv

Codul este mai usor de citit si mai usor de modificat.

---

## 7. Impartirea liniilor foarte lungi

Expresiile foarte lungi au fost impartite pe mai multe linii.

### Motiv

Respecta recomandarile PEP 8 si imbunatateste lizibilitatea.

---

# Modificari specifice

## select_courses.py

### Modificari

- eliminarea importurilor nefolosite;
- folosirea `with open()`;
- verificarea liniilor incomplete;
- comentarii sugestive;
- variabile intermediare pentru afisare.

### Motiv

Imbunatatirea robustetii si lizibilitatii fara modificarea rezultatului.

---

## select_prof.py

### Modificari

- eliminarea importurilor nefolosite;
- `with open()`;
- verificarea randurilor incomplete;
- comentarii;
- cod reorganizat.

### Motiv

Respectarea bunelor practici si prevenirea erorilor la fisiere CSV invalide.

---

## select_asist.py

### Modificari

- eliminarea importurilor inutile;
- `with open()`;
- verificarea dimensiunii randurilor;
- comentarii;
- variabile mai sugestive.

### Motiv

Cod mai clar si mai sigur.

---

## select_courses_group.py

### Modificari

- `with open()`;
- verificarea randurilor;
- comentarii;
- organizarea codului.

### Motiv

Cresterea lizibilitatii.

---

## select_courses_series.py

### Modificari

- `with open()`;
- verificarea randurilor;
- comentarii;
- organizarea codului.

### Motiv

Cod mai usor de inteles.

---

## select_courses_perc_feedback.py

### Modificari

- eliminarea importurilor nefolosite;
- `with open()`;
- verificarea liniilor;
- comentarii.

### Motiv

Imbunatatirea mentenabilitatii.

---

## select_feedback_course_mapping.py

### Modificari

- `with open()`;
- verificarea randurilor;
- comentarii;
- reorganizarea codului.

### Motiv

Cod mai robust.

---

## sort_courses.py

### Modificari

- actualizarea shebang-ului;
- `with open()`;
- verificarea randurilor incomplete;
- comentarii;
- introducerea variabilei `data`.

### Motiv

Reducerea accesarilor repetate ale dictionarului si cresterea lizibilitatii.

---

## sort_prof.py

### Modificari

- eliminarea importurilor nefolosite;
- actualizarea shebang-ului;
- `with open()` pentru ambele fisiere;
- `next(reader, None)`;
- verificarea randurilor;
- inlocuirea:

```python
if row[0] in profs.keys():
```

cu

```python
if row[0] not in profs:
    continue
```

- comentarii;
- variabila `data`.

### Motiv

Cod mai eficient, mai robust si mai usor de intretinut.

---

## sort_asist.py

### Modificari

- eliminarea importurilor nefolosite;
- actualizarea shebang-ului;
- `with open()`;
- verificarea randurilor;
- eliminarea initializarii inutile cu `0.0`;
- comentarii;
- variabila `data`.

### Motiv

Simplificarea codului si imbunatatirea lizibilitatii.

---

## analyze_courses_semester.py

### Modificari

- `with open()`;
- verificarea liniilor;
- comentarii;
- folosirea `max()` si `min()` in locul sortarii complete.

### Motiv

Determinarea maximului si minimului este mai eficienta decat sortarea intregii colectii.

---

## analyze_courses_series.py

### Modificari

- `with open()`;
- verificarea randurilor;
- comentarii;
- folosirea `split()` in loc de `re.split()`;
- folosirea `max()` si `min()`.

### Motiv

Cod mai simplu si mai eficient.

---

## analyze_courses_common.py

### Modificari

- `with open()`;
- verificarea randurilor;
- comentarii;
- `split()` in loc de `re.split()`;
- `max()` si `min()`.

### Motiv

Reducerea complexitatii si cresterea lizibilitatii.

---

## analyze_courses_zones.py

### Modificari

- eliminarea importurilor nefolosite;
- `with open()`;
- verificarea liniilor;
- comentarii;
- iterarea prin `courses.values()`;
- protectie impotriva impartirii la zero.

### Motiv

Prevenirea exceptiilor si simplificarea codului.

---

## analyze_prof_zones.py

### Modificari

- eliminarea importurilor inutile;
- `with open()`;
- verificarea randurilor;
- comentarii;
- iterarea prin `profs.values()`;
- protectie impotriva impartirii la zero.

### Motiv

Cresterea robustetii aplicatiei.

---

## analyze_asist_zones.py

### Modificari

- eliminarea importurilor nefolosite;
- `with open()`;
- verificarea liniilor;
- comentarii;
- iterarea prin `asist.values()`;
- protectie impotriva impartirii la zero.

### Motiv

Evitarea erorilor de executie.

---

## numbers_courses_group.py

### Modificari

- eliminarea importului nefolosit `os`;
- `with open()`;
- verificarea randurilor;
- comentarii;
- reorganizarea codului.

### Motiv

Imbunatatirea lizibilitatii si a mentenabilitatii.

---

## all-analysis

### Modificari

- comentarii pentru fiecare etapa a pipeline-ului;
- folosirea unei singure variabile (`TOP`) pentru directorul principal;
- inlocuirea `test` cu sintaxa moderna `[ ]`;
- impartirea comenzilor foarte lungi pe mai multe linii;
- uniformizarea redirectarilor catre `stderr`.

### Motiv

Scriptul este mult mai usor de urmarit si modificat, fara schimbarea ordinii de executie sau a functionalitatii.

---

# Modificari functionale

Pe langa modificarile de stil, au fost eliminate cateva probleme potentiale care puteau produce erori in timpul executiei.

Acestea includ:

- prevenirea `IndexError` la citirea liniilor incomplete din fisiere CSV;
- prevenirea `ZeroDivisionError` in scripturile care calculeaza medii;
- inchiderea automata a fisierelor folosind `with open()`.

---

# Functionalitate

Nu au fost schimbate:

- algoritmii utilizati;
- criteriile de selectie;
- formulele de calcul;
- fisierele de intrare sau iesire;
- formatul CSV generat;
- ordinea rezultatelor.

Modificarile au avut ca scop exclusiv cresterea calitatii codului si respectarea bunelor practici de dezvoltare software.