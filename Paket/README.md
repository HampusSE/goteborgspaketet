# Göteborgspaketet · 0.4.0

Öppna [Katalog.html](Katalog.html) när du har packat upp filerna. Där kan du se alla 50 modeller i 3D. Visaren fungerar offline i webbläsare med WebGL 2.

[![Trean mot Kålltorp i 3D-visaren](Start.png)](Katalog.html)

[Alla modeller](Oversikt.png) · [Baksidor](Baksidor.png) · [Mått och trianglar](MODELLER.md)

## I Blender

Öppna [Goteborg.blend](Blender/Goteborg.blend) i Blender 4.5. Gatan med spårvagnarna är startscenen. Du kan lägga till fler modeller från **Asset Browser → Current File**.

För andra projekt kan du lägga till `Blender` under **Preferences → File Paths → Asset Libraries**. Låt `blender_assets.cats.txt` ligga kvar bredvid Blender-filen.

## I ett spel

Varje modell finns i två detaljnivåer. Använd [LOD 0](GLB/LOD0) för närbilder och [LOD 1](GLB/LOD1) på längre avstånd. Båda har samma id, placering och skala. Du väljer i spelmotorn när nivån ska växla.

Om färgerna saknas efter importen, kontrollera att motorn läser vertexfärgerna i `COLOR_0`. Behåll även UV-koordinater, tangenter och PBR-kartorna för normaler, metall och strävhet.

Alla mått anges i meter. Sverigekartan är en skalmodell.

## I 3D-visaren

Dra för att rotera modellen och använd mushjulet för att zooma. Håll ned Skift medan du drar för att flytta vyn.

| Tangent | Vad som händer |
|---|---|
| ← → | Byt modell |
| B eller U | Titta bakifrån eller underifrån |
| N | Byt mellan [sommarbilden](SOMMAR.md) och en enfärgad bakgrund |
| R | Återställ kameran |
| I | Se mått, byt vy eller detaljnivå och hämta GLB-filer |
| S | Sök |
| Mellanslag | Starta eller pausa bildspelet |

## Förebilder och detaljer

I [mina anteckningar](GRUND.md) finns foton och ritningar som jag utgick från. För [åtta byggnader och sex fordon](REALISM.md) har jag beskrivit detaljerna närmare, bland annat hur jag uppskattade mått från bilder.

[Nio vinklar](VYER.md) · [Undersidor i LOD 0](Undersidor.png) · [Undersidor i LOD 1](Undersidor-LOD1.png) · [Testresultat](KONTROLL.md) · [Byggguide](BYGGA.md) · [Licenser](LICENSE.md)
