# Possível design final da estação (conceito)

![Design final da estação](design-final-estacao.png)

Desenho conceitual, **fora de escala**, do produto físico completo. As medidas definitivas saem da P1 (medidas reais das peças e do local) e do desenho 3D (P3).

## Partes
| Nº | Parte | Sensores / função |
|---|---|---|
| 1 | Anemômetro de conchas impresso (PETG/ASA branco) | 2 × rolamento 608ZZ, ímã + A3144 → GPIO27 |
| 2 | Cata-vento (direção do vento) | AS5600 + ímã diametral → GPIO35 (zero ajustado no norte) |
| 3 | Mastro de eletroduto 3/4" galvanizado (1,5–2 m) com travessa | sustenta tudo |
| 4 | Abrigo de radiação impresso (7–8 pratos em barras M5) | BME280 + DHT22, na sombra e ventilados |
| 5 | Caixa IP65 | ESP32 na placa expansora de 30 pinos com bornes (detalhe A) |
| 6 | "U" invertido de PVC 75 mm com tela | PMS7003 + MQ135, aberturas para baixo |
| 7 | Pluviômetro de báscula impresso | funil Ø 160 mm, ímã + A3144 → GPIO26, 0,2 mm por tombo (detalhe C) |
| 8 | Cabos manga 4 vias | sensores até a caixa |
| 9 | Energia | fonte 5 V dentro de casa + cabo 2 × 0,75 mm² até VIN/GND |
| 10 | Prensa-cabos PG7/PG9 por baixo + dreno de 3 mm | vedação da caixa |

Detalhes no desenho: **A** dentro da caixa IP65, **B** eixo do anemômetro e do cata-vento em corte, **C** pluviômetro de báscula em corte.

## Regras de instalação mostradas
- Abrigo e "U" a **1,5–3 m** do chão, **≥ 1 m da parede**, face **sul** (sombra).
- Anemômetro e cata-vento no **topo do mastro**, livres de obstáculos.
- Pluviômetro **nivelado**, longe de beirais e árvores.

## Como regenerar
`python3 gerar_design_final.py` gera o `design-final-estacao.svg` (o PNG é o SVG exportado em 2×).
