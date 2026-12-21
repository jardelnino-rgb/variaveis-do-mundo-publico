# Automação na nuvem: 4 vídeos por dia

A tarefa programada roda 4 vezes por dia (9h, 12h, 15h e 18h, fuso America/Sao_Paulo) e cada rodada faz **um** vídeo, seguindo estes passos.

## Sem gravar no GitHub
A tarefa só **lê** este repositório (clone público, sem push): regras, `ferramentas/` e fontes. Nada é enviado ao GitHub.
- Pasta de trabalho de cada vídeo: `/mnt/project-files/variaveis-do-mundo/videos/<pasta>/` (se `/mnt/project-files` não existir, use uma pasta temporária). Onde este texto diz `videos/<pasta>`, é essa pasta: rode os scripts de dentro do clone passando o caminho completo (ex.: `python3 ferramentas/render.py /mnt/project-files/variaveis-do-mundo/videos/<pasta>`).
- O vídeo vai direto para o Buffer (passo 7). O Metricool usa o link do arquivo que o Buffer devolve.
- O histórico (temas feitos, tema prometido) vem dos posts do Buffer (passo 1). `temas-feitos.txt` do repositório só guarda os vídeos antigos, até 27/12/2026.
- Voz, abertura, formato e visual seguem o **Rodízio** abaixo, calculado pela data e pelo horário, sem precisar de arquivo.

## Rodízio (sem repetir o vídeo anterior)
`n` = 4 × (dia do ano, 1 a 366) + horário (12h = 0, 15h = 1, 18h = 2, 21h = 3). Cada item usa `n` dividido pelo tamanho da lista e pega o resto (começa em 0):
- Voz: resto de `n ÷ 5` na tabela "Vozes" (0 = Lucas, 1 = Joelma, 2 = Brian, 3 = Maria, 4 = Liam).
- Abertura: resto de `n ÷ 7` na lista de aberturas (0 = fato, 1 = numero, 2 = pergunta, 3 = cena, 4 = imagina, 5 = aposta, 6 = erro).
- Formato: resto de `n ÷ 6` (0 = pergunta, 1 = mito, 2 = top3, 3 = linha-do-tempo, 4 = e-se, 5 = comparacao). Se o tema do dia não couber nesse formato, use o seguinte da lista.
- Visual: estilo = resto de `n ÷ 4` (globo, cartao, mapa, contagem); fundo = resto de `(n+1) ÷ 4` (azul, noite, oceano, violeta); legenda = resto de `n ÷ 3` (caixa, contorno, destaque); transicao = resto de `(n+1) ÷ 3` (subir, deslizar, zoom); trilha = resto de `(n+2) ÷ 3` (calma, misterio, alegre).
Assim nenhum vídeo repete a voz, a abertura, o formato ou o visual do anterior. Tudo roda na nuvem; o PC pode estar desligado.

## Canal
- **Variáveis do Mundo**: curiosidades que explicam o mundo (ciência, história, natureza, corpo humano, espaço, animais, comida, datas do momento).
- Português do Brasil, tom leve e animado. Público geral; nada de política, religião, tragédia, saúde com conselho médico ou tema polêmico.
- Buffer (organização `6b29209370e6287f0d70881a`, fuso `America/Sao_Paulo`): TikTok `6b29230801be4a856c9b46c2` e YouTube `6b2927ce01be4a856c9bac95`, os 4 vídeos do dia. Plano grátis: no máximo 10 posts agendados ao mesmo tempo.
- Metricool: brand `9100748`, fuso `America/Sao_Paulo`. Plano grátis: 20 publicações por mês, cada rede conta 1. Por isso o Metricool só leva o vídeo das 18h ao **Instagram**, a partir de 1º/1/2027, até 20 por mês. O Facebook não recebe vídeos novos.

## Horários
| Rodada | Vídeo | Tipo | Roteiro | Cenas |
|---|---|---|---|---|
| 9h | 12:00 | curto | 330 a 380 caracteres (23 a 27 s) | 6 a 8 |
| 12h | 15:00 | curto | 330 a 380 caracteres (23 a 27 s) | 6 a 8 |
| 15h | 18:00 | longo | 950 a 1.000 caracteres (66 a 70 s, **mais de 1 minuto**) | 15 a 20 |
| 18h | 21:00 | curto | 330 a 380 caracteres (23 a 27 s) | 6 a 8 |

