# Notícias para a Alexa

Cria cinco feeds em português para uma skill Flash Briefing: jogos, cinema, notas e estreias, tecnologia e notícias gerais.
As fontes, os filtros e as quantidades estão em `config.py`.

## 1. Chaves (gratuitas)

| Chave | Onde | Para quê |
|---|---|---|
| `GEMINI_API_KEY` | aistudio.google.com, "Get API key" | Filtrar e escrever em português (necessária) |
| `TMDB_API_KEY` | themoviedb.org, Definições, API (a "API Key", não o token) | Filmes em cartaz e estreias em Portugal |
| `OMDB_API_KEY` | omdbapi.com/apikey.aspx | Rotten Tomatoes, Metacritic e IMDb |

Sem as duas últimas funciona tudo menos as notas e as estreias. Nunca escrevas as chaves nos ficheiros: o repositório é público.

## 2. GitHub

1. Cria um repositório **público** e carrega o conteúdo desta pasta, incluindo a pasta escondida `.github`.
   Se o site não a aceitar: "Add file", "Create new file", escreve `.github/workflows/noticias.yml` como nome e cola o conteúdo.
2. Settings > Pages > Source: **GitHub Actions**.
3. Settings > Secrets and variables > Actions > New repository secret: cria um para cada chave, com os nomes da tabela.
4. Actions > "Atualizar notícias" > **Run workflow**.
5. Abre `https://O-TEU-UTILIZADOR.github.io/O-TEU-REPOSITORIO/`. Aparecem os feeds, prontos a copiar.

Depois corre sozinho quatro vezes por dia.

## 3. Skill

1. Entra em developer.amazon.com/alexa/console/ask com **a mesma conta Amazon do Echo**.
2. Create Skill. Língua: **Portuguese (BR)**. Modelo: **Flash Briefing**. Alojamento: **Provision your own**.
3. Mensagem de erro: "As notícias não estão disponíveis neste momento."
4. "+ Add new feed" para cada um. Content type: **Text**. Ícones na pasta `icones`.

| Feed | Preamble | Ficheiro |
|---|---|---|
| Notícias gerais | Em notícias gerais | `geral.json` |
| Jogos | Em videojogos | `jogos.json` |
| Cinema | Em cinema | `cinema.json` |
| Notas e estreias | Em notas e estreias | `notas.json` |
| Tecnologia | Em tecnologia | `tecnologia.json` |

5. Separador **Test**: muda para **Development**.
6. Na app Alexa, procura a skill nas tuas skills de programador, ativa-a e liga os feeds nas definições de notícias.
7. Diz: "Alexa, quais são as notícias?"

**Não envies a skill para certificação.** Os textos baseiam-se em notícias de outros sites, e a Amazon exige direitos sobre o conteúdo publicado. Isto é para uso pessoal.

## Se algo falhar

Abre a última execução em Actions: os avisos dizem que fonte ou chave falhou. Quando uma categoria falha, fica o feed anterior.

Dados de filmes: TMDB. Este projeto usa a API do TMDB, mas não é aprovado nem certificado pelo TMDB.
