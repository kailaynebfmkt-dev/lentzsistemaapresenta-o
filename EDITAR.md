# LENTZ · Apresentação comercial — pendências e como mexer

## Rodar
- Abrir index.html direto, ou `python -m http.server 5173` → http://localhost:5173
- Atalhos: ← → e espaço pulam de seção; tecla P liga o scroll-snap (modo reunião).

## Gerar de novo
- index.html é GERADO por `python _fonte/build.py` (textos, módulos, FAQ estão lá). Depois de mexer, rodar o build.
- PDF: com o servidor rodando, `python _fonte/make_pdf.py` → LENTZ-Gestao-de-Transporte-Apresentacao-Comercial.pdf (21 páginas 16:9)
- Vídeos: originais em _fonte/horizontal (não sobem para o deploy). `_fonte/enc.sh` corta o cartão numerado do início (3,4 s) e o cartão final (4,5 s), esconde o selo numerado do canto e comprime para 1280x720.
- Pôsteres (assets/poster) = quadro estático de cada vídeo, usado no PDF e antes do vídeo carregar.

## Pendências / confirmar com a Lentz
- [ ] Tempo de implantação (FAQ) — está como [CONFIRMAR COM A LENTZ] visível.
- [ ] Confirmar que os dados que aparecem nos vídeos do Drive são todos fictícios (nomes de motoristas, placas DMO/TST, clientes "Metalúrgica Vale Forte", "Agro Sul", "Litoral Alimentos", valores em R$). Parecem ambiente de demonstração, mas não dá para garantir só olhando.
- [ ] Valores com "R$ ••••" no DRE são de propósito (sem número real).
- [ ] Conferir "Funciona sem sinal" (vem de um post e de um quadro do vídeo do app) e "Sascar / Focus NFe" (vem do vídeo 09).
- [ ] Fonte oficial da marca é Champagne & Limousines (não está no Google Fonts); site usa Jost. Se a Lentz tiver o arquivo da fonte, dá para trocar.
- [ ] Logo em azul-petróleo (para fundo claro) não gerada.
- [ ] Sem numeração em lugar nenhum (pedido do usuário). Não existe numeração de página no PDF.
- [ ] og.png (prévia de link) é da capa; regerar se a capa mudar.

## Conteúdo do Drive (não usado ainda)
Pasta "Conteudos Lentz Gestão": Apresentação (PDF "Da estrada ao caixa" + vídeo completo), Conteúdo Horizontal (9 vídeos, USADOS), Conteúdo Vertical (carrosséis e posts de Instagram + vídeos verticais, NÃO usados na apresentação).