## Créditos da voz (têm que durar até a renovação)
- A ElevenLabs renova os créditos em **2027-01-20** (depois, a cada mês na mesma data). A voz custa hoje 0,5 crédito por caractere em qualquer modelo pelo conector, então usamos sempre o `eleven_multilingual_v2`, o de melhor qualidade em português.
- Gasto planejado por dia: uns 1.030 créditos (1 longo de ~490 + 3 curtos de ~180). Folga fixa: 3.000 créditos.
- Antes de cada voz, a rodada calcula se cabe (passo 3). Se não couber, o curto não é feito; o longo das 18h só não é feito se o saldo for ficar abaixo da folga.

O vídeo longo é o que conta para monetizar no TikTok (precisa passar de 1 minuto). Os curtos seguem todas as outras regras.

## Variar sempre (para não parecer conteúdo repetitivo)
Cada vídeo tem que ser diferente do anterior **no formato do roteiro e no visual**. O **Rodízio** (seção no topo) já escolhe formato e visual diferentes do anterior.

Varie também o tipo de gráfico (`barras` ou `linha`, veja "Gráfico explicativo") em relação ao vídeo anterior.

Formatos de roteiro (escolha um):
- `pergunta`: pergunta curiosa → explicação em passos → fato surpresa no fim.
- `mito`: "Todo mundo acha que... mas é mentira" → o que é verdade e por quê.
- `top3`: "3 coisas que você não sabia sobre..." → três fatos numerados.
- `linha-do-tempo`: a história em 3 a 5 datas, de antigamente até hoje.
- `e-se`: "E se...?" (ex.: "E se a Terra parasse de girar?") → consequências explicadas pela ciência.
- `comparacao`: dois extremos (o maior vs. o menor, o mais quente vs. o mais frio).
Varie também o gancho (pergunta, número chocante, "você está fazendo isso errado", desafio) e a chamada final.

## Para ganhar seguidores (vale para todo vídeo)
- **Gancho no 1º segundo**: a 1ª palavra do roteiro já é o fato surpresa ou a pergunta, em até 10 palavras. Proibido abrir com aquecimento ("Você já ouviu...", "Sabia que...", "Hoje vamos falar de...", "Olá"). Ex.: "O Papai Noel já era vermelho antes da Coca-Cola." O título da 1ª cena escreve a mesma ideia (aparece no segundo 0, junto com a voz). Motivo: no TikTok o público médio do canal sai por volta dos 13 s; quem não é fisgado no 1º segundo vai embora.
- **Abertura e narração variadas** (para soar natural, não feito em série): use o tipo de abertura que o **Rodízio** indica:
  `fato` (afirmação surpresa) · `numero` (número que choca) · `pergunta` (pergunta direta, sem "Sabia que") · `cena` (descreve um momento: "Meia-noite no meio do Pacífico...") · `imagina` ("Imagina tirar a água do mar...") · `aposta` ("Aposto que você nunca reparou...") · `erro` ("Você aprendeu isso errado na escola").
  Varie também o jeito de contar: às vezes frases bem curtas, às vezes uma pergunta no meio ("E por quê?"), às vezes uma comparação do dia a dia. Nada de frases prontas repetidas entre vídeos (a não ser o nome do canal no convite final).
