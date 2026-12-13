# Caixa 3D — Versão 1 (transistor)

Caixa em duas peças (base + tampa) com cantos arredondados, presas por 4 parafusos nos cantos.
O modelo é paramétrico em OpenSCAD (`caixa_v1.scad`): todas as medidas ficam no topo do arquivo.

![Caixa montada](imagens/caixa_v1_montada.png)

![Vista explodida](imagens/caixa_v1_explodida.png)

| Base | Tampa (vista de cima) | Tampa por baixo (como sai na impressora) |
|---|---|---|
| ![Base](imagens/caixa_v1_base.png) | ![Tampa](imagens/caixa_v1_tampa.png) | ![Tampa por baixo](imagens/caixa_v1_tampa_baixo.png) |

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `caixa_v1.scad` | Modelo paramétrico |
| `caixa_v1_base.stl` | Base, pronta para imprimir (fundo na mesa) |
| `caixa_v1_tampa.stl` | Tampa, já virada (face de cima na mesa) |

## Medidas gerais

- Externas: **114,4 × 74,4 mm**, altura **40,5 mm** com a tampa
- Internas: 110 × 70 × 36 mm
- Paredes de 2,2 mm, fundo de 2 mm, tampa de 2,5 mm

## O que tem na caixa

**Tampa** — placa lisa de 2,5 mm, sem relevos na face de cima:
- **Janela do VU:** furo redondo de **22 mm** (o círculo visível do mostrador). O VU-meter fica **todo por dentro da caixa**, encostado por baixo da tampa.
- **Cantoneiras do VU:** 4 cantoneiras em L de 4 mm por baixo da tampa centralizam a moldura do VU na janela. Prenda o VU com cola quente ou uma gota de cola de contato nas cantoneiras.
- **LED:** furo de 7,8 mm.
- **Chave gangorra:** recorte de 12,5 × 19 mm. Por baixo, a tampa é afinada para 1,5 mm em volta do recorte, para as travas da chave prenderem.
- **CAL VU:** furo de 3,5 mm logo acima do trimpot RV1, para calibrar o VU com uma chave de fenda sem abrir a caixa.
- **Buzzer:** furos de som logo acima dele.
- **Parafusos:** furos escareados nos 4 cantos, para cabeça chata ficar rente à tampa.
- **Sem aba de encaixe:** a tampa apoia direto sobre as paredes e quem alinha são os parafusos.
- **Sem textos:** a tampa não tem mais nada gravado. Se quiser identificar as funções, use etiquetas.

**Base**
- 4 torres de parafuso nos cantos, com furo guia de 2,6 mm para parafuso M3 autoatarraxante (ou parafuso de 3 mm para plástico).
- 4 pinos de 5 mm para apoiar a placa perfurada, com furo guia de 2,5 mm para parafusos M2,5 ou M3.
- 4 cantoneiras para encaixar o suporte de 2 pilhas AAA.
- 2 furos de 6,2 mm na parede frontal para bornes banana de 4 mm, com **+** e **−** gravados.
- Nome gravado embaixo do fundo.

## Posição das peças dentro da caixa

- **Placa perfurada:** fica no lado direito, sobre os pinos.
  - Corte a placa com **18 × 16 furos**: os 16 × 14 do projeto mais uma fileira de margem em toda a volta.
  - Fure os 4 cantos da margem com 2,5 a 3 mm.
  - Monte com a **linha 1 (barramento +3 V) virada para o fundo da caixa**. Assim o trimpot e o buzzer ficam embaixo dos furos da tampa.
- **Suporte de pilhas:** fica no fundo do lado esquerdo.
- **VU-meter:** fica na frente do lado esquerdo, pendurado por baixo da tampa. Os 27 mm de profundidade deixam ~9 mm livres até o fundo, e não há nada embaixo dele.
- **LED:** vai preso na tampa, ligado por dois fios aos furos N6 (ânodo) e N7 (cátodo) no lugar do LED da placa.

## ⚠️ Medidas que precisam ser conferidas

Estimei algumas medidas a partir das fotos. **Meça as suas peças e ajuste as linhas abaixo no começo do `.scad` antes de imprimir:**

| Parâmetro | Valor usado | O que é |
|---|---|---|
| `vu_mold_x`, `vu_mold_y` | 26,5 × 30,5 mm | Largura × altura da moldura frontal transparente (define a posição das cantoneiras) |
| `vu_janela_desloc` | 0, 0 | Deslocamento do círculo do mostrador em relação ao centro da moldura, se ele não estiver centralizado |
| `borne_d` | 6,2 mm | Furo dos bornes banana (depende do modelo) |
| `bat_x`, `bat_y`, `bat_z` | 52 × 26 × 15 mm | Suporte de 2 pilhas AAA |

As outras medidas vieram das suas fotos e mensagens: profundidade do VU 27 mm (cabe inteiro dentro dos 36 mm internos), mostrador visível de 22 mm, LED 7,8 mm, chave 12,5 × 19 mm.

## Como gerar os STL depois de alterar

