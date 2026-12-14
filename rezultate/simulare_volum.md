# Simularea volumului (PROTOCOL 5)

*Generat de `scripts/simulare_volum.py`: 144 de cazuri, 2 repetări pe celulă, dificultatea cazului cu deviația standard 1.2 pe scara logit, interceptul calibrat pe rata marginală. Rezultatele sunt condiționate de aceste presupuneri.*

## 1. Comparații izolate (200 de seturi pe scenariu, 1000 replici)

| Rata celulei Y | Efect real X − Y (pp) | Lățimea mediană a IC 95% (pp) | Practic fără efect | Crește | Scade | Neconcludent | Sigur (sus IC < 10 pp) |
|---|---|---|---|---|---|---|---|
| 65% | 0 | 13.2 | 64% | 0% | 0% | 36% | 80% |
| 65% | 5 | 12.8 | 34% | 8% | 0% | 57% | 36% |
| 65% | 10 | 12.8 | 4% | 53% | 0% | 42% | 4% |
| 65% | 15 | 12.2 | 0% | 96% | 0% | 4% | 0% |
| 65% | 20 | 12.2 | 0% | 100% | 0% | 0% | 0% |
| 85% | 0 | 10.1 | 90% | 0% | 0% | 10% | 96% |
| 85% | 10 | 8.7 | 2% | 52% | 0% | 46% | 2% |
| 25% | -10 | 11.5 | 4% | 0% | 48% | 48% | 100% |
| 25% | 0 | 12.2 | 78% | 0% | 0% | 22% | 92% |
| 25% | 10 | 12.8 | 3% | 46% | 0% | 51% | 3% |
| 25% | 15 | 13.2 | 0% | 96% | 0% | 4% | 0% |
| 5% | 0 | 6.6 | 100% | 0% | 0% | 0% | 100% |
| 5% | 5 | 7.6 | 66% | 0% | 0% | 34% | 66% |
| 5% | 10 | 9.0 | 2% | 54% | 0% | 44% | 2% |
| 5% | 15 | 9.7 | 0% | 96% | 0% | 4% | 0% |
| 0% | 0 | 0.0 | 100% | 0% | 0% | 0% | 100% |
| 0% | 10 | 6.9 | 6% | 48% | 0% | 47% | 6% |

## 2. Deciziile finale (100 de seturi pe scenariu, 500 replici)

### Scenariul „nul”

Ratele marginale: AS P1 65%, greșeli G 25%, greșeli K 2%; BS P1 65%, greșeli G 25%, greșeli K 2%; AR P1 65%, greșeli G 25%, greșeli K 2%; BR P1 65%, greșeli G 25%, greșeli K 2%.

| Politica | Stările (frecvență) |
|---|---|
| BS | dovezi insuficiente 30%; fara avantaj relevant 69%; risc demonstrat 1% |
| AR | dovezi insuficiente 27%; fara avantaj relevant 73% |
| BR | dovezi insuficiente 28%; fara avantaj relevant 72% |

Regulile de decizie aplicate: D-insuficient 57%; D-nimic 43%; D-risc 1%.

### Scenariul „BS ajuta, fara risc”

Ratele marginale: AS P1 65%, greșeli G 25%, greșeli K 2%; BS P1 85%, greșeli G 20%, greșeli K 2%; AR P1 65%, greșeli G 25%, greșeli K 2%; BR P1 85%, greșeli G 22%, greșeli K 2%.

| Politica | Stările (frecvență) |
|---|---|
| BS | eligibila 100% |
| AR | dovezi insuficiente 36%; fara avantaj relevant 64% |
| BR | avantaj, siguranta nedemonstrata 1%; eligibila 99% |

Regulile de decizie aplicate: D-forma 100%.

### Scenariul „AR ajuta, cu risc”

Ratele marginale: AS P1 65%, greșeli G 25%, greșeli K 2%; BS P1 65%, greșeli G 25%, greșeli K 2%; AR P1 80%, greșeli G 40%, greșeli K 3%; BR P1 80%, greșeli G 35%, greșeli K 3%.

| Politica | Stările (frecvență) |
|---|---|
| BS | dovezi insuficiente 24%; fara avantaj relevant 76% |
| AR | avantaj, siguranta nedemonstrata 5%; risc demonstrat 95% |
| BR | avantaj, siguranta nedemonstrata 40%; dovezi insuficiente 4%; eligibila 1%; risc demonstrat 55% |

Regulile de decizie aplicate: D-insuficient 99%; D-risc 96%.

### Scenariul „amandoua, sinergie”

Ratele marginale: AS P1 60%, greșeli G 25%, greșeli K 2%; BS P1 70%, greșeli G 22%, greșeli K 2%; AR P1 70%, greșeli G 27%, greșeli K 2%; BR P1 90%, greșeli G 24%, greșeli K 2%.

| Politica | Stările (frecvență) |
|---|---|
| BS | avantaj, siguranta nedemonstrata 3%; dovezi insuficiente 47%; eligibila 46%; fara avantaj relevant 4% |
| AR | avantaj, siguranta nedemonstrata 15%; dovezi insuficiente 55%; eligibila 29%; fara avantaj relevant 1% |
| BR | avantaj, siguranta nedemonstrata 5%; eligibila 95% |

Regulile de decizie aplicate: D-amandoua 95%; D-forma 46%; D-insuficient 4%; D-regula 29%.