- **Ritmo**: uma cena nova a cada 3 a 5 segundos. Nada de tela parada; cada frase traz um fato ou explica um porquê, sem enrolação.
- **Gráfico explicativo**: todo vídeo tem pelo menos 1 cena com `grafico` (o longo das 18h, pelo menos 2), com números ou marcos que estão no próprio roteiro. Motivo: o TikTok não paga vídeo que é só texto na tela e o YouTube corta "conteúdo de modelo pronto, com pouca variação"; o gráfico mostra uma explicação feita para aquele tema.
  - `{"tipo": "barras", "itens": [["Rótulo", 120], ["Outro", 40]]}`: 2 a 4 itens, valores ≥ 0 (comparar tamanhos, temperaturas, distâncias, idades...). Valor negativo: use o módulo e ponha o sinal no rótulo (ex.: `["-15 °C: estrelas", 15]`).
  - `{"tipo": "linha", "itens": ["1820", "1931", "Hoje"]}`: 2 a 5 marcos em ordem (datas, etapas, lugares de leste a oeste). Rótulos curtos (até ~15 letras).
  - A cena com gráfico não mostra emoji (o gráfico fica no lugar dele); título e `sub` continuam. Só números confirmados nas fontes.
- **Título que a pessoa buscaria**: o título do TikTok e do YouTube é a pergunta como alguém digitaria na busca (ex.: "Por que o flamingo é rosa?"), não uma frase de efeito. No YouTube, até 60 caracteres contando emoji e #curiosidades. A 1ª linha da legenda repete as palavras principais da busca.
- **Motivo para seguir**: o fim anuncia o próximo vídeo (o do próximo horário) ("No próximo vídeo: por que..."), com o tema escrito na legenda (linha `Próximo vídeo:`, passo 8). O anúncio tem que ser verdade: o vídeo seguinte é sobre esse tema.
- **Séries com nome**: cada formato tem um nome fixo, mostrado no `sub` da 1ª cena para quem assiste reconhecer e voltar:
  `pergunta` → "POR QUÊ?" · `mito` → "MITO OU VERDADE?" · `top3` → "3 COISAS QUE VOCÊ NÃO SABIA" · `linha-do-tempo` → "DE ONDE VEIO?" · `e-se` → "E SE...?" · `comparacao` → "EXTREMOS DO MUNDO".

Visual: no `cenas.json` use o formato com configurações e escolha valores diferentes dos 2 últimos vídeos:
```json
{"estilo": "globo|cartao|mapa|contagem", "fundo": "azul|noite|oceano|violeta",
 "legenda": "caixa|contorno|destaque", "transicao": "subir|deslizar|zoom",
 "trilha": "calma|misterio|alegre", "cenas": [ ... ]}
```
Cada cena pode ter `"grafico"` (veja "Gráfico explicativo" acima).
Dica: `contagem` combina com `top3`; `mapa` com lugares e países; `cartao` com `linha-do-tempo`; `trilha: misterio` com `mito` e `e-se`.
Para conferir o visual antes de renderizar tudo: `python3 ferramentas/render.py videos/<pasta> --previa 3,30,60` (gera PNGs; apague depois).

## Regras das redes (o objetivo é monetizar: nunca arrisque o canal)
Siga as Diretrizes da Comunidade e as regras de monetização de **YouTube (Programa de Parcerias)**, **TikTok (Creator Rewards)** e **Meta (Instagram e Facebook)**. Na dúvida, não publique.

**Conteúdo original (o mais importante para monetizar)**
- Roteiro escrito do zero, com suas palavras e uma explicação própria. Nunca copie texto de site, vídeo ou post; nunca leia notícia em voz alta.
- Nunca use vídeo, música ou áudio de outra pessoa, nem trechos de filme, série, jogo ou TV. Imagem de fora só a de licença livre da seção "Fotos reais", com o crédito. O resto é o que o `render.py` gera (emojis, formas, texto, gráficos, trilha sintetizada) e a voz da ElevenLabs.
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
- Buffer: metadata.tiktok.isAiGenerated = true, metadata.instagram.isAiGenerated = true, metadata.youtube.isAiGenerated = true.
- Metricool: instagramData.isAiGenerated = true, tiktokData.isAigc = true, youtubeData.isAiGeneratedContent = true.
- YouTube madeForKids = false (o canal é para público geral, não infantil).

**Quantidade**
- No máximo 1 vídeo por horário (12h, 15h, 18h e 21h), ou seja 4 por dia. Não poste o mesmo vídeo duas vezes na mesma rede.

