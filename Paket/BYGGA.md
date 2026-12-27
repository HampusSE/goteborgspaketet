# Så bygger du paketet från källkod

För att använda modellerna räcker det att öppna [Blender-filen](Blender/Goteborg.blend). Här beskriver jag hur du bygger om paketet med Python.

**Gör en kopia först.** Skripten skriver över modeller, bilder, visare och rapporter. Spara `djup-04.json` om du vill jämföra efteråt.

Kör kommandona i PowerShell från mappen där den här filen ligger. Jag använder en separat miljö med Python 3.11. Skripten kör Blender via `bpy` och använder OptiX om det finns. För att bygga visaren behöver du OpenGL 4.3.

```powershell
python -m pip install -r src/requirements.txt
$env:PYTHONUTF8='1'
$env:GBG_OUT=(Get-Location).Path
python src/build.py
python src/visning/prepare.py
python src/visning/build.py
python src/verify.py .
python src/depthcheck.py . djup-04.json
```

[verify.py](src/verify.py) öppnar Blender-filen igen och testar varje GLB. [depthcheck.py](src/depthcheck.py) letar efter [flimmer](KONTROLL.md) från tolv håll. Kör båda efter ändringar i geometrin.

Med Node.js kan du även kontrollera att GLB-filerna följer glTF-standarden.

```powershell
npm install --no-save gltf-validator@2.0.0-dev.3.10
node src/validate.cjs .
```

## Ändra namn, vyer och kartdata

- **Namn och kamera** styrs av `src/names.json` och `src/views.json`. Behåll modellernas id så fungerar gamla länkar.
- **Ordningen i visaren** bestäms av `src/visning/build.py` med `ordning.json` som grund.
- **Kartan** använder `src/lan.json`. För nya [länsgränser](GRUND.md#hamn-och-gaturum) behöver `src/prepare_map.py` även pyshp och pyproj.

Jag gör bildblad, översikter, filmer, Markdown-tabeller och kontrollsummor separat.
