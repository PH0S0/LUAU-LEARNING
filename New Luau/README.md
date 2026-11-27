# LUA-LEARN

Site estático (HTML/CSS/JS puro) para o Netlify.

- `site/` — pasta publicada (já pronta; o Netlify usa `publish = "site"`).
- `content/` — textos originais (História, tutoriais, referências).
- `tools/build.py` — regenera as páginas de `site/` (navbar e rodapé definidos uma vez só).

Para alterar um texto ou link: edite `content/` ou `tools/build.py` e rode `python3 tools/build.py`.
Deploy: arraste a pasta do projeto no Netlify (ou conecte o repositório do GitHub).
