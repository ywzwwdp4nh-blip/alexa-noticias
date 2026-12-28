"""Tudo o que podes querer mudar está aqui."""

LINGUA = "português de Portugal"   # língua em que os textos são escritos
MODELOS = ["gemini-3.5-flash-lite", "gemini-3.5-flash", "gemini-3.1-flash-lite"]

REGRAS_GERAIS = """
- Não reveles o enredo nem o final de filmes, séries ou jogos (nada de spoilers).
- Se for rumor ou fuga de informação, diz claramente que é um rumor.
- Se duas notícias forem sobre o mesmo assunto, escolhe só uma.
"""

# "so_categorias": aceita só artigos do feed com uma destas categorias (opcional).
CATEGORIAS = {
    "jogos": {
        "titulo": "Jogos", "max": 4,
        "fontes": [{"nome": "IGN", "url": "https://feeds.feedburner.com/ign/games-all"}],
        "criterio": """
QUERO: anúncios de jogos, datas de lançamento e adiamentos, trailers, grandes atualizações e DLC,
análises com a nota, estúdios (compras, fechos, projetos cancelados), consolas, rumores credíveis.
NÃO QUERO: celebridades e redes sociais (exemplo: "Doja Cat pede desculpa à Square Enix e diz que foi
vítima de phishing"), promoções e descontos, guias e dicas, listas e tops, jogos de cartas ou de
tabuleiro, merchandising, filmes, séries, comics, polémicas de atores.""",
    },
    "cinema": {
        "titulo": "Cinema", "max": 4,
        "fontes": [
            {"nome": "IGN", "url": "https://feeds.feedburner.com/ign/movies-articles"},
            {"nome": "SlashFilm", "url": "https://www.slashfilm.com/feed/", "so_categorias": ["Movie News"]},
        ],
        "criterio": """
QUERO: filmes novos anunciados, filmes em produção, datas de estreia e adiamentos, trailers,
realizadores e elenco confirmados, rumores sobre filmes futuros, críticas a filmes acabados de estrear.
NÃO QUERO: vida pessoal ou confusões de atores, mexericos, séries de televisão, listas e tops,
explicações de finais, artigos nostálgicos sobre filmes antigos, edições em Blu-ray, promoções.""",
    },
    "tecnologia": {
        "titulo": "Tecnologia", "max": 4,
        "fontes": [
            {"nome": "Pplware", "url": "https://pplware.sapo.pt/feed/", "portugues": True},
            {"nome": "The Verge", "url": "https://www.theverge.com/rss/index.xml"},
        ],
        "criterio": """
QUERO: telemóveis, computadores, inteligência artificial, aplicações, segurança informática, ciência,
carros elétricos, e o que afeta quem vive em Portugal. Mistura as fontes.
NÃO QUERO: promoções, casos de polícia, preços dos combustíveis, videojogos, cinema, passatempos.""",
    },
    "geral": {
        "titulo": "Notícias gerais", "max": 5,
        "fontes": [{"nome": "RTP", "url": "https://www.rtp.pt/noticias/rss", "portugues": True}],
        "criterio": """
QUERO: as notícias mais importantes do dia em política, economia, país e mundo, com variedade.
NÃO QUERO: noticiários em áudio, desporto menor, celebridades, curiosidades.""",
    },
}

# Notas e estreias (precisa da chave do TMDB; a do OMDb acrescenta Rotten Tomatoes e Metacritic)
REGIAO = "PT"
FILMES_COM_NOTA = 5
ESTREIAS = 5