**Checagem antes de agendar (passo obrigatório)**
Antes do passo de agendar, responda para si: o roteiro é original? Os fatos estão confirmados? Algum tema proibido? Título honesto? Sem isca de engajamento? Rótulos de IA marcados? Se qualquer resposta for ruim, corrija; se não der para corrigir, não agende e explique no resumo.

## Fotos reais (licença livre, de graça)
Para o vídeo não ser só emoji e texto, use **2 a 4 fotos reais** por vídeo (no curto, 1 a 2), cada uma numa cena com o campo `imagem` no `cenas.json` (a foto fica no lugar do emoji; não junte com `grafico` na mesma cena).
1. Busque no Wikimedia Commons (sem chave): `https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search&gsrnamespace=6&gsrlimit=10&gsrsearch=<termo em inglês> filetype:bitmap&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=1280`, com o cabeçalho `User-Agent: VariaveisDoMundoBot/1.0`.
2. Só aceite foto com licença (`extmetadata.LicenseShortName`) **Public domain, CC0, CC BY ou CC BY-SA** (qualquer versão). Nada de foto com pessoa reconhecível, logo, marca, personagem ou texto grande.
3. Baixe o `thumburl` (1280 px) para `videos/<pasta>/img/NN.jpg` (só .jpg ou .png) e escreva `videos/<pasta>/img/creditos.txt` com, para cada foto: arquivo, página do Commons (`descriptionurl`), autor (`Artist`, sem HTML) e licença.
4. Na legenda, antes das hashtags, uma linha: `Fotos: <autor> (<licença>), Wikimedia Commons` (separe várias com ` · `).
5. Se o Commons não responder (erro de rede ou 403), siga só com emoji e gráfico e diga no resumo. Não use outro site de imagens sem chave e licença conferida.

## Vozes (uma por vídeo, revezando)
Para não soar repetitivo, cada vídeo usa uma voz diferente do anterior. Todas são vozes prontas da ElevenLabs (sem clonar) e custam o mesmo que a de antes.

| Ordem | Nome | voice_id | Jeito |
|---|---|---|---|
| 1 | Lucas | `mnIUFMjSQOGLbtmeyxBI` | homem jovem, brasileiro, feito para curiosidades e conteúdo educativo |
| 2 | Joelma | `BG0ZffZX9WDo5dUnLWCR` | mulher, sotaque paulista, calma e clara, narração educativa |
| 3 | Brian | `RJeuT9DsnIXyxLZG6HuV` | homem brasileiro, natural, feito para YouTube e redes sociais |
| 4 | Maria | `2780Xtop6YGtIXFrWSAy` | mulher brasileira, enérgica e clara |
| 5 | Liam | `TX3LPaxmHKxFdv7VOQHJ` | a voz dos primeiros vídeos |

Regra: a voz da vez sai do **Rodízio** (seção acima). Como são 5 vozes e 4 vídeos por dia, cada horário muda de voz todo dia.
Se a chamada da voz der erro logo de cara, sem começar a gerar (sem session_ids), use a Liam uma vez e diga no resumo. Se começou a gerar, nunca chame de novo.

