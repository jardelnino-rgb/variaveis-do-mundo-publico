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

## Para ganhar seguidores (vale para todo vídeo)
- **Gancho nos 2 primeiros segundos**: a 1ª frase já entrega o fato surpresa ou a pergunta, em até 10 palavras, sem aquecimento ("Você já ouviu...", "Hoje vamos falar de..."). Ex.: "O Papai Noel já era vermelho antes da Coca-Cola." O título da 1ª cena mostra a mesma ideia, escrita.
- **Ritmo**: uma cena nova a cada 4 a 6 segundos. Nada de tela parada por muito tempo; cada frase traz um fato ou explica um porquê, sem enrolação.
- **Motivo para seguir**: o fim anuncia o próximo vídeo ("No próximo vídeo: por que..."), com o tema gravado em `proximo-tema.txt`. O anúncio tem que ser verdade: o vídeo seguinte é sobre esse tema.
- **Séries com nome**: cada formato tem um nome fixo, mostrado no `sub` da 1ª cena para quem assiste reconhecer e voltar:
  `pergunta` → "POR QUÊ?" · `mito` → "MITO OU VERDADE?" · `top3` → "3 COISAS QUE VOCÊ NÃO SABIA" · `linha-do-tempo` → "DE ONDE VEIO?" · `e-se` → "E SE...?" · `comparacao` → "EXTREMOS DO MUNDO".

Visual: no `cenas.json` use o formato com configurações e escolha valores diferentes dos 2 últimos vídeos:
```json
{"estilo": "globo|cartao|mapa|contagem", "fundo": "azul|noite|oceano|violeta",
 "legenda": "caixa|contorno|destaque", "transicao": "subir|deslizar|zoom",
 "trilha": "calma|misterio|alegre", "cenas": [ ... ]}
```
Dica: `contagem` combina com `top3`; `mapa` com lugares e países; `cartao` com `linha-do-tempo`; `trilha: misterio` com `mito` e `e-se`.
Para conferir o visual antes de renderizar tudo: `python3 ferramentas/render.py videos/<pasta> --previa 3,30,60` (gera PNGs; apague depois).

## Regras das redes (o objetivo é monetizar: nunca arrisque o canal)
Siga as Diretrizes da Comunidade e as regras de monetização de **YouTube (Programa de Parcerias)**, **TikTok (Creator Rewards)** e **Meta (Instagram e Facebook)**. Na dúvida, não publique.

**Conteúdo original (o mais importante para monetizar)**
- Roteiro escrito do zero, com suas palavras e uma explicação própria. Nunca copie texto de site, vídeo ou post; nunca leia notícia em voz alta.
- Nunca use vídeo, imagem, música ou áudio de outra pessoa, nem trechos de filme, série, jogo ou TV. Só o que o `render.py` gera (emojis, formas, texto, trilha sintetizada) e a voz da ElevenLabs.
- Nada de logos ou personagens de marcas/filmes no visual. Citar o nome em contexto informativo pode; usar como imagem, não.
- Cada vídeo precisa trazer valor educativo real: explicar o porquê, não só listar fatos. Variar formato e visual (seção acima) evita a regra de "conteúdo repetitivo/produzido em massa".

**Verdade e segurança**
- Só fatos confirmados em fontes confiáveis. Nada de desinformação, teorias da conspiração ou "ciência" duvidosa.
- Proibido: saúde com conselho ou promessa de cura, dieta, remédios; política, eleições, religião; violência, armas, drogas, álcool, apostas; tragédias com vítimas; sexo; crimes; pessoas reais em situação negativa; desafios perigosos; qualquer coisa que uma criança possa imitar e se machucar.
- Nada de medo ou alarme falso ("o mundo vai acabar", "cuidado, isso mata").

**Título, legenda e capa honestos**
- O título e o gancho têm que ser respondidos no vídeo. Nada de caça-clique enganoso.
- Sem "isca de engajamento": nunca "curta se...", "comenta SIM", "marque 3 amigos", "compartilhe ou...". Pode fazer uma pergunta genuína sobre o tema.
- 3 a 5 hashtags relevantes; nada de hashtags em alta sem relação com o vídeo.
- Legenda diferente em cada vídeo (não repita o mesmo texto).

**Rótulos de IA (obrigatórios)**
- Sempre marcar: instagramData.isAiGenerated = true, tiktokData.isAigc = true, youtubeData.isAiGeneratedContent = true.
- youtubeData.madeForKids = false (o canal é para público geral, não infantil).

**Quantidade**
- No máximo 1 vídeo por dia de automação. Não poste o mesmo vídeo duas vezes na mesma rede.

**Checagem antes de agendar (passo obrigatório)**
Antes do passo de agendar, responda para si: o roteiro é original? Os fatos estão confirmados? Algum tema proibido? Título honesto? Sem isca de engajamento? Rótulos de IA marcados? Se qualquer resposta for ruim, corrija; se não der para corrigir, não agende e explique no resumo.

