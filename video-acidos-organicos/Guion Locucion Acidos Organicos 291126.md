# Guion de locución — Video Ácidos Orgánicos · Tellus Agroinnovación
Formato 9:16 · 60 s · Graba en un lugar sin eco, a ritmo pausado (~130 palabras/min). Cada frase debe caber en su ventana.

| Tiempo | Locución |
|---|---|
| 00:00 – 00:06 | La naturaleza lleva millones de años perfeccionando sus mecanismos de supervivencia, nutrición y adaptación. |
| 00:06 – 00:12 | En el interior de cada planta existe un extraordinario sistema de transformación y equilibrio molecular. |
| 00:12 – 00:19 | Los ácidos orgánicos de bajo peso molecular son protagonistas de este sistema. |
| 00:19 – 00:27 | Malato y citrato, intermediarios del ciclo de Krebs, mueven energía y carbono dentro de la célula. |
| 00:27 – 00:36 | Ante deficiencia de fósforo o toxicidad de aluminio, la raíz los libera: solubiliza nutrientes y neutraliza metales. |
| 00:36 – 00:43 | Regulan pH, equilibrio redox y potencial osmótico: la base de la tolerancia al estrés. |
| 00:43 – 00:50 | En Tellus estudiamos estos mecanismos para desarrollar formulaciones inspiradas en la propia fisiología vegetal. |
| 00:50 – 00:55 | No buscamos sustituir a la naturaleza. Buscamos comprenderla para potenciarla. |
| 00:55 – 01:00 | Tellus Agroinnovación. Innovación que previene, tecnología que protege. |

Mezcla: voz a −14 LUFS; música (`musica.wav`) bajarla ~12 dB bajo la voz.
Comando: `ffmpeg -i "Video Acidos Organicos Tellus 291126.mp4" -i voz.wav -filter_complex "[0:a]volume=0.25[m];[m][1:a]amix=inputs=2:duration=first[a]" -map 0:v -map "[a]" -c:v copy -c:a aac "Video Final.mp4"`