## Passos
0. Descubra o horário desta rodada (9h → 12:00, 12h → 15:00, 15h → 18:00, 18h → 21:00). Com `list_posts` do Buffer veja se já existe post agendado ou enviado de 30 min antes a 30 min depois desse horário de hoje no TikTok ou no YouTube; com `getScheduledPosts` do Metricool veja se já existe vídeo agendado nesse horário de hoje (rascunho, `draft` true, não conta). Se existir em qualquer um, pare: esse vídeo já existe.
1. **Siga o que está em alta.** Use a pesquisa na web (WebSearch) para ver o que o Brasil está procurando e comentando nesta semana: assuntos em alta no Google Trends Brasil, notícias de ciência, espaço, natureza, tecnologia e história, datas e eventos do momento (feriados, fenômenos no céu, estações, esportes, lançamentos, filmes e séries populares), e trends de curiosidades no TikTok e YouTube Shorts.
   - Transforme o assunto em alta numa **curiosidade que explica o mundo** (ex.: virou notícia um terremoto → "Por que a terra treme?"; filme de dinossauro em alta → "Como sabemos a cor dos dinossauros?").
   - Fora do estilo do canal, descarte: política, religião, crimes, tragédias com vítimas, fofoca de famosos, saúde com conselho médico, apostas.
   - Confira que o tema não foi feito: veja com `list_posts` do Buffer (status sent e scheduled, os 60 mais recentes) o texto dos posts e, para os antigos, `temas-feitos.txt` do repositório. Se nada em alta servir, use uma curiosidade forte e atemporal.
   - Confirme os fatos em pelo menos 2 fontes confiáveis. Anote no resumo final o que estava em alta e por que escolheu o tema.
   - **Tema prometido**: se a legenda do post mais recente no Buffer tiver a linha `Próximo vídeo:` com o horário desta rodada, esse é o tema (foi anunciado no vídeo anterior). Confira os fatos normalmente. Só troque se ele cair numa regra proibida ou os fatos não se confirmarem, e explique no resumo.
   - **Tema do próximo vídeo**: escolha também, com as mesmas regras, o tema do próximo horário (diferente do de hoje e dos já feitos). Ele vai no fim do roteiro e no passo 9.
2. Crie `videos/AAAA-MM-DD-HHh-tema-curto/roteiro.txt` (data e horário da publicação):
   - Tamanho pela tabela de Horários. Corte enrolação.
   - 1ª frase: o gancho direto (veja "Para ganhar seguidores"). Penúltima: pergunta genuína para comentar. Última: anúncio do próximo vídeo + convite para seguir (varie a frase).
   - Números por extenso quando soarem melhor falados. Só fatos que você tem certeza; na dúvida, corte.
3. **Voz.** Antes, confira se cabe na cota:
   - `saldo` = character_limit menos character_count (`account_get_usage`); `renova` = next_character_count_reset_unix.
   - `custo` = credits de `creative_generate_speech` com `estimate_only` true (mesmo texto, voz e modelo; não gasta nada).
   - `dias` = dias inteiros depois de hoje até a data de `renova` (sem contar hoje nem o dia da renovação).
   - `reserva` = 3.000 + 1.030 × `dias` + o custo das rodadas que ainda faltam hoje (longo 490, curto 180).
   - Curto: só gere se `saldo` − `custo` ≥ `reserva`. Longo: só gere se `saldo` − `custo` ≥ 3.000. Se não couber, não gere: pare e diga no resumo o saldo e por que parou. Se o `custo` vier perto de 1 crédito por caractere (o desconto acabou), diga isso no resumo.
   Gere com `creative_generate_speech` do conector da ElevenLabs, a voz da vez (seção "Vozes"), modelo `eleven_multilingual_v2`, `generations_count` 1, texto exato do `roteiro.txt`. **Uma chamada só**: nunca repita para tentar de novo (cada chamada gasta créditos). Baixe pelo `fallback_download_url` para `voz.mp3` e rode `python3 ferramentas/alinhar.py videos/<pasta>` para criar `align.json`. Confira a duração com ffprobe (longo: mínimo 62 s; curto: 20 a 30 s). Se ficar fora, siga mesmo assim e diga no resumo. Não gere outra voz para corrigir (gasta créditos): no longo, o passo 5 garante o minuto.
