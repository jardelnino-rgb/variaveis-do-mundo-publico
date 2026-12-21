# Variáveis do Mundo: como tudo funciona (na nuvem)

Nada aqui depende do PC. O PC pode ficar desligado.

## Onde está cada coisa
| O quê | Onde |
|---|---|
| Vídeos, roteiros, ferramentas, regras | Este repositório (GitHub, público) |
| Passo a passo da automação e regras das redes | `AUTOMACAO.md` |
| Temas já feitos (para não repetir) | `temas-feitos.txt` |
| Tema anunciado para o próximo vídeo | `proximo-tema.txt` |
| Foto de perfil | `identidade/foto-perfil-variaveis-do-mundo.png` |
| Agendamento e publicação | Metricool, marca "Variáveis do Mundo" (brand 9100748, fuso America/Sao_Paulo) |
| Voz (Liam, ElevenLabs) | Chave guardada no ambiente da nuvem do Claude (não fica no GitHub) |

## Redes
TikTok @variaveis_do_mundo · Instagram @variaveis_do_mundo · YouTube "Variáveis do Mundo" · Facebook Página "Variáveis do Mundo".

## Tarefas programadas (claude.ai/code/routines)
| Tarefa | Quando | O que faz |
|---|---|---|
| Variáveis do Mundo: vídeo a cada 2 dias | Dias ímpares, 13h38 | Pesquisa o que está em alta, escreve, gera a voz, monta o vídeo, envia ao GitHub e agenda às 18h nas 4 redes. Notifica no celular. |
| Variáveis do Mundo: aviso de vídeo publicado | Dias ímpares, 18h15 | Confere no Metricool se o vídeo saiu e manda os links no celular. |

As duas precisam do conector **Metricool** marcado na página da tarefa (Editar → Connectors → Metricool → Salvar).
Sem ele, o vídeo fica pronto aqui no GitHub, mas é preciso pedir ao Claude para agendar.

## Identidade
Azul-escuro `#081430` / `#123066` com amarelo `#FFCC00`, fonte Montserrat, globo com ponto de interrogação.
Tom: curiosidades que explicam o mundo, leve e animado, português do Brasil. Vídeos de 1min05 a 1min15, gancho nos 2 primeiros segundos e anúncio do próximo vídeo no fim (veja `AUTOMACAO.md`).

## Limites e cuidados
- Metricool grátis: 20 posts por mês. Um vídeo a cada 2 dias dá cerca de 15. Por isso a automação só faz vídeos (sem carrossel/story).
- ElevenLabs: 40 mil caracteres por mês; cada vídeo gasta cerca de 1.200.
- Se a automação antiga do PC (Editor 24h) for ligada de novo, desligue-a no painel para não sair vídeo duplicado.
- Monetização: veja as regras em `AUTOMACAO.md`. Requisitos aproximados: YouTube 1.000 inscritos + 10 milhões de views em Shorts (90 dias); TikTok 10 mil seguidores + 100 mil views (30 dias).

## Histórico
- 19/12: "Por que o mel nunca estraga?" (TikTok, manual)
- 20/12: lançamento, carrossel "3 animais que mudam de cor", vídeo do flamingo (4 redes), post do mel
- 21/12: carrosséis do céu e da Lua; vídeo do solstício às 18h
- 23/12: vídeo do Papai Noel às 18h (primeiro feito 100% na nuvem)
- 25/12 em diante: automação na nuvem
