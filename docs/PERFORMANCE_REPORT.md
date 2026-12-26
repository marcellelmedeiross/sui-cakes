# Relatório de desempenho

Lighthouse 12, local, servidor com brotli, uma execução por cenário (variação normal de ±5 pontos).

| Métrica | Mobile antes | Mobile depois | Desktop antes | Desktop depois |
|---|---|---|---|---|
| Performance | 63 | **77** | 95 | 96 |
| Acessibilidade | 100 | 100 | 100 | 100 |
| Boas práticas | 100 | 100 | 100 | 100 |
| SEO | 91 | **100** | — | 100 |
| LCP | 3,5 s | 3,2 s | 0,9 s | 0,6 s |
| TBT | 990 ms | **460 ms** | — | 0 ms |
| FCP | 1,7 s | 1,4 s | — | 0,4 s |
| CLS | 0 | 0 | 0 | 0 |
| Elementos no DOM | 13.102 | **2.505** | — | 2.511 |
| Peso da página inicial | 2.151 KiB | 1.795 KiB | — | — |

## O que mudou
- Cardápio monta cada aba só quando aberta (era 10.433 elementos de uma vez).
- Fontes locais em WOFF2 (Jost, Fraunces, Pinyon Script), com `font-display: swap` e preload; saiu a requisição bloqueante ao Google.
- 112 fotos em WebP qualidade 82, só onde a economia passou de 10% (4.846 → 3.763 KB). Fotos originais mantidas no repositório.
- Preload do primeiro pôster do vídeo da capa.

## O que continua
- LCP mobile de 3,2 s vem do vídeo da capa. Melhorar mais exigiria trocar o primeiro vídeo por foto ou reduzir sua resolução, o que muda a composição aprovada — não foi feito.
- `sueli.jpg` (1000×1171) ainda é maior que o tamanho exibido. Versões responsivas (`srcset`) ficaram para uma próxima rodada.
