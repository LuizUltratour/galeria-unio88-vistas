# Modern Galeria — Unio88 Vistas

Galeria de imagens (vistas do empreendimento por categoria) para injeção via script no 3DVista, hospedada no AWS S3.

**Projeto:** Unio88 — Vistas
**Tema:** claro, baseado em `assets/bg.png` (branco + faixa petróleo `#1A3744`) e nos botões verdes (`#46643E`)

---

## URLs de produção

| Arquivo | URL |
|---------|-----|
| Galeria | `https://skylineip.s3.sa-east-1.amazonaws.com/Tour+Virtual/unio88/galeria-vistas/index.html` |
| Script  | `https://skylineip.s3.sa-east-1.amazonaws.com/Tour+Virtual/unio88/galeria-vistas/inject.js` |

**S3 path:** `s3://skylineip/Tour Virtual/unio88/galeria-vistas/`
**GitHub:** https://github.com/LuizUltratour/galeria-unio88-vistas.git

---

## Estrutura de arquivos

```
galeria/  (Unio88 / Vistas)
├── index.src.html          ← template do layout (editar aqui)
├── index.html              ← gerado por build_index.py (é o que sobe; auto-suficiente)
├── build_index.py          ← lê assets/imagens/<CATEGORIA>/ e injeta categorias + catálogo no template
├── generate_thumbs.py      ← gera thumbs (900 px) e large (2560 px) a partir de assets/imagens
├── inject.js               ← loader leve para injeção no 3DVista
├── deploy.ps1              ← deploy para o S3 (Windows; sync)
└── assets/
    ├── imagens/<CATEGORIA>/   ← originais (só disco/S3 com -Originals; gitignored)
    ├── thumbs/<categoria>/    ← miniaturas da grade (.jpg, gerado)
    ├── large/<categoria>/     ← versões ~2560 px do visualizador (.jpg, gerado)
    ├── bg.png                 ← imagem de fundo
    └── close-*, voltar-*, proximo-*.png ← botões (normal / hover), exibidos em 45×45 px
```

> Os nomes em `thumbs/` e `large/` são normalizados (minúsculas, sem acento, espaços → hífen):
> `assets/imagens/CLUBE NAUTICO/vistas - clube nautico1.jpg` → `assets/large/clube-nautico/vistas-clube-nautico1.jpg`.

---

## Categorias da galeria

Cada subpasta de `assets/imagens/` é uma categoria. Ordem e rótulos ficam na lista `CATS` de `build_index.py`:

Paisagem · Clube Náutico · Encontros · Movimento · Wellness · Portaria

Após as categorias, o menu tem o item **Localização**, que abre um popup com o mapa do Google Maps (URL em `MAP_URL` no `index.src.html`).

Pastas novas aparecem automaticamente no fim (rótulo = nome da pasta). As imagens não têm título individual (todas as fotos de uma categoria retratam o mesmo local): na grade aparece só o nome do local, e apenas na visão "Todas"; no visualizador, o título é o local e o contador (ex.: `03 / 06`) indica a posição.

---

## Atualizar conteúdo

1. Coloque/atualize os arquivos em `assets/imagens/<CATEGORIA>/`.
2. `py generate_thumbs.py` (use `--force` para regenerar tudo) e `py build_index.py`.
3. `./deploy.ps1` (S3) e `git push`.

---

## Deploy AWS S3

> **Windows:** use `./deploy.ps1` (sync completo + `cache-control` no HTML/JS).
> Requer **AWS CLI** e credenciais (`aws configure`, região `sa-east-1`).

```powershell
./deploy.ps1             # sync completo (sem os originais de assets/imagens)
./deploy.ps1 -Originals  # inclui os originais (~130 MB)
./deploy.ps1 -QuickHtml  # só index.html e inject.js
```

Equivalente manual:

```bash
aws s3 sync . "s3://skylineip/Tour Virtual/unio88/galeria-vistas/"   --exclude ".git/*" --exclude ".claude/*" --exclude "*.py" --exclude "*.ps1"   --exclude "*.md" --exclude "index.src.html" --exclude "assets/imagens/*" --exclude "*Thumbs.db" --delete

aws s3 cp index.html "s3://skylineip/Tour Virtual/unio88/galeria-vistas/index.html"   --cache-control "no-cache,no-store,must-revalidate"
aws s3 cp inject.js "s3://skylineip/Tour Virtual/unio88/galeria-vistas/inject.js"   --cache-control "no-cache,no-store,must-revalidate"
```

> **`--cache-control "no-cache,no-store,must-revalidate"`** — essencial para o browser nunca servir uma versão cacheada do script ou da galeria.

---

## Integração 3DVista

### Passo 1 — Loader (colocar no JavaScript global do projeto)

```js
(function(){
  var s = document.createElement('script');
  s.src = 'https://skylineip.s3.sa-east-1.amazonaws.com/Tour+Virtual/unio88/galeria-vistas/inject.js?v=' + Date.now();
  document.head.appendChild(s);
})();
```

> **`?v=` + `Date.now()`** — cache-busting: força o browser a baixar sempre a versão mais recente do script.

### Passo 2 — Acionar nos hotspots/botões

```js
// Abre a galeria de imagens
GaleriaImagens(1);

// Fecha a galeria de imagens
GaleriaImagens(0);

// Abre direto o popup de Localização (mapa)
GaleriaLocalizacao(1);

// Fecha o popup de Localização
GaleriaLocalizacao(0);
```

O botão de fechar da galeria envia `postMessage({action:'closeGallery'})` ao 3DVista, que o `inject.js` já trata.

**Localização:** `GaleriaLocalizacao(1)` abre a galeria já com o popup do mapa (`index.html#localizacao`). Nesse modo, fechar o mapa (botão ×, clique fora ou Esc) fecha a galeria inteira e volta ao tour. Dentro da galeria aberta por `GaleriaImagens(1)`, o mapa continua acessível pelo item **Localização** do menu.

No 3DVista: no botão/hotspot, adicione a ação de executar JavaScript (*Run JavaScript*) com `GaleriaLocalizacao(1);` (o loader do Passo 1 precisa estar no JavaScript global do projeto).

> Plantas, vídeos, 360° e diferenciais não fazem parte desta versão (os assets não existem no projeto atual); `GaleriaPlantas`, `AbrirGaleriaVideos`, `Galeria360` e `AbrirDiferenciais` foram removidos do `inject.js`.

---

## Cores e tipografia

| Token CSS | Valor | Papel |
|-----------|-------|-------|
| `--bg` | `#FFFFFF` | Fundo (base do `bg.png`) |
| `--ink` | `#1A3744` | Texto (petróleo da faixa do `bg.png`) |
| `--green` | `#46643E` | Destaques (cor dos botões) |
| `--panel` | `#EFE9E3` | Areia clara (fundo dos tiles) |
| Fonte títulos | Cormorant Garamond | — |
| Fonte UI | Inter | — |
