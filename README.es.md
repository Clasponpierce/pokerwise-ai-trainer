<div align="center">

<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest">
  <img src="assets/banner.svg" width="100%" alt="Riverwise, coach de póker con IA: la pregunta por qué pierdo tanto desde la ciega pequeña, respondida con tus propios historiales de manos, 38 bb por cada 100 manos y tres barras que muestran de dónde salen las pérdidas">
</a>

<h1>Riverwise — Coach de póker con IA gratis para Windows, macOS y Linux</h1>

<p>
Riverwise es un analizador de manos de póker con IA, gratuito y de código abierto, para Windows, macOS y Linux, que responde preguntas sobre tus propios historiales de manos con un modelo local, después de jugar.
</p>

<p>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest"><img src="https://img.shields.io/github/v/release/Clasponpierce/pokerwise-ai-trainer?style=flat-square&labelColor=111824&color=7dd3fc&label=release" alt="Última versión de Riverwise" height="20"></a>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases"><img src="https://img.shields.io/github/downloads/Clasponpierce/pokerwise-ai-trainer/total?style=flat-square&labelColor=111824&color=28354a&label=downloads" alt="Descargas totales de Riverwise" height="20"></a>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/stargazers"><img src="https://img.shields.io/github/stars/Clasponpierce/pokerwise-ai-trainer?style=flat-square&labelColor=111824&color=28354a" alt="Estrellas de Riverwise en GitHub" height="20"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-28354a?style=flat-square&labelColor=111824" alt="Licencia MIT" height="20"></a>
<img src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-28354a?style=flat-square&labelColor=111824" alt="Windows, macOS y Linux" height="20">
<a href="https://github.com/DISCORD_INVITE"><img src="https://img.shields.io/badge/chat-Discord-28354a?style=flat-square&labelColor=111824" alt="Chat de la comunidad de Riverwise" height="20"></a>
</p>

<p>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip"><img src="https://img.shields.io/badge/Download-Windows-7dd3fc?style=for-the-badge&labelColor=111824&logo=windows&logoColor=e8eef6" alt="Descargar el coach de póker con IA Riverwise para Windows" height="38"></a>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip"><img src="https://img.shields.io/badge/Download-macOS-7dd3fc?style=for-the-badge&labelColor=111824&logo=apple&logoColor=e8eef6" alt="Descargar el coach de póker con IA Riverwise para macOS" height="38"></a>
<a href="https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip"><img src="https://img.shields.io/badge/Download-Linux-7dd3fc?style=for-the-badge&labelColor=111824&logo=linux&logoColor=e8eef6" alt="Descargar el coach de póker con IA Riverwise para Linux" height="38"></a>
</p>

<p>
<a href="README.md">English</a> · <b>Español</b> · <a href="README.ar.md">العربية</a> · <a href="README.hi.md">हिन्दी</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.th.md">ไทย</a>
</p>

<img src="assets/gifs/ai-poker-coach-ask-question.gif" width="92%" alt="Demo del coach de póker con IA: se escribe en Riverwise una pregunta sobre la ciega pequeña y aparece la respuesta con el winrate, un gráfico de dónde salen las pérdidas y una mano de ejemplo">

</div>

Escribes una pregunta como se la harías a un coach. Riverwise calcula la respuesta a partir de tu propia base de datos de manos, y un modelo de lenguaje en tu PC la explica con palabras sencillas: primero una frase, luego un gráfico y una de tus manos como ejemplo. Es un **coach de póker con IA** para la hora después de la sesión. No hay overlay, no lee la pantalla y no da consejos durante una mano.

<a id="at-a-glance"></a>
## De un vistazo

| | |
|---|---|
| **Qué es** | Una app de escritorio que responde, en lenguaje normal, preguntas sobre tus propios historiales de manos de póker |
| **Precio y licencia** | Gratis y de código abierto bajo MIT. Sin cuenta, sin anuncios, sin versión de pago |
| **Plataformas** | Windows 10 / 11 (x64), macOS 12+ (Apple Silicon e Intel), Linux x64 (AppImage y .deb) |
| **Modelo de IA** | Un modelo GGUF local que funciona sin conexión, o cualquier API compatible con OpenAI con tu propia clave |
| **Tus datos** | Las manos se quedan en un único archivo SQLite en tu computadora. Con el modelo local no se envía nada a ningún lado |
| **Cuándo funciona** | Después de jugar. Lee archivos de historial de manos guardados, nunca un cliente de póker, y bloquea el cuadro de preguntas mientras una sesión todavía se está escribiendo en disco |
| **Qué obtienes** | Una respuesta clara con un gráfico y una mano de ejemplo, preguntas de seguimiento, un plan de estudio en forma de checklist y las fuentes de cada respuesta |
| **Límites honestos** | La IA puede equivocarse. Riverwise no es un solver, y sus cifras valen lo que vale tu muestra |
| **Versión** | 1.0.0 |