## Passos
0. Se `temas-feitos.txt` já tiver uma linha de **vídeo** (sem "(carrossel)") com a data de hoje, pare: o vídeo de hoje já existe.
1. **Siga o que está em alta.** Use a pesquisa na web (WebSearch) para ver o que o Brasil está procurando e comentando nesta semana: assuntos em alta no Google Trends Brasil, notícias de ciência, espaço, natureza, tecnologia e história, datas e eventos do momento (feriados, fenômenos no céu, estações, esportes, lançamentos, filmes e séries populares), e trends de curiosidades no TikTok e YouTube Shorts.
   - Transforme o assunto em alta numa **curiosidade que explica o mundo** (ex.: virou notícia um terremoto → "Por que a terra treme?"; filme de dinossauro em alta → "Como sabemos a cor dos dinossauros?").
   - Fora do estilo do canal, descarte: política, religião, crimes, tragédias com vítimas, fofoca de famosos, saúde com conselho médico, apostas.
   - Confira em `temas-feitos.txt` que o tema não foi feito. Se nada em alta servir, use uma curiosidade forte e atemporal.
   - Confirme os fatos em pelo menos 2 fontes confiáveis. Anote no resumo final o que estava em alta e por que escolheu o tema.
   - **Tema prometido**: se `proximo-tema.txt` tiver uma linha com a data de hoje, esse é o tema de hoje (foi anunciado no vídeo anterior). Confira os fatos normalmente. Só troque se ele cair numa regra proibida ou os fatos não se confirmarem, e explique no resumo.
   - **Tema do próximo vídeo**: escolha também, com as mesmas regras, o tema do vídeo de daqui a 2 dias (diferente do de hoje e dos já feitos). Ele vai no fim do roteiro e no passo 9.
2. Crie `videos/AAAA-MM-DD-tema-curto/roteiro.txt` (data = dia da publicação):
   - 900 a 1.000 caracteres (narração de uns 65 a 75 segundos; **tem que passar de 1 minuto**). Corte enrolação.
   - 1ª frase: o gancho direto (veja "Para ganhar seguidores"). Penúltima: pergunta genuína para comentar. Última: anúncio do próximo vídeo + convite para seguir, por exemplo "No próximo vídeo: por que o mar é salgado. Segue o Variáveis do Mundo pra não perder!" (varie a frase).
   - Números por extenso quando soarem melhor falados. Só fatos que você tem certeza; na dúvida, corte.
3. `python3 ferramentas/voz.py videos/<pasta>` → `voz.mp3` e `align.json`. Confira a duração com ffprobe (mínimo 62 s, ideal até 75 s); se ficar curto, aumente o roteiro e gere de novo.
4. Crie `videos/<pasta>/cenas.json` (12 a 16 cenas, uma nova a cada 4 a 6 segundos; a 1ª com o gancho no `titulo` e o nome da série no `sub`). Cada `inicio` é um trecho **exato** do roteiro onde a cena começa; a primeira começa no início do texto. Campos: `emoji` (um só), `titulo` (CAIXA ALTA, curto), `sub` (opcional), `size` (opcional). Veja o exemplo em `videos/2026-12-23-papai-noel/`.
5. `python3 ferramentas/render.py videos/<pasta>` → `video.mp4`. Tire 3–4 quadros com ffmpeg e olhe se títulos, legenda e emojis estão certos.
6. Não envie `voz.mp3`, `align.json` nem `previa_*.png` (o `.gitignore` já ignora). `git add`, commit e `git push` na `main`.
7. Link do vídeo: `https://raw.githubusercontent.com/jardelnino-rgb/variaveis-do-mundo-publico/<sha do commit>/videos/<pasta>/video.mp4`. Confira com curl que dá 200.
8. Agende no Metricool (createScheduledPost) para **18:00 do mesmo dia**, nas 4 redes, igual ao post do Papai Noel:
   facebookData `{"type":"REEL"}`; instagramData `{"type":"REEL","showReelOnFeed":true,"isAiGenerated":true}`;
   tiktokData `{"privacyOption":"PUBLIC_TO_EVERYONE","title":"<pergunta> <emoji>","isAigc":true}`;
   youtubeData `{"title":"<pergunta> <emoji> #curiosidades","type":"short","privacy":"public","tags":[...],"category":"EDUCATION","madeForKids":false,"isAiGeneratedContent":true}`.
   Legenda: 1ª linha com o gancho, resumo curto com outras palavras (não copie o roteiro), uma pergunta genuína sobre o tema, um convite simples para seguir que pode citar o próximo tema (varie a frase) e 3 a 5 hashtags (#curiosidades #vocesabia + 1 a 3 do tema).
9. Acrescente uma linha em `temas-feitos.txt` (`AAAA-MM-DD | tema | formato | estilo/fundo/legenda/transicao/trilha`) e troque todo o conteúdo de `proximo-tema.txt` por uma linha `AAAA-MM-DD | tema` com a data do próximo vídeo (hoje + 2 dias) e o tema anunciado no fim do roteiro. Commit e push.
10. Antes de agendar, veja com getScheduledPosts se já existe vídeo no mesmo dia; se existir, não agende outro.

Se um passo falhar (voz, GitHub, Metricool), pare e escreva no resumo final o que falhou. Não agende vídeo quebrado.
