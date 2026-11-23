# Portfolio

Site de uma página em HTML/CSS/JS puro. Para ver, abra o `index.html` no navegador.

Enquanto uma imagem não existir, o site mostra um quadro listrado com o caminho esperado do arquivo.

## Imagens: onde colocar e qual nome dar

Use sempre **.jpg** e nomes **exatamente** como abaixo (minúsculas, com hífen).

| Arquivo | O que é | Status |
|---|---|---|
| `images/profile.jpg` | Sua foto (quadrada fica melhor) | falta |
| `images/frequencyon/screen-1..3.jpg` | Telas do sistema | ✅ |
| `images/frequencyon/totem.jpg` | Foto do totem de verdade (descomente a linha no HTML) | falta |
| `images/certificates/*.jpg` | CS50, Python, SQL, Excel, MySQL | ✅ |
| `images/childhood/champion.jpg` | Você criança sendo campeão | ✅ |
| `images/childhood/music.jpg` | Você criança tocando | falta |
| `images/music.jpg` | Sua foto tocando hoje | ✅ |
| `images/soccer.jpg` | Sua foto jogando futebol (vertical fica melhor) | falta |
| `images/community/natal-solidario.jpg` | Natal Solidário | falta |
| `images/community/jiu-jitsu.jpg` | Jiu-jitsu | falta |
| `images/community/tennis.jpg` | Tênis | falta |
| `docs/arrangement.pdf` | Arranjo da audição (PDF) | ✅ |

Certificado em PDF? Tire um print dele e salve como .jpg.

## O que falta editar no `index.html`

- **Vídeos**: suba no YouTube como "Não listado" e cole só o ID em `data-youtube=""`
  (FrequencyON e Music). Ex.: `https://youtu.be/abc123XYZ` vira `data-youtube="abc123XYZ"`.

## Portfólio de música (`music.html`)

- Textos e legendas ficam em `js/music-data.js`. Dá para editar direto lá.
- As fotos e os vídeos do site ficam em `media/music/` (versões leves, sem GPS).
- Os originais ficam em `docs/fotos/` e `docs/videos/`, que **não vão para o Git**
  (estão no `.gitignore`: são 7 GB e têm a localização GPS nas fotos).
- Para regerar tudo a partir dos originais (ex.: fotos/vídeos novos): edite
  `tools/music/manifest.py` e rode `python tools/music/build_media.py .`
  (precisa de `pip install imageio-ffmpeg opencv-python`). Isso sobrescreve `js/music-data.js`.

## Antes de publicar

- Não mostre rosto nem nome de outros alunos sem permissão (desfoque, se precisar).
- Depois de publicar, abra o link numa aba anônima para conferir.