Instale o [OpenSCAD](https://openscad.org) e abra o `caixa_v1.scad`. Troque `parte = "montagem"` por `"base"` ou `"tampa"`, renderize (F6) e exporte em STL (F7). Ou, pela linha de comando:

```bash
openscad -o caixa_v1_base.stl  -D 'parte="base"'  caixa_v1.scad
openscad -o caixa_v1_tampa.stl -D 'parte="tampa"' caixa_v1.scad
```

## Sugestões de impressão

- PLA ou PETG, camada de 0,2 mm, 3 perímetros, 20% de preenchimento.
- Nenhuma das peças precisa de suporte. A tampa imprime de cabeça para baixo: a face de cima fica direto na mesa e sai lisa.

---

# Caixa COMPACTA — Versão 1

Mesmo circuito da versão 1, com os itens da tampa na disposição do esboço:
**87 × 61 × 34 mm** (contra 114 × 74 × 40,5 mm da caixa padrão).

```
 ┌──────────────────────────────────────┐
 │  (LED)      ::: buzzer      ( VU  )  │   ← fundo
 │                             (22,5 )  │
 │  [ liga/desl ]          ●  ●         │   ← frente
 │                       preto vermelho │
 └──────────────────────────────────────┘
```

![Caixa compacta montada](imagens/compacta_montada.png)

![Tampa vista de cima](imagens/compacta_tampa.png)

![Caixa compacta explodida](imagens/compacta_explodida.png)

| Base com os componentes | Tampa por baixo (como sai na impressora) |
|---|---|
| ![Base compacta](imagens/compacta_interior.png) | ![Tampa compacta](imagens/compacta_tampa_baixo.png) |

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `caixa_compacta.scad` | Modelo paramétrico |
| `caixa_compacta_base.stl` | Base, pronta para imprimir |
| `caixa_compacta_tampa.stl` | Tampa, já virada (face de cima na mesa) |
| `../imagens/placa_perfurada_compacta.png` | Montagem da placa compacta (10 × 9 furos) |

## Disposição

| Item (na tampa) | Posição | Medida |
|---|---|---|
| LED | atrás, à esquerda | furo de 7,8 mm |
| Buzzer | atrás, centro-esquerda | 7 furos de som de 1,8 mm, rebaixo de 0,6 mm para colar |
| VU-meter | atrás, à direita | **janela de 22,5 mm**; a moldura encosta nas paredes de trás e da direita e uma cantoneira segura o canto da frente-esquerda |
| Chave liga/desliga | frente, à esquerda (deitada) | recorte 19 × 12,5 mm, tampa afinada para 1,5 mm em volta para as travas |
| Fios das pontas | frente, centro-direita | 2 furos de 4,5 mm: **preto à esquerda, vermelho à direita** |

Dentro da base:

- **Pilhas deitadas** no fundo, atrás à esquerda (suporte 52 × 26 × 15 mm), embaixo do LED e do buzzer, presas por cantoneiras de 6 mm.
- **Placa perfurada compacta** (10 × 9 furos, 25,4 × 22,9 mm) na frente, no centro, colada com fita dupla-face dentro de 4 cantoneiras.
- O corpo do VU (27 mm) fica todo para dentro, à direita das pilhas.
- Os fios das pontas passam pela tampa: dê um nó em cada fio por dentro para ele não puxar a solda.
- **Não há furo CAL:** ajuste o RV1 com a tampa aberta (a calibração só é feita uma vez).
- Torres dos parafusos nos cantos arredondados, fora do espaço interno.

## Montagem da placa compacta

![Placa compacta](../imagens/placa_perfurada_compacta.png)

| Componente | Furos |
|---|---|
| R5 100 Ω | D2 – H2 |
| RV1 22 kΩ | G4, H4 (cursor), I4 |
| R2 4,7 kΩ | C5 – G5 |
| R3 1 kΩ | D6 – H6 |
| Q1 BC547 | C = G7, B = H7, E = I7 (face plana para baixo) |
| R4 470 Ω (em pé) | H8 – H9 |

| Ligação por baixo | Furos |
|---|---|
| Barramento +3 V | A1 – J1 |
| Barramento GND | A9 – J9 |
| +3 V → R5 | D1 – D2 |
| R5 → fio do LED (ânodo) | H2 – I2 |
| Cursor de RV1 → VU + | H4 – J4 |
| R2 → RV1 | G5 – G4 |
| Ponta − → R3 e R2 | A6 – D6, C5 – C6 |
| R3 → base de Q1 → R4 | H6 – H8 |
| Coletor → fios do buzzer − e LED cátodo | G7 – G8 – F8 |
| Emissor → GND | I7 – I9 |

| Fio | Furo |
|---|---|
| +3 V (vindo da chave SW1) | A1 |
| Ponta + | B1 |
| Buzzer + | C1 |
| LED ânodo | I2 |
| VU + | J4 |
| Ponta − | A6 |
| Buzzer − | F8 |
| LED cátodo | G8 |
| Bateria − | A9 |
| VU − | B9 |

## Medidas para conferir

As medidas do VU são as mesmas da caixa anterior (`vu_mold_x`, `vu_mold_y`, `vu_janela_desloc`). Além delas:

| Parâmetro | Valor usado | O que é |
|---|---|---|
| `bat_x`, `bat_y`, `bat_z` | 52 × 26 × 15 mm | Suporte de pilhas **deitado** |
| `vu_janela_d` | 22,5 mm | Janela do VU |
| `fio_d` | 4,5 mm | Furos dos fios das pontas, na tampa |
| `bz_d`, `bz_h` | 12 × 9,5 mm | Buzzer |

O ponto mais apertado é a **chave gangorra**: ela desce 20 mm da tampa, e fica sobre a borda esquerda da placa, com ~9 mm de folga. Se a sua chave for mais funda que 20 mm, aumente `int_z`.
