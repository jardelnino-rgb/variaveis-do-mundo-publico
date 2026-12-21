# Automação na nuvem: um vídeo a cada 2 dias

A tarefa programada segue estes passos. Tudo roda na nuvem; o PC pode estar desligado.

## Canal
- **Variáveis do Mundo**: curiosidades que explicam o mundo (ciência, história, natureza, corpo humano, espaço, animais, comida, datas do momento).
- Português do Brasil, tom leve e animado. Público geral; nada de política, religião, tragédia, saúde com conselho médico ou tema polêmico.
- Metricool: brand `9100748`, fuso `America/Sao_Paulo`, redes facebook, instagram, tiktok, youtube.

## Variar sempre (para não parecer conteúdo repetitivo)
Cada vídeo tem que ser diferente do anterior **no formato do roteiro e no visual**. Veja em `temas-feitos.txt` o formato e o estilo dos 3 últimos vídeos e **não repita** nenhum dos 2 últimos.

Formatos de roteiro (escolha um):
- `pergunta`: pergunta curiosa → explicação em passos → fato surpresa no fim.
- `mito`: "Todo mundo acha que... mas é mentira" → o que é verdade e por quê.
- `top3`: "3 coisas que você não sabia sobre..." → três fatos numerados.
- `linha-do-tempo`: a história em 3 a 5 datas, de antigamente até hoje.
- `e-se`: "E se...?" (ex.: "E se a Terra parasse de girar?") → consequências explicadas pela ciência.
- `comparacao`: dois extremos (o maior vs. o menor, o mais quente vs. o mais frio).
Varie também o gancho (pergunta, número chocante, "você está fazendo isso errado", desafio) e a chamada final.

Visual: no `cenas.json` use o formato com configurações e escolha valores diferentes dos 2 últimos vídeos:
```json
{"estilo": "globo|cartao|mapa|contagem", "fundo": "azul|noite|oceano|violeta",
 "legenda": "caixa|contorno|destaque", "transicao": "subir|deslizar|zoom",
 "trilha": "calma|misterio|alegre", "cenas": [ ... ]}
```
Dica: `contagem` combina com `top3`; `mapa` com lugares e países; `cartao` com `linha-do-tempo`; `trilha: misterio` com `mito` e `e-se`.
Para conferir o visual antes de renderizar tudo: `python3 ferramentas/render.py videos/<pasta> --previa 3,30,60` (gera PNGs; apague depois).

## Passos
0. Se `temas-feitos.txt` já tiver uma linha de **vídeo** (sem "(carrossel)") com a data de hoje, pare: o vídeo de hoje já existe.
1. **Siga o que está em alta.** Use a pesquisa na web (WebSearch) para ver o que o Brasil está procurando e comentando nesta semana: assuntos em alta no Google Trends Brasil, notícias de ciência, espaço, natureza, tecnologia e história, datas e eventos do momento (feriados, fenômenos no céu, estações, esportes, lançamentos, filmes e séries populares), e trends de curiosidades no TikTok e YouTube Shorts.
   - Transforme o assunto em alta numa **curiosidade que explica o mundo** (ex.: virou notícia um terremoto → "Por que a terra treme?"; filme de dinossauro em alta → "Como sabemos a cor dos dinossauros?").
   - Fora do estilo do canal, descarte: política, religião, crimes, tragédias com vítimas, fofoca de famosos, saúde com conselho médico, apostas.
   - Confira em `temas-feitos.txt` que o tema não foi feito. Se nada em alta servir, use uma curiosidade forte e atemporal.
   - Confirme os fatos em pelo menos 2 fontes confiáveis. Anote no resumo final o que estava em alta e por que escolheu o tema.
2. Crie `videos/AAAA-MM-DD-tema-curto/roteiro.txt` (data = dia da publicação):
   - 1.050 a 1.250 caracteres (narração de 1min10 a 1min25; **tem que passar de 1 minuto**).
   - 1ª frase: gancho com pergunta. Última: pergunta para comentar + "Segue o Variáveis do Mundo para mais curiosidades!".
   - Números por extenso quando soarem melhor falados. Só fatos que você tem certeza; na dúvida, corte.
3. `python3 ferramentas/voz.py videos/<pasta>` → `voz.mp3` e `align.json`. Confira a duração com ffprobe (mínimo 62 s); se ficar curto, aumente o roteiro e gere de novo.
4. Crie `videos/<pasta>/cenas.json` (8 a 12 cenas). Cada `inicio` é um trecho **exato** do roteiro onde a cena começa; a primeira começa no início do texto. Campos: `emoji` (um só), `titulo` (CAIXA ALTA, curto), `sub` (opcional), `size` (opcional). Veja o exemplo em `videos/2026-12-23-papai-noel/`.
5. `python3 ferramentas/render.py videos/<pasta>` → `video.mp4`. Tire 3–4 quadros com ffmpeg e olhe se títulos, legenda e emojis estão certos.
6. Não envie `voz.mp3`, `align.json` nem `previa_*.png` (o `.gitignore` já ignora). `git add`, commit e `git push` na `main`.
7. Link do vídeo: `https://raw.githubusercontent.com/jardelnino-rgb/variaveis-do-mundo-publico/<sha do commit>/videos/<pasta>/video.mp4`. Confira com curl que dá 200.
8. Agende no Metricool (createScheduledPost) para **18:00 do mesmo dia**, nas 4 redes, igual ao post do Papai Noel:
   facebookData `{"type":"REEL"}`; instagramData `{"type":"REEL","showReelOnFeed":true,"isAiGenerated":true}`;
   tiktokData `{"privacyOption":"PUBLIC_TO_EVERYONE","title":"<pergunta> <emoji>","isAigc":true}`;
   youtubeData `{"title":"<pergunta> <emoji> #curiosidades","type":"short","privacy":"public","tags":[...],"category":"EDUCATION","madeForKids":false,"isAiGeneratedContent":true}`.
   Legenda: resumo curto, pergunta para comentar, "Segue para mais curiosidades!" e 5 hashtags (#curiosidades #vocesabia + 3 do tema).
9. Acrescente uma linha em `temas-feitos.txt` (`AAAA-MM-DD | tema | formato | estilo/fundo/legenda/transicao/trilha`), commit e push.
10. Antes de agendar, veja com getScheduledPosts se já existe vídeo no mesmo dia; se existir, não agende outro.

Se um passo falhar (voz, GitHub, Metricool), pare e escreva no resumo final o que falhou. Não agende vídeo quebrado.
