# Caixa 3D — Versão 1 (transistor)

Caixa em duas peças (base + tampa) com cantos arredondados, presas por 4 parafusos nos cantos.
O modelo é paramétrico em OpenSCAD (`caixa_v1.scad`): todas as medidas ficam no topo do arquivo.

![Caixa montada](imagens/caixa_v1_montada.png)

![Vista explodida](imagens/caixa_v1_explodida.png)

| Base | Tampa (vista de cima) |
|---|---|
| ![Base](imagens/caixa_v1_base.png) | ![Tampa](imagens/caixa_v1_tampa.png) |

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

**Tampa**
- **VU-meter:** furo redondo para o corpo traseiro e rebaixo de 1 mm onde a moldura frontal assenta, com um friso decorativo em volta.
- **LED:** furo de 7,8 mm.
- **Chave gangorra:** recorte de 12,5 × 19 mm. Por baixo, a tampa é afinada para 1,5 mm em volta do recorte, para as travas da chave prenderem.
- **CAL VU:** furo de 3,5 mm logo acima do trimpot RV1, para calibrar o VU com uma chave de fenda sem abrir a caixa.
- **Buzzer:** furos de som logo acima dele.
- **Textos gravados:** CONTINUIDADE, LED, LIGA e CAL VU.
- **Parafusos:** furos escareados nos 4 cantos.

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
- **VU-meter:** fica na frente do lado esquerdo, sem nada embaixo dele.
- **LED:** vai preso na tampa, ligado por dois fios aos furos N6 (ânodo) e N7 (cátodo) no lugar do LED da placa.

## ⚠️ Medidas que precisam ser conferidas

Estimei algumas medidas a partir das fotos. **Meça as suas peças e ajuste as linhas abaixo no começo do `.scad` antes de imprimir:**

| Parâmetro | Valor usado | O que é |
|---|---|---|
| `vu_corpo_d` | 18,5 mm | Diâmetro do corpo branco atrás do VU (o que passa pela tampa) |
| `vu_mold_x`, `vu_mold_y` | 26,5 × 30,5 mm | Largura × altura da moldura frontal transparente |
| `borne_d` | 6,2 mm | Furo dos bornes banana (depende do modelo) |
| `bat_x`, `bat_y`, `bat_z` | 52 × 26 × 15 mm | Suporte de 2 pilhas AAA |

As outras medidas vieram das suas fotos: profundidade do VU 27 mm, mostrador de 22 mm, LED 7,8 mm, chave 12,5 × 19 mm.

## Como gerar os STL depois de alterar

Instale o [OpenSCAD](https://openscad.org) e abra o `caixa_v1.scad`. Troque `parte = "montagem"` por `"base"` ou `"tampa"`, renderize (F6) e exporte em STL (F7). Ou, pela linha de comando:

```bash
openscad -o caixa_v1_base.stl  -D 'parte="base"'  caixa_v1.scad
openscad -o caixa_v1_tampa.stl -D 'parte="tampa"' caixa_v1.scad
```

## Sugestões de impressão

- PLA ou PETG, camada de 0,2 mm, 3 perímetros, 20% de preenchimento.
- Nenhuma das peças precisa de suporte. A tampa imprime de cabeça para baixo: a face de cima fica lisa e os textos saem gravados nela.