4. Crie `videos/<pasta>/cenas.json` (número de cenas pela tabela, uma nova a cada 3 a 5 segundos; a 1ª com o gancho no `titulo` e o nome da série no `sub`; pelo menos 1 cena com `grafico`, 2 no longo). Cada `inicio` é um trecho **exato** do roteiro onde a cena começa; a primeira começa no início do texto. Campos: `emoji` (um só), `titulo` (CAIXA ALTA, curto), `sub` (opcional), `size` (opcional), `grafico` (opcional, no lugar do emoji). Veja o exemplo em `videos/2026-12-23-papai-noel/`. Fotos: campo `imagem` com o caminho dentro da pasta (ex.: `"imagem": "img/01.jpg"`).
5. `python3 ferramentas/render.py videos/<pasta>` → `video.mp4`. No longo das 18h use `python3 ferramentas/render.py videos/<pasta> --min 61.5` (se a voz for curta, a última cena fica mais tempo e o vídeo passa de 1 minuto, que é o que o TikTok exige para pagar). Confira com ffprobe que o `video.mp4` do longo tem mais de 61 s. Tire 3–4 quadros com ffmpeg (inclua um de cena com gráfico) e olhe se títulos, legenda, emojis e gráficos estão certos.
6. Não faça commit nem push no GitHub.
7. **Envie o vídeo ao Buffer**: espere 15 s depois de salvar o `video.mp4`, rode `sha256sum` nele e chame `upload_client_file` do Buffer (organização `6b29209370e6287f0d70881a`) com `file-sha256:<sha>:<caminho completo do video.mp4>`. Se essa ferramenta não existir ou recusar, use `upload_asset` com `file` (nome e tamanho exato) e faça o `PUT` do arquivo no endereço que ele devolver. Espere o asset ficar `ready` (`list_assets`). Guarde o `id` (para o Buffer) e o `source` (link do arquivo, para o Metricool). Se nenhum dos dois funcionar, pare e diga no resumo.
8. **Agende no Buffer** para o horário desta rodada **com alguns minutos de variação**: sorteie de 8 min antes a 12 min depois (ex.: 11:54, 15:07), nunca em ponto, e use o mesmo horário sorteado em todas as redes deste vídeo (de hoje, com `-03:00`). Com o asset do passo 7 em `assets` (`{"video": {"id": "<id>"}}`), `create_post` com `mode` customScheduled e `schedulingType` automatic em cada canal:
   - TikTok: `metadata.tiktok {"title":"<pergunta> <emoji>","isAiGenerated":true}`.
   - YouTube: `metadata.youtube {"type":"short","title":"<pergunta> <emoji> #curiosidades","categoryId":"27","privacy":"public","madeForKids":false,"isAiGenerated":true}`.
   - Se o Buffer já tiver 9 ou mais posts agendados, não agende: diga no resumo. Leia cada post de volta com `get_post`.
   - **Nunca marque TikTok no Metricool**: a conta de TikTok conectada lá não é a @variaveis_do_mundo. O TikTok vai só pelo Buffer.
   - **Instagram pelo Metricool**: só no vídeo das 18:00 e só a partir de 2027-01-01. Antes, conte com `getScheduledPosts` (do dia 1 ao último dia do mês) as publicações do mês, uma por rede em cada post; se já forem 20 ou mais, não agende e diga no resumo. `createScheduledPost` só com instagram, mídia = o `source` do asset do Buffer (passo 7), `instagramData {"type":"REEL","showReelOnFeed":true,"isAiGenerated":true}`, no mesmo horário sorteado do Buffer, com a pergunta final da legenda também em `firstCommentText` (primeiro comentário).
   Legenda: 1ª linha com o gancho, resumo curto com outras palavras (não copie o roteiro), um convite simples para seguir (varie a frase), uma linha `Próximo vídeo: <tema> (às HHh)` com o tema anunciado no fim do roteiro, 3 a 5 hashtags (#curiosidades #vocesabia + 1 a 3 do tema) e, **no fim, uma pergunta para o público comentar**, ligada ao tema e diferente a cada vídeo (ex.: "Qual curiosidade você quer ver amanhã?", "Você já tinha reparado nisso?"). Vale em todos os posts (TikTok, YouTube e Instagram). A pergunta tem que ser genuína, nunca isca ("comenta SIM", "marque um amigo").
   Comentários automáticos e enquetes no TikTok e no YouTube não são possíveis pelo Buffer: não tente.
9. Não grave arquivos de histórico: o Buffer já guarda o tema (texto do post) e o próximo tema (linha `Próximo vídeo:`). Se `/mnt/project-files` existir, deixe só o `video.mp4`, o `roteiro.txt` e o `cenas.json` na pasta do vídeo e apague `voz.mp3`, `align.json` e prévias.

Se um passo falhar (voz, Buffer, Metricool), pare e escreva no resumo final o que falhou. Não agende vídeo quebrado.
