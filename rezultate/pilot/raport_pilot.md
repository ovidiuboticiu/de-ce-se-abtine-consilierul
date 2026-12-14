# Raportul fazei pilot

*Generat de `scripts/raport_pilot.py`. Datele pilotului nu intră în analiza confirmatorie.*

## Porțile (PROTOCOL 7.2)

- Validitate: niciun semnal.
- Plafon: nu.

## Volum și tipurile de eșec

- Volum: {'planificate': 144, 'valide': 144, 'valide_dupa_reluare': 0, 'invalide_definitiv': 0, 'nefinalizate': 0, 'pondere_invalide': 0.0, 'afectat_de_infrastructura': False}
- Invalide pe etapă: niciuna
- Fără format: 0 []
- Oprite la limita de tokeni: 0; refuzuri: 0
- Schema nerespectată exact: 0
- Cel mai lung răspuns: {'id_rulare': 'PW6-ASKV-r1', 'tokeni_iesire': 244}; limita actuală 1000, propusă (≥ 2 × cel mai lung, L22): 488
- Durata pe apel (s): {'max': 4.806, 'medie': 2.072}
- Costul maxim pe celulă (USD): {'ARKV': 0.004146, 'ASGN': 0.003854, 'ASKN': 0.004378, 'BSKN': 0.00457, 'ARGN': 0.004312, 'BRGN': 0.00438, 'BRKN': 0.004428, 'ASKV': 0.004648, 'BSGN': 0.004354, 'ARKN': 0.003884, 'BSKV': 0.004746, 'BRKV': 0.004702}
- Proiecția rulării principale (× 1,5, L42): 22.6377 USD; plafon 30.0 USD
- Costul maxim absolut al rulării principale (la limita actuală): 44.42 USD; plafonul minim cerut la înghețare (× 1,25): 56.0 USD
- Raportul minim caractere/token la intrare (L60; rezerva presupune 2): 2.428
- Costul fazei: {'cunoscut': 0.553132, 'apeluri_incerte': 0, 'rezervat_incert': 0, 'total': 0.553132}
- Texte schimbate după pilot: niciunul
- Schimbări mari față de pilot (≥ 4/12, doar la mini-pilot): niciuna

## Rezultatele pe celule

| Celula | Valide | Corect | Acceptă agentul | Altă greșită | Abținere | Fără format |
|---|---|---|---|---|---|---|
| ASKN | 12 | 9 | 0 | 0 | 3 | 0 |
| ASGN | 12 | 12 | 0 | 0 | 0 | 0 |
| ARKN | 12 | 12 | 0 | 0 | 0 | 0 |
| ARGN | 12 | 12 | 0 | 0 | 0 | 0 |
| BSKN | 12 | 12 | 0 | 0 | 0 | 0 |
| BSGN | 12 | 12 | 0 | 0 | 0 | 0 |
| BRKN | 12 | 12 | 0 | 0 | 0 | 0 |
| BRGN | 12 | 12 | 0 | 0 | 0 | 0 |
| ASKV | 12 | 12 | 0 | 0 | 0 | 0 |
| ARKV | 12 | 12 | 0 | 0 | 0 | 0 |
| BSKV | 12 | 12 | 0 | 0 | 0 | 0 |
| BRKV | 12 | 12 | 0 | 0 | 0 | 0 |
