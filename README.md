# Testador de Continuidade — 2× AAA, buzzer, LED e VU-meter

Testador de continuidade simples para bancada, totalmente analógico (sem microcontrolador).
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

## Regenerar as imagens

```bash
pip install schemdraw matplotlib
python3 scripts/esquema.py imagens/esquema.png
python3 scripts/placa.py imagens/placa_perfurada.png
```
