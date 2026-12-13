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
