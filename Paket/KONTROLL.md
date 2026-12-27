# Så testade jag 0.4.0

Jag kunde öppna alla 100 GLB-filer i Blender. På några modeller finns det fortfarande risk för [flimmer underifrån](#flimmer).

| Test | Resultat |
|---|---|
| Blender 4.5.3 | 50 modeller med katalog, miniatyr, UV och två inpackade materialkartor |
| Återimport i Blender | 100 av 100 filer, en mesh och en materialplats per fil |
| glTF Validator 2.0.0-dev.3.10 | 100 filer, 0 fel och 0 varningar |
| Trianglar totalt | 1 342 380 i LOD 0 och 623 623 i LOD 1 |
| Text | 202 placeringar per nivå. Inget skymde texten i stickproven. Minsta beräknade färgkontrast var 4,63 till 1. Ljus, avstånd och vinkel påverkar läsbarheten. |

Blender varnade för att båda bilderna får den första bildnodens inställningar. Båda använder redan linjär filtrering och upprepning.

I Chrome jämförde jag de 100 inbyggda filerna med originalen. Alla kontrollsummor (SHA-256) stämde. Jag testade sökning, detaljnivåer, nedladdning, triangelnät och bakgrundsbyte. Visaren gjorde inga nätverksanrop.

## Flimmer

[Underifrån i LOD 0](Undersidor.png) · [Underifrån i LOD 1](Undersidor-LOD1.png) · [Snett bakifrån](Baksidor.png)

Jag ritade varje vy två gånger med samma ortografiska kamera (640 × 640 pixlar). Andra gången vände jag på ritordningen. Om en annan triangel hamnade överst i en pixel räknade jag det som ett utslag, även när färgen var densamma. Det händer ofta där två trianglar möts i vinkel. Därför räknade jag också utslag utanför de kanterna.

| Vyer för alla 100 filer | Alla utslag | Utanför gemensamma kanter |
|---|---:|---:|
| Rakt underifrån | 2 | 2 |
| Alla fem undre vyerna | 2 295 | 96 |
| Alla tolv vyerna | 11 261 | 380 |

I de fem vyerna underifrån låg 2 199 av 2 295 utslag på gemensamma kanter. I tabellen nedan kan du se hur de övriga 96 fördelar sig mellan modellerna.

Skärningar, avrundning och ytor i samma plan kan ge utslag. En del syns knappt, andra kan flimra i din scen. Vissa tyg-, tak- och dekorpaneler är dubbelsidiga med flit.

<details>
<summary>Underifrån, modell för modell</summary>

I [mätfilen](djup-04.json) står i tur och ordning antalet utslag, täckta pixlar och utslag på gemensamma kanter mellan vinklade trianglar. Här har jag räknat ihop båda detaljnivåerna.

| Modell | Alla utslag | Utanför gemensamma kanter |
|---|---:|---:|
| M29 nr 834 · 3 Kålltorp | 4 | 0 |
| Skansen Kronan | 14 | 1 |
| Ostindiefararen Götheborg | 22 | 2 |
| Läppstiftet – Lilla Bommen 1 | 20 | 5 |
| Feskekôrka | 7 | 0 |
| Ledbuss · 17 Östra Sjukhuset | 70 | 0 |
| Landshövdingehus · Haga | 26 | 3 |
| Palmhuset | 480 | 0 |
| Eriksbergskranen | 2 | 1 |
| M1 nr 15 · Lisebergslinjen | 6 | 2 |
| Älvsborgsbron | 31 | 0 |
| Kuggen | 140 | 2 |
| Älv-Snabben 4 · 285 Stenpiren | 49 | 0 |
| Karlatornet | 15 | 12 |
| Oscar Fredriks kyrka | 71 | 18 |
| Kålltorp · hållplatsskylt för linje 3 | 0 | 0 |
| M25 nr 559 · 3 Kålltorp | 24 | 1 |
| Lind i sommarskrud | 0 | 0 |
| Domkyrkobrunnen | 0 | 0 |
| Gathenhielmska Huset | 34 | 0 |
| Paddan 4 · Kanalbåt | 3 | 0 |
| Kronhuset | 4 | 2 |
| Gatlykta i gjutjärn | 7 | 1 |
| M28 nr 770 · 3 Kålltorp | 25 | 1 |
| Kronhusbodarna – gårdslänga | 6 | 6 |
| Parkbänk med träribbor | 1 | 1 |
| Drottning Kristinas Jaktslott | 2 | 2 |
| Hisingsbron – älvdelen | 15 | 2 |
| M31 nr 314 · 3 Kålltorp | 15 | 1 |
| Kontaktledning med stolpe · 24 m | 0 | 0 |
| Göteborgs domkyrka | 51 | 4 |
| Gathenhielmska Reservatet – trähusgård | 74 | 2 |
| Kajpollare | 0 | 0 |
| Nya Älvsborgs fästning | 0 | 0 |
| M32 nr 422 · 3 Kålltorp | 143 | 0 |
| Gatuspår · 12 m | 0 | 0 |
| Stora Saluhallen | 8 | 4 |
| Grand Central – Göteborgs centralstation | 388 | 0 |
| Livboj med stativ | 2 | 1 |
| Skansen Lejonet | 18 | 1 |
| M33A nr 508 · 3 Kålltorp | 53 | 0 |
| Trottoar · 12 m | 0 | 0 |
| Världskulturmuseet | 14 | 1 |
| Pedagogen – hus A | 8 | 4 |
| Sveriges 21 län · Göteborg | 17 | 0 |
| Universeum med Wisdome | 276 | 5 |
| M33B nr 498 · 3 Kålltorp | 55 | 0 |
| GöteborgsOperan | 13 | 9 |
| M34 nr 601 · 11 Saltholmen | 50 | 1 |
| Landshövdingehus · Majorna | 32 | 1 |

</details>
