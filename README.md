# Testador de Continuidade — 2× AAA, buzzer, LED e VU-meter

Testador de continuidade analógico para bancada (sem microcontrolador), em duas versões:

| | [Versão 1 — transistor](#versão-1--transistor) | [Versão 2 — LM393](#versão-2--comparador-lm393) |
|---|---|---|
| Limiar do bip | ~300 Ω (pilha nova) a ~150 Ω (pilha gasta) | **ajustável de 0 a ~45 Ω**, não muda com a carga das pilhas |
| Tensão nas pontas durante o teste | até 3 V | < 0,15 V com o componente abaixo do limiar |
| Consumo em repouso | praticamente zero | ~0,7 mA (precisa de chave liga/desliga) |
| Componentes | 1 transistor | LM393 + 1 transistor |

Nas duas versões, o **buzzer + LED** indicam continuidade e o **VU-meter** mostra de forma gradual o quanto a ligação é boa.

**Caixa 3D para impressão (versão 1):** veja a pasta [`caixa/`](caixa/README.md). Há duas opções: a caixa padrão e uma **versão compacta** (87 × 61 × 34 mm, com placa de 10 × 9 furos).

![Caixa](caixa/imagens/caixa_v1_montada.png)

---

# Versão 1 — transistor

Não precisa de chave liga/desliga: com as pontas abertas o consumo é praticamente zero.

- **Buzzer + LED** indicam continuidade (resistência baixa, até ~300 Ω com pilhas novas).
- **VU-meter** mostra de forma gradual o quanto a ligação é boa, o que ajuda a distinguir uma solda boa de uma junta fria ou de uma trilha com resistência alta.

## Esquema

![Esquema](imagens/esquema.png)

## Montagem em placa perfurada (16 × 14 furos, passo 2,54 mm)

![Placa perfurada](imagens/placa_perfurada.png)

## Lista de material

| Ref | Componente | Função |
|---|---|---|
| BT1 | 2× pilhas AAA (3 V) + suporte | Alimentação |
| Q1 | BC547, BC337 ou 2N2222 (NPN) | Chave do buzzer/LED |
| BZ1 | Buzzer **ativo** 3 V | Sinal sonoro |
| LED1 | LED vermelho 3 mm | Sinal visual |
| R5 | 100 Ω | Limita a corrente do LED (~10 mA) |
| R3 | 1 kΩ | Resistor de base |
| R4 | 470 Ω | Define o limiar do bip |
| R2 | 4,7 kΩ | Resistor em série com o VU |
| RV1 | Trimpot 22 kΩ | Calibração do fundo de escala do VU |
| D1, D2 | 2× 1N4148 em antiparalelo | Proteção do VU (soldados nos terminais dele) |
| VU | VU-meter ≈ 225 Ω | Indicação proporcional |

## Como funciona

- O VU-meter fica em série com o componente testado. R2 + RV1 limitam a corrente e permitem calibrar o fundo de escala; a faixa de 4,9 kΩ a 27 kΩ cobre instrumentos de ~110 µA a ~600 µA.
- Q1 só conduz quando a resistência entre as pontas é baixa o bastante para a base passar de ~0,65 V (divisor R3/R4). Aí o buzzer e o LED ligam.
- D1/D2 não interferem na leitura (no fundo de escala a queda no VU é de só ~55 mV) e protegem o ponteiro contra sobrecarga.

## Posição dos componentes

| Componente | Furos |
|---|---|
| R3 1 kΩ | C9 – G9 |
| R2 4,7 kΩ | B10 – F10 |
| R4 470 Ω | I9 – I13 |
| R5 100 Ω | N2 – N5 |
| Buzzer | + J2, − J5 |
| LED | ânodo N6, cátodo N7 |
| Q1 BC547 | C = J8, B = K8, E = L8 (face plana para baixo) |
| RV1 22 kΩ | E11, F11 (cursor), G11 |

## Ligações por baixo (fio nu / ponte de solda)

| Ligação | Furos |
|---|---|
| Barramento +3 V | A2 – P2 |
| Barramento GND | A13 – P13 |
| Buzzer − → coletor | J5 → J8 |
| Coletor → cátodo do LED | J7 → N7 |
| R5 → ânodo do LED | N5 → N6 |
| Base de Q1 → R3/R4 | K8 → K9 → G9 |
| Emissor → GND | L8 → L13 |
| Ponta − → R3 | A9 → C9 |
| Ponta − → R2 | B9 → B10 |
| R2 → trimpot | F10 → F11 → G11 |
| Trimpot → VU + | E11 → A11 |

## Fios para fora da placa

| Fio | Furo |
|---|---|
| Ponta + | A2 |
| Ponta − | A9 |
| VU + | A11 |
| VU − | A13 |
| Bateria + | P2 |
| Bateria − | P13 |

## Calibração

1. Antes de colocar as pilhas, deixe o RV1 no **máximo**.
2. Encoste uma ponta na outra.
3. Ajuste o RV1 até o ponteiro chegar ao fundo de escala (ou à marca "0 dB").
4. Recalibre quando as pilhas enfraquecerem.

## Comportamento esperado (simulado)

| Resistência entre as pontas | VU (pilha nova) | Buzzer/LED |
|---|---|---|
| 0 Ω | 100% | Liga |
| 100 Ω | ~95% | Liga |
| 300 Ω | ~84% | Liga (pilha nova) / fraco (pilha gasta) |
| 600 Ω | ~70% | Desligado |
| 2 kΩ | ~45% | Desligado |
| 10 kΩ | ~12% | Desligado |

## Observações

- O buzzer precisa ser **ativo**: ligado direto nas pilhas, ele já apita.
- Para um bip mais exigente, reduza R4 para 330 Ω (não use menos que ~220 Ω).
- Junções de diodos e transistores no sentido direto podem mover o VU e até bipar; isso é normal.
- Nunca teste circuitos energizados.

---

# Versão 2 — comparador LM393

O LM393 compara a tensão nas pontas com uma referência tirada da mesma bateria. Como as duas tensões caem juntas quando as pilhas enfraquecem, o **limiar fica fixo**: ele é definido só pela relação entre resistores (`limiar ≈ R1 × RV2 / R7`). Com os valores abaixo, o limiar é ajustável de 0 a ~45 Ω (sugestão: ~30 Ω).

## Esquema

![Esquema LM393](imagens/esquema_lm393.png)

## Montagem em placa perfurada (20 × 15 furos, passo 2,54 mm)

![Placa perfurada LM393](imagens/placa_perfurada_lm393.png)

## Lista de material

| Ref | Componente | Função |
|---|---|---|
| BT1 | 2× pilhas AAA (3 V) + suporte | Alimentação |
| SW1 | Chave liga/desliga | O LM393 consome em repouso |
| U1 | LM393 (DIP-8) + soquete | Comparador |
| Q1 | BC557 (PNP) | Liga o buzzer e o LED |
| BZ1 | Buzzer **ativo** 3 V | Sinal sonoro |
| LED1 | LED vermelho 3 mm | Sinal visual |
| R1 | 1 kΩ | Alimenta as pontas (corrente de teste ~3 mA) |
| R2 | 4,7 kΩ | Resistor em série com o VU |
| RV1 | Trimpot 22 kΩ | Calibração do fundo de escala do VU |
| R7 | 10 kΩ | Parte de cima do divisor de referência |
| RV2 | Trimpot 500 Ω (ou 470 Ω) | Ajuste do limiar |
| R6 | 10 kΩ | Filtro de entrada (com C1) |
| C1 | 100 nF | Filtro de entrada: evita bips falhando ao arrastar a ponta |
| C2 | 100 nF | Desacoplamento do LM393 |
| R8 | 2,2 kΩ | Resistor de base de Q1 |
| R9 | 10 kΩ | Mantém Q1 desligado |
| R5 | 100 Ω | Limita a corrente do LED |
| D1, D2 | 2× 1N4148 em antiparalelo | Proteção do VU (soldados nos terminais dele) |
| VU | VU-meter ≈ 225 Ω | Indicação proporcional |

## Como funciona

- **Pontas:** R1 (1 kΩ) liga o +3 V à ponta vermelha (nó S); a ponta preta é o GND. Com o componente testado entre as pontas, `V(S) = 3 V × Rx / (R1 + Rx)`; para 30 Ω isso dá só ~90 mV.
- **Referência:** R7 + RV2 formam um divisor da mesma bateria. O pino 2 (−) recebe essa referência, e o pino 3 (+) recebe V(S) já filtrada por R6/C1.
- **Saída:** quando V(S) fica abaixo da referência (Rx < limiar), a saída de coletor aberto (pino 1) vai a GND. Isso liga o PNP Q1, que alimenta o buzzer e o LED. Com as pontas abertas, a entrada + fica em 3 V, acima da faixa de modo comum, mas o LM393 aceita isso: como a outra entrada está dentro da faixa, a saída continua correta (fica desligada).
- **VU-meter:** o ramo R2 + RV1 + VU fica em paralelo com R1, então a corrente nele cai conforme Rx sobe. Com as pontas em curto, o ponteiro vai ao fundo de escala; em ~1 kΩ fica na metade.
- **U1B (segunda metade do LM393):** não é usada. Os pinos 5 e 6 vão ao GND e o pino 7 fica aberto.

## Posição dos componentes

| Componente | Furos |
|---|---|
| U1 LM393 | pinos 1–4 em J9, K9, L9, M9; pinos 8–5 em J6, K6, L6, M6 (chanfro à esquerda) |
| Q1 BC557 | E = D6, B = E6, C = F6 (face plana para cima; confira a pinagem do seu transistor) |
| R9 10 kΩ | E2 – E5 |
| R8 2,2 kΩ | E8 – I8 |
| R5 100 Ω | G10 – G13 |
| LED1 | ânodo H13, cátodo I13 |
| Buzzer | + D11, − D14 |
| C2 100 nF | K4 – L4 |
| R7 10 kΩ | K10 – O10 |
| R6 10 kΩ | L11 – P11 |
| C1 100 nF | L12 – M12 |
| RV2 500 Ω | K13, L13 (cursor), M13 |
| R1 1 kΩ | P2 – P6 |
| R2 4,7 kΩ | Q2 – Q5 |
| RV1 22 kΩ | Q6, R6 (cursor), S6 |

## Ligações por baixo (fio nu / ponte de solda)

| Ligação | Furos |
|---|---|
| Barramento +3 V | B2 – T2 |
| Barramento GND | B14 – T14 |
| +3 V → pino 8 | J2 – J6 |
| +3 V → emissor de Q1 | D2 – D6 |
| +3 V → C2 | K2 – K4 |
| +3 V → R7 | O2 – O10 |
| GND → C2, pinos 6, 5 e 4, C1, RV2 | L4 → L6 → M6 → M14 |
| LED → GND | I13 – I14 |
| Base de Q1 → R9 e R8 | E5 – E8 |
| Saída (pino 1) → R8 | I8 → J8 → J9 |
| Coletor → buzzer | F6 → F10 → D10 → D11 |
| Coletor → R5 | F10 – G10 |
| R5 → LED | G13 – H13 |
| Referência (pino 2) → R7 e RV2 | K9 – K13 |
| Entrada + (pino 3) → R6 e C1 | L9 – L12 |
| Cursor de RV2 → GND | L13 – M13 |
| Nó S (R1, R6) | P6 – P11 |
| Nó S → VU − | P8 – T8 |
| Nó S → ponta + | P10 – T10 |
| R2 → RV1 | Q5 – Q6 |
| RV1 → VU + | R6 → S6 → T6 |

## Fios para fora da placa

| Fio | Furo |
|---|---|
| +3 V (vindo da chave SW1) | B2 |
| Bateria − | B14 |
| VU + | T6 |
| VU − | T8 |
| Ponta + (vermelha) | T10 |
| Ponta − (preta) | T14 |

## Calibração

1. Coloque RV1 no **máximo** e RV2 no **mínimo**. Ligue a chave.
2. **VU:** encoste as pontas e ajuste RV1 até o ponteiro chegar ao fundo de escala. Faça este passo primeiro, porque RV1 influencia um pouco o limiar.
3. **Limiar:** coloque entre as pontas um resistor com o valor de limiar desejado (por exemplo 33 Ω). Gire RV2 devagar a partir do mínimo até o buzzer **começar** a tocar. Resistências menores que essa vão bipar; maiores, não.
4. Esse ajuste do limiar não precisa ser refeito quando as pilhas enfraquecem.

## Comportamento esperado (limiar ajustado em ~30 Ω)

| Resistência entre as pontas | VU | Buzzer/LED |
|---|---|---|
| 0 Ω | 100% | Liga |
| 10 Ω | ~99% | Liga |
| 30 Ω | ~97% | Limiar |
| 50 Ω | ~95% | Desligado |
| 100 Ω | ~90% | Desligado |
| 1 kΩ | ~48% | Desligado |
| 10 kΩ | ~8% | Desligado |

## Observações

- Consumo: ~0,7 mA em repouso (LM393 + divisor de referência) e ~40 mA com o buzzer e o LED ligados. Desligue a chave após o uso.
- Com o componente abaixo do limiar, a tensão nas pontas fica abaixo de ~0,15 V. Isso evita acender junções de semicondutores, então diodos e transistores em circuito normalmente **não** fazem bipar (o VU ainda pode mexer).
- O buzzer precisa ser **ativo**.
- Nunca teste circuitos energizados.

---

## Regenerar as imagens

```bash
pip install schemdraw matplotlib
python3 scripts/esquema.py imagens/esquema.png
python3 scripts/placa.py imagens/placa_perfurada.png
python3 scripts/esquema_lm393.py imagens/esquema_lm393.png
python3 scripts/placa_lm393.py imagens/placa_perfurada_lm393.png
```