<a id="contents"></a>
## Contenido

- [Doce preguntas que puedes hacer](#twelve-questions)
- [De qué se compone una respuesta](#anatomy)
- [De dónde salen los números](#sources)
- [Configurar un modelo local](#local-model)
- [O usa tu propia clave de API](#api-key)
- [Importar tus manos](#import)
- [Salas y reglas](#rooms)
- [Capturas de pantalla](#screenshots)
- [Descarga e instalación](#download)
- [Inicio rápido](#quick-start)
- [Riverwise y las alternativas](#compare)
- [Para qué lo usa la gente](#use-cases)
- [Preguntas frecuentes](#faq)
- [Hoja de ruta](#roadmap)
- [Hecho con](#built-with)
- [Contribuir](#contributing)
- [Licencia y avisos legales](#licence)
- [Juega con responsabilidad](#responsible-play)

<a id="twelve-questions"></a>
## Doce preguntas que puedes hacer

Cada ejemplo tiene las mismas tres partes: la pregunta tal como la escribirías, las primeras líneas de la respuesta y los datos con los que se armó la respuesta. Las cifras vienen de la base de datos de demostración que hay detrás de las capturas (48.210 manos, casi todas NL50 six-max). Las tuyas serán las de tu propio juego.

### Sobre tus leaks

**1 · "¿Por qué pierdo tanto desde la ciega pequeña?"**

> Tu ciega pequeña pierde **38 bb por cada 100 manos**. Los jugadores ganadores de tu límite pierden unas 22. Dos hábitos marcan la diferencia: haces limp en una de cada cinco manos y foldeas demasiado cuando alguien te resube (3-bet).

<sub>Hecha con 6.120 manos en la ciega pequeña en NL50 · el modelo leyó 40 de ellas · gráfico: botes con limp −14, fold ante resubidas −11, todo lo demás −13</sub>

<img src="assets/screenshots/ai-poker-coach-ask-your-hands.png" width="100%" alt="Respuesta del coach de póker con IA en Riverwise: la ciega pequeña pierde 38 bb por cada 100 manos, con un gráfico de barras de botes con limp, fold ante resubidas y todo lo demás, y una mano típica con K9 para reproducir">

**2 · "¿Pago demasiado en el river?"**

> Sí, contra apuestas grandes. Pagaste 37 de las últimas 68 apuestas en el river de tres cuartos de bote o más y ganaste 10 de esos calls, un 27 %. Una apuesta de ese tamaño necesita que ganes al menos el 30 % de las veces para no perder dinero.

<sub>Hecha con los últimos 30 días · todas las apuestas en el river que enfrentaste, agrupadas por tamaño</sub>

**3 · "¿A dónde se va mi dinero?"**

> Lo pierden dos posiciones. La ciega pequeña va a −38 y la ciega grande a −40 bb por cada 100; las otras cuatro posiciones ganan entre +5 y +34. En total estás en −2 bb por cada 100.

<sub>Hecha con 36.720 manos en NL50, separadas por posición</sub>

**4 · "¿Foldeo demasiado cuando alguien me resube?"**

> Sí. Foldeaste ante 449 de 660 resubidas, un 68 %. Los regulares ganadores de tu base de datos foldean alrededor del 55 %. Lo peor es la ciega pequeña, con un 73 %.

<sub>Hecha con todos los botes que abriste en NL50 · comparada con los regulares de los que tienes 1.500 manos o más</sub>

### Sobre una sesión

**5 · "Revisa la sesión de anoche."**

> 412 manos, 18,6 bb abajo una vez descontada la suerte en los all-in. Tres calls en el river costaron 31 bb entre los tres; las otras 409 manos ganaron 12,4 bb. Abre primero esas tres manos.

<sub>Hecha con la sesión del 26 de noviembre en NL50 · tres manos adjuntas</sub>

**6 · "¿Fue mala suerte o jugué mal?"**

> Sobre todo suerte. Metiste el dinero cinco veces como favorito y ganaste dos, es decir, 61 bb por debajo de lo que esas situaciones dan en promedio. Si quitas eso, la semana queda ligeramente en positivo.

<sub>Hecha con los últimos 7 días · botes all-in en los que se mostraron las cartas</sub>

**7 · "¿Juego peor al final de una sesión larga?"**

> Sí, a partir de unos 90 minutos. Tus primeros 90 minutos van a +3,1 bb por cada 100 y todo lo que viene después a −9,4. Además, al final juegas más manos: un 27 %, frente al 22 %.

<sub>Hecha con todas las sesiones, divididas en el minuto 90</sub>

### Sobre una mano

**8 · "¿Jugué mal esta mano?"**

> El error es la primera decisión. **Sube a 3 bb o foldea**; el limp es lo que te costó 12,5 bb. Después de un limp la ciega grande sube y juegas el resto fuera de posición con una mano que pocas veces hace más que un par.

<sub>Hecha con una mano, K♦ 9♣ en la ciega pequeña el 22 de noviembre · tal como se jugó −12,5 bb, foldeando antes del flop −0,5 bb</sub>

<img src="assets/screenshots/ai-poker-hand-analyzer-one-hand.png" width="100%" alt="Analizador de manos de póker con IA: Riverwise explica una mano calle por calle, K9 en la ciega pequeña, limp, call y fold, y compara las 12,5 bb perdidas con foldear antes del flop">

**9 · "Encuentra más manos como esta."**

> 37 más: ciega pequeña, un rey o una reina con kicker débil, un limp y luego un call a la subida. En conjunto perdieron 204 bb.

<sub>Hecha con las mismas 6.120 manos en la ciega pequeña, buscando la misma línea</sub>

### Sobre qué hacer ahora

**10 · "Hazme un plan de estudio."**

> Dos semanas, cinco pasos. **Empieza por el limp**: es lo que más te cuesta y lo más fácil de corregir.

<sub>Hecha con la respuesta sobre la ciega pequeña · el plan es un checklist, y Riverwise marca los pasos que puede comprobar después de cada importación</sub>

<img src="assets/gifs/ai-poker-study-plan.gif" width="100%" alt="Plan de estudio de póker con IA: el chip de seguimiento Hazme un plan de estudio se convierte en Riverwise en un checklist de cinco pasos y el primer paso queda marcado">

**11 · "¿Estoy listo para subir a NL100?"**

> Todavía no. En 36.720 manos en NL50 estás en −2 bb por cada 100. Llevar la ciega pequeña a las −22 que consiguen los jugadores ganadores te dejaría en torno a +0,7. Vuelve a preguntar cuando termines tu plan.

<sub>Hecha con 36.720 manos en NL50 · la cifra de la ciega pequeña y la tabla por posiciones de arriba</sub>

**12 · "¿Qué cambió desde el mes pasado?"** (preguntado cuatro semanas después)

> Dos cosas. Haces limp desde la ciega pequeña el 6 % de las veces en lugar del 20 %, y esa posición ahora pierde 29 bb por cada 100 en lugar de 38. Tus calls en el river no han cambiado.

<sub>Hecha con las últimas cuatro semanas frente a las cuatro anteriores</sub>

Hay una pregunta que no responderá: *"¿Qué hago con esta mano ahora mismo?"* Riverwise no ve una mano hasta que la sesión ha terminado. Consulta [Salas y reglas](#rooms).

<a id="anatomy"></a>
## De qué se compone una respuesta

Cada respuesta tiene las mismas cinco partes, en el mismo orden, para que la puedas leer en unos segundos.

1. **Primero, una frase.** El número por el que preguntaste, en letra grande: *"Tu ciega pequeña pierde 38 bb por cada 100 manos."*
2. **El motivo, en dos puntos cortos.** Hábitos, con palabras sencillas. Sin abreviaturas de estadísticas, salvo que las uses tú primero.
3. **Un gráfico.** Tres barras como máximo. Las dos que importan van en color; el resto, en gris.
4. **Una mano tuya.** Un ejemplo típico de tu propia base de datos, con un enlace para reproducirla (Replay).
5. **Qué preguntar después.** Tres chips de seguimiento, por ejemplo *"¿Qué debería subir en su lugar?"* o *"Hazme un plan de estudio"*.

Las preguntas se quedan en la lista de la izquierda, así que un hilo sobre tu ciega pequeña seguirá ahí el mes que viene, cuando preguntes qué cambió.

<a id="sources"></a>
## De dónde salen los números

Un modelo de lenguaje explica bien y cuenta mal. Riverwise mantiene separados los dos trabajos.

1. Tu pregunta se convierte en filtros: posición, límite, fechas, situación.
2. Riverwise calcula las cifras de tu base de datos con consultas normales. El modelo no hace esta parte.
3. Se eligen hasta 40 manos que encajan con los filtros para que el modelo las lea completas.
4. El modelo recibe las cifras y esas manos, y escribe la respuesta.

Abre **Fuentes** (Sources) debajo de cualquier respuesta para ver exactamente qué se usó: cuántas manos se contaron, cuántas leyó el modelo, qué filtros se aplicaron y cuántas manos se enviaron por internet (cero con el modelo local).

<img src="assets/screenshots/ai-poker-answer-sources-hands-used.png" width="100%" alt="Fuentes de una respuesta de póker con IA en Riverwise: 6.120 manos en la ciega pequeña contadas, 40 manos leídas por el modelo, 0 manos enviadas por internet, con los filtros y tres de las manos">

**La IA puede equivocarse.** Los conteos son exactos, porque se cuentan. La explicación y el consejo los escribe un modelo y pueden estar mal, sobre todo cuando la muestra es pequeña. Cuando un filtro encuentra menos de 500 manos, la respuesta lo dice en su primera línea. Las comparaciones como "los jugadores ganadores de tu límite" usan solo rivales de tu propia base de datos: sin bases de datos compartidas, sin manos obtenidas por datamining, sin solver.

<a id="local-model"></a>
## Configurar un modelo local

El modelo local es la opción por defecto. Se ejecuta en tu propia computadora, no necesita internet después de la descarga y tus manos nunca salen de tu equipo.

1. Abre **Modelo** (Model), la pastilla arriba a la derecha de la ventana.
2. Deja seleccionado **Modelo local** (Local model). Descarga el modelo inicial (unos 4,9 GB) o elige **Usar otro archivo GGUF** (Use another GGUF file) y selecciona un modelo que ya tengas.
3. Haz una pregunta. La primera respuesta tarda más porque el modelo tiene que cargarse.

Riverwise funciona con modelos GGUF locales. Cualquier modelo instruct en ese formato debería funcionar; los modelos más grandes escriben mejores respuestas y necesitan más memoria.

| Tu computadora | Tamaño de modelo que cabe | Qué esperar |
|---|---|---|
| 8 GB de RAM, sin tarjeta gráfica | 3–4B, 4 bits (unos 2,5 GB) | Respuestas cortas, lento pero usable |
| 16 GB de RAM, sin tarjeta gráfica | 7–9B, 4 bits (unos 5 GB) | La opción por defecto. Unas pocas palabras por segundo |
| Tarjeta gráfica con 8 GB o más | 7–9B, 4 o 6 bits | Rápido |
| Tarjeta gráfica con 16 GB o más | 12–14B o más | Rápido, con las mejores explicaciones |

Son orientaciones aproximadas, no benchmarks. La pantalla Modelo muestra la velocidad real en tu equipo.

<img src="assets/gifs/local-llm-or-api-key-switch.gif" width="100%" alt="LLM local para póker: cambiar Riverwise entre un modelo GGUF local que funciona sin conexión y tu propia clave de API compatible con OpenAI">

<a id="api-key"></a>
## O usa tu propia clave de API

Si tu computadora es demasiado lenta para un modelo local, o quieres uno más grande, conecta Riverwise a una API que ya pagas. Funciona con APIs compatibles con OpenAI, incluido un servidor que corra en tu propia red.

1. Abre **Modelo** y selecciona **Tu propia clave de API** (Your own API key).
2. Escribe el endpoint (por ejemplo `https://api.example.com/v1`), el nombre del modelo y tu clave. La clave se guarda en el llavero del sistema operativo, no en un archivo.
3. Pregunta como antes. La pastilla de arriba ahora dice *Your API key · online*.

Qué se envía a ese proveedor: tu pregunta, las cifras calculadas y hasta 40 manos como texto, con los nicks sustituidos por etiquetas de posición. Qué no se envía: tu base de datos, tus resultados fuera de la pregunta, nada mientras no estás preguntando. Le pagas directamente a tu proveedor; Riverwise no añade nada ni se queda con nada.

<a id="import"></a>
## Importar tus manos

Riverwise lee los archivos de texto de historial de manos que tu cliente de póker guarda en disco.

1. Abre **Tus manos** (Your hands), el contador de manos abajo en la barra izquierda.
2. Elige la carpeta donde tu cliente guarda los historiales de manos, o arrastra archivos a la ventana.
3. Olvídate. Riverwise vigila la carpeta e importa cada sesión cuando su archivo lleva 10 minutos sin cambios, así que una sesión aparece cuando ya terminó, no durante el juego. Mientras un archivo de una carpeta vigilada todavía se está escribiendo, el cuadro de preguntas está bloqueado: no hay respuestas mientras juegas.

<img src="assets/screenshots/poker-hand-history-import.png" width="100%" alt="Importación de historiales de manos de póker en Riverwise: carpetas vigiladas de PokerStars y Winamax, archivos soltados, 48.210 manos en la base de datos y una zona para soltar archivos de historial">

La versión 1.0.0 lee historiales de manos de cash game de No-Limit Hold'em en los formatos de texto de PokerStars, Winamax, iPoker, 888poker y WPN. Los torneos y el Omaha están en la [hoja de ruta](#roadmap).

<a id="rooms"></a>
## Salas y reglas

Riverwise es una herramienta de estudio para después de la sesión. No lee la ventana ni la memoria de ningún cliente de póker, no muestra nada sobre una mesa y no da consejos durante una mano. Trabaja con archivos guardados, sin nada ejecutándose junto al cliente, que es la opción segura por defecto para cualquier herramienta de póker.

Aun así, las salas deciden qué puedes usar, sus reglas son distintas y cambian. Al momento de escribir esto (finales de 2026):

| Sala o red | Herramientas de terceros junto al cliente | Qué significa para Riverwise |
|---|---|---|
| GGPoker | Todo software de terceros está prohibido; desde el 1 de diciembre de 2026 el cliente lo detecta | Nunca lo tengas abierto mientras juegas. Si puedes estudiar después tus manos exportadas con software externo lo decide la sala |
| PokerStars | Solo se permiten las herramientas de su lista publicada. Riverwise es nuevo y no está en esa lista | Cierra el cliente antes de abrir Riverwise, y revisa la lista primero |
| CoinPoker | HUDs, trackers, solvers y entrenadores están prohibidos (desde junio de 2026) | Igual que GGPoker |
| WPT Global | Todo software de terceros está prohibido | Igual que GGPoker |
| partypoker | Los HUD de trackers están prohibidos y los historiales de manos están restringidos | Puede que no tengas nada que importar |
| Winamax, iPoker, 888poker, WPN / ACR | Según se informa, los trackers están permitidos. No pudimos confirmarlo en una página oficial | El estudio después de la sesión es el caso de menor riesgo. Compruébalo de todos modos |

Lee las reglas de la propia sala antes de usar cualquier herramienta, incluida esta. Y no escribas en Riverwise ni en ningún otro asistente una mano que todavía estás jugando: eso es asistencia en tiempo real, y prácticamente todas las salas la prohíben.

<a id="screenshots"></a>
## Capturas de pantalla

<table>
<tr>
<td width="50%"><img src="assets/screenshots/ai-poker-coach-ask-your-hands.png" width="100%" alt="Pantalla Preguntar de Riverwise: respuesta del coach de póker con IA sobre las pérdidas en la ciega pequeña"><br><sub><b>Preguntar.</b> Una pregunta, una respuesta.</sub></td>
<td width="50%"><img src="assets/screenshots/ai-poker-study-plan-checklist.png" width="100%" alt="Pantalla Plan de Riverwise: plan de estudio de póker con IA como checklist de cinco pasos"><br><sub><b>Plan.</b> Un plan de estudio que puedes ir tachando.</sub></td>
</tr>
<tr>
<td><img src="assets/screenshots/ai-poker-hand-analyzer-one-hand.png" width="100%" alt="Pantalla Mano de Riverwise: analizar una mano de póker con IA, calle por calle"><br><sub><b>Mano.</b> Una mano, calle por calle.</sub></td>
<td><img src="assets/screenshots/ai-poker-answer-sources-hands-used.png" width="100%" alt="Pantalla Fuentes de Riverwise: manos contadas, manos leídas por el modelo y filtros usados"><br><sub><b>Fuentes.</b> Lo que usó la respuesta.</sub></td>
</tr>
<tr>
<td><img src="assets/screenshots/poker-hand-history-import.png" width="100%" alt="Pantalla de importación de Riverwise: carpetas de historiales de manos de póker y una zona para soltar archivos"><br><sub><b>Tus manos.</b> Carpetas y archivos.</sub></td>
<td><img src="assets/screenshots/local-llm-poker-model-or-api-key.png" width="100%" alt="Pantalla Modelo de Riverwise: LLM local que funciona sin conexión o tu propia clave de API, con datos de privacidad"><br><sub><b>Modelo.</b> Local, o tu propia clave.</sub></td>
</tr>
</table>

<a id="download"></a>
## Descarga e instalación

| Sistema | Descarga | Instalación |
|---|---|---|
| **Windows 10 / 11** (x64) | [Riverwise-Setup-1.0.0-x64.exe](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip) · [zip portable](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip) | Ejecuta el instalador, o descomprime e inicia `Riverwise.exe` |
| **macOS 12+** (Apple Silicon e Intel) | [Riverwise-1.0.0-universal.dmg](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip) | Abre la imagen de disco y arrastra Riverwise a Aplicaciones |
| **Linux** (x64) | [AppImage](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip) · [.deb](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest/download/pokerwise-ai-trainer.zip) | Aplica `chmod +x` al AppImage y ejecútalo, o `sudo apt install ./riverwise_1.0.0_amd64.deb` |

Las sumas de verificación están en `SHA256SUMS.txt`, en la [página de versiones](https://github.com/Clasponpierce/pokerwise-ai-trainer/releases/latest).

**Requisitos del sistema**

- Un sistema de 64 bits: Windows 10 u 11, macOS 12 o posterior, o una distribución de Linux actual.
- 8 GB de RAM como mínimo para el modelo local; con 16 GB vas cómodo. La tarjeta gráfica es opcional.
- Unos 400 MB de disco para la app, más entre 2,5 y 9 GB para un archivo de modelo.
- Internet solo para descargar el modelo, para el modo API y para la búsqueda diaria de actualizaciones, que puedes desactivar en el menú de la app.

<a id="quick-start"></a>
## Inicio rápido

1. **Instala Riverwise** y abre **Tus manos**. Indícale la carpeta donde tu cliente de póker guarda los historiales de manos.
2. **Elige un modelo.** Descarga el modelo inicial, elige tu propio archivo GGUF o escribe una clave de API.
3. **Pregunta.** Empieza con *"¿A dónde se va mi dinero?"* y sigue los chips que aparecen debajo de la respuesta.

<a id="compare"></a>
## Riverwise y las alternativas

Al momento de escribir esto (finales de 2026). Los productos cambian; revisa sus propios sitios antes de decidir.

| | Riverwise | GTO Wizard (funciones de análisis e IA) | Un chatbot general con manos pegadas |
|---|---|---|---|
| Lee toda tu base de datos de manos | ✅ en tu computadora | Las manos que subes al servicio | Solo lo que pegas |
| Cifras calculadas a partir de datos, no escritas por el modelo | ✅ | ✅ basadas en solver | ❌ |
| Estrategia de nivel solver | ❌ no es un solver | ✅ | ❌ |
| Funciona sin conexión | ✅ con un modelo local | ❌ servicio web | Depende del chatbot |
| Código abierto | ✅ MIT | ❌ | Depende del chatbot |
| Precio | Gratis | De pago, con plan gratuito | Gratis o de pago |

Si quieres saber qué haría un solver en una situación, usa un entrenador basado en solver; Riverwise no te lo va a decir. Riverwise es para la otra pregunta: *¿qué sigo haciendo, en mis propias manos, que me cuesta dinero?* Para quien hoy estudia con una hoja de cálculo y un chatbot, es una alternativa gratuita que hace las cuentas por ti y mantiene las manos en tu equipo.

<a id="use-cases"></a>
## Para qué lo usa la gente

- **Un coach de póker con IA para micro y bajos límites.** Un coach humano cuesta más que los buy-ins que juegas. Riverwise responde gratis las primeras cien preguntas.
- **Analizar manos de póker con IA, sin conexión.** Un modelo local significa nada de subir archivos, ni cuenta, ni suscripción. Funciona en una laptop en el tren.
- **Un LLM local para historiales de manos de póker.** Si ya usas modelos GGUF, conecta Riverwise a uno y él se encarga de la base de datos, los filtros y los prompts.
- **Un buscador de leaks de póker en lenguaje normal.** Pregunta "a dónde se va mi dinero" en lugar de armar reportes y leer tablas de estadísticas.
- **Un plan de estudio de póker.** Convierte cualquier respuesta en un checklist que se comprueba solo con tus próximas sesiones.
- **Una revisión después de la sesión sin nada abierto en la mesa.** Juegas solo con el cliente y estudias cuando está cerrado.

<a id="faq"></a>
## Preguntas frecuentes

<details>
<summary><b>¿Riverwise es gratis?</b></summary>

Sí. Riverwise es gratuito y de código abierto bajo la licencia MIT, sin cuenta, sin anuncios y sin versión de pago. Usar el modelo local no cuesta nada. Si eliges una clave de API, le pagas a tu propio proveedor por lo que uses.
</details>

<details>
<summary><b>¿Existe un coach de póker con IA que funcione sin conexión?</b></summary>

Sí. Riverwise ejecuta un modelo GGUF local en tu propia computadora, así que responde sin conexión a internet. Solo necesitas conexión una vez, para descargar un archivo de modelo.
</details>

<details>
<summary><b>¿Puedo usar Riverwise mientras juego?</b></summary>

No. Riverwise es una herramienta para después de la sesión: mientras un archivo de historial de una carpeta vigilada todavía se está escribiendo, bloquea el cuadro de preguntas, e importa la sesión 10 minutos después de la última mano. Preguntarle a cualquier herramienta qué hacer en una mano que todavía estás jugando es asistencia en tiempo real, y prácticamente todas las salas la prohíben.
</details>

<details>
<summary><b>¿Está permitido Riverwise en PokerStars, GGPoker y otras salas de póker?</b></summary>

Depende de la sala, y las reglas cambian, así que lee primero la página de la propia sala. Al momento de escribir esto (finales de 2026), GGPoker, CoinPoker y WPT Global prohíben herramientas de terceros ejecutándose junto al cliente, PokerStars solo permite las herramientas de su lista publicada (Riverwise es nuevo y no está en ella), partypoker prohíbe los HUD de trackers y, según se informa, Winamax, iPoker, 888poker y WPN / ACR permiten trackers. Riverwise nunca se ejecuta en la mesa, pero eso no lo pone por encima de las reglas de una sala. Consulta [Salas y reglas](#rooms).
</details>

<details>
<summary><b>¿Analizar manos de póker con IA es hacer trampa?</b></summary>

No cuando lo haces después de la sesión, con tus propias manos: eso es estudiar, como repasar manos con un coach. Se convierte en trampa cuando un software te aconseja durante una mano, juega por ti o usa manos que no jugaste. Riverwise no hace nada de eso.
</details>

<details>
<summary><b>¿Riverwise sube mis historiales de manos?</b></summary>

No. Las manos se guardan en un archivo SQLite local y, con el modelo local, nada sale de tu computadora. No hay cuenta ni telemetría. Si cambias a una clave de API, tu pregunta, las cifras calculadas y hasta 40 manos (con los nicks sustituidos por etiquetas de posición) se envían al proveedor que elegiste, y a ningún otro lado.
</details>

<details>
<summary><b>¿Qué modelos de IA funcionan con Riverwise?</b></summary>

Riverwise funciona con modelos GGUF locales y con APIs compatibles con OpenAI. Para uso local, un modelo instruct de 7 a 9 mil millones de parámetros a 4 bits es una buena opción por defecto en una computadora con 16 GB de RAM.
</details>

<details>
<summary><b>¿Qué computadora necesito para usar una IA de póker en local?</b></summary>

8 GB de RAM es el mínimo y con 16 GB vas cómodo; no hace falta tarjeta gráfica. Una tarjeta con 8 GB o más hace que las respuestas sean mucho más rápidas. Si tu equipo es demasiado lento, usa una clave de API.
</details>

<details>
<summary><b>¿Se puede equivocar la IA?</b></summary>

Sí. Las cifras se calculan a partir de tu base de datos, así que son exactas, pero la explicación y el consejo los escribe un modelo de lenguaje y pueden estar mal, sobre todo cuando la muestra es pequeña. Toma una respuesta como una pista que debes comprobar en tus propias manos, no como un veredicto.
</details>

<details>
<summary><b>¿Riverwise es un solver? ¿Da respuestas GTO?</b></summary>

No. Riverwise no resuelve nada y no pretende dar un juego óptimo según la teoría de juegos (GTO). Describe lo que haces, con qué frecuencia y cuánto te cuesta, y lo compara con los rivales ganadores de tu propia base de datos.
</details>

<details>
<summary><b>¿Qué historiales de manos puede leer Riverwise?</b></summary>

La versión 1.0.0 lee historiales de manos de cash game de No-Limit Hold'em guardados como texto en los formatos de PokerStars, Winamax, iPoker, 888poker y WPN. Necesita los archivos que tu cliente escribe en disco; no captura nada de la pantalla.
</details>

<details>
<summary><b>¿Por qué no pegar mis manos en un chatbot?</b></summary>

Puedes, para una mano. Un chatbot solo ve lo que pegas y tiene que adivinar tus estadísticas; Riverwise las calcula a partir de todas las manos que has jugado, elige las que vale la pena leer y las mantiene en tu computadora.
</details>

<a id="roadmap"></a>
## Hoja de ruta

- [x] Preguntar con palabras sencillas, chips de seguimiento, planes de estudio
- [x] Preguntas sobre una sola mano
- [x] Fuentes para cada respuesta
- [x] Modelos GGUF locales y APIs compatibles con OpenAI
- [ ] Torneos (MTT y sit-and-go), con stacks en ciegas grandes
- [ ] Pot-Limit Omaha
- [ ] Más formatos de historial de manos
- [ ] Comparar dos periodos lado a lado
- [ ] Exportar una respuesta como Markdown o como imagen
- [ ] Interfaz en español, árabe, hindi, chino y tailandés

<a id="built-with"></a>
## Hecho con

- **[Tauri 2](https://tauri.app)** y **Rust** para la app, el importador y las consultas
- **SQLite** para la base de datos de manos, un único archivo en tu disco
- **[llama.cpp](https://github.com/ggml-org/llama.cpp)** como runtime incluido para modelos GGUF locales
- **TypeScript** para la interfaz

<a id="contributing"></a>
## Contribuir

Los reportes de errores, parsers de historiales de manos, mejoras de prompts y traducciones son bienvenidos. Lee primero [CONTRIBUTING.md](CONTRIBUTING.md); los reportes de seguridad van por [SECURITY.md](SECURITY.md). Los cambios están en [CHANGELOG.md](CHANGELOG.md), y la especificación de la interfaz en [design/DESIGN.md](design/DESIGN.md).

<a id="licence"></a>
## Licencia y avisos legales

Riverwise se publica bajo la [licencia MIT](LICENSE).

Riverwise es un proyecto independiente de código abierto. No está afiliado a PokerStars, GGPoker ni a ninguna sala de póker; los nombres pertenecen a sus dueños. "Compatible con OpenAI" describe solo un formato de API; Riverwise no está afiliado a ninguna empresa de IA. Las cifras de ejemplo de este README son ilustrativas.

<a id="responsible-play"></a>
## Juega con responsabilidad

El póker con dinero real es para adultos: mayores de 18 años, o la edad legal donde vivas. Decide tus límites antes de sentarte y respétalos. Si jugar deja de ser divertido, hay ayuda gratuita en [BeGambleAware](https://www.begambleaware.org), [GamCare](https://www.gamcare.org.uk) y en el 1-800-GAMBLER en Estados Unidos. El póker online con dinero real está restringido o es ilegal en algunos países; Riverwise es una herramienta de estudio, para usar donde jugar sea legal.

---

<sub>Si Riverwise te ayudó a encontrar un leak, una estrella en el repo ayuda a que otros jugadores lo encuentren.</sub>

<sub><b>Palabras clave:</b> coach de póker con IA, coach de póker con IA gratis, analizador de manos de póker con IA, analizar manos de póker con IA, análisis de historiales de manos de póker, póker online, LLM local para póker, asistente de póker GGUF, coach de póker sin conexión, buscador de leaks de póker, plan de estudio de póker, revisión de sesión de póker, cash game de No-Limit Hold'em, software de póker de código abierto para Windows, macOS y Linux.</sub>
