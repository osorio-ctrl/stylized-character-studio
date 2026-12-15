# Chibi Motion Toolkit

Herramientas locales para pasar clips de Unreal a un personaje chibi riggeado y probarlos en Three.js. No contiene modelos ni animaciones de terceros.

1. Abre tu copia autorizada de Game Animation Sample en Unreal. Activa Python Editor Script Plugin si aún no está activo y el editor te pide reiniciar.
2. En el Content Browser, selecciona solo **Animation Sequence**, no Blend Spaces, Montages ni Pose Search Databases. Empieza por reposo, caminata, arranque, frenada y giro.
3. Ejecuta `export_selected_fbx.py` dentro de Unreal (File → Execute Python Script, si tu versión lo ofrece). Exporta a Descargas/ChibiMotionLocal, sin copiar el maniquí ni sobrescribir exportaciones existentes. Alternativa manual: abre la secuencia y elige Export Asset → Animation Data.
4. En Blender, adapta los clips al esqueleto de tu chibi, hornea las Actions, y exporta un GLB autocontenido con animaciones. Mantén una copia con la traslación y rotación del hueso raíz. Evita mover al personaje dos veces si un controlador ya aplica el desplazamiento.
5. Descarga `preview.html` y ábrelo en Chrome o Edge con Internet para cargar Three.js. Elige el GLB local. Para los clips de prueba evita compresión que requiera decodificadores externos. El visor comprueba clips individuales, no implementa retargeting ni Motion Matching.

Para la integración futura, construye un índice de poses en coordenadas relativas a la raíz (trayectoria, dirección y contactos de pies) y mide el deslizamiento antes de añadir IK. No envíes los assets marcados NoAI a una herramienta de IA ni los distribuyas por separado. Conserva los FBX/GLB con licencia fuera de Git y de la carpeta que despliegas. Consulta los términos de tu adquisición en Fab.

El código de estas herramientas se distribuye bajo MIT; esa licencia no cubre el contenido de Epic ni otros archivos importados.


## Exportación completa y movimiento local

Ejecuta `export_all_fbx.py` en el proyecto Unreal que contiene la biblioteca original (Python Editor Script Plugin). Recorre todas las Animation Sequences del registro bajo /Game y escribe un FBX por secuencia, conservando las carpetas del proyecto en Descargas/ChibiMotionLocal/library. Puedes volver a ejecutarlo para continuar desde las exportaciones válidas. El informe local export-report.json registra el total, los archivos existentes, los exportados y los fallidos. El script no guarda cambios en las secuencias de Unreal. La carpeta de destino puede cambiarse mediante CHIBI_EXPORT_ROOT.

El visor acepta una malla GLB con skin y varios GLB que contienen clips ya adaptados al mismo esqueleto. Examina las curvas y registra las pistas incompatibles, valores no finitos y alteraciones de escala o longitud de hueso. Los límites conservadores (5 % de escala y 10 % de longitud) están pensados para personajes de proporciones fijas; un clip aprobado aún requiere revisión visual, especialmente caderas, rodillas, manos y contacto con el suelo.

Selecciona los clips de reposo y caminata, ambos en el sitio, pulsa Activar movimiento y usa WASD o las flechas con foco en el visor. Los clips se mezclan al cambiar de locomoción. La velocidad de prueba es proporcional a la altura de la malla; los clips con desplazamiento horizontal detectado en el hueso raíz quedan fuera del selector de locomoción. Ajusta la orientación y las velocidades según tu personaje durante la integración final. Este control es una prueba de locomoción de dos estados. El retargeting, la búsqueda de poses de Motion Matching y la validación anatómica de cada clip requieren el rig original y las animaciones adaptadas.

Mantén la biblioteca de archivos originales y derivados fuera de Git y del directorio de despliegue. Ambos proyectos pueden leer los GLB adaptados directamente de una biblioteca local compartida mediante el selector de archivos.
## Studio v9 — malla maestra y laboratorio de movimiento

- `blender/chibi-master.blend`: fuente de la malla maestra de 4.168 vértices y 4.166 quads, 76 huesos y correctivos de hombro/espalda. Los GLB propios están en `studio/public/models/`. La atribución y licencia de la malla se detallan en [ASSET-LICENSE.md](ASSET-LICENSE.md). Renders y auditorías: `evidence/v9/`.
- `studio/`: visor Three.js + TypeScript + Vite. Ejecuta `cd studio`, `npm ci`, `npm run dev -- --port 4173` y abre `http://127.0.0.1:4173/?detalle=2`. `npm run build` copia únicamente los modelos aprobados; `node --test tests/motion.test.mjs` prueba búsqueda y límites.
- Biblioteca **privada local**: coloca la exportación FBX autorizada fuera de Git. Con Node 22+ ejecuta desde `studio`:
  ```sh
  node tools/retarget.mjs <carpeta-FBX> public/models/chibi-master-quads-low.glb public/local-motion
  node tools/qa-motion.mjs public/local-motion public/models/chibi-master-quads-low.glb
  node tools/index-local.mjs public/local-motion public/models/chibi-master-quads-low.glb
  ```
  Los argumentos opcionales de los primeros dos comandos son índice de trabajador y total de trabajadores. Se generan clips por archivo, catálogo y diagnóstico; no se incluye la biblioteca Unreal original ni sus derivados en Git. El visor permite buscar/categorizar y reproducir clips individualmente. Los identificados como revisión no entran al índice de locomoción.
- Motion matching: indexa muestras de poses de clips de reposo/caminata/carrera/sprint, con posición y velocidad de articulaciones relativas a la raíz y trayectoria futura (0,20/0,45/0,75 s). WASD/flechas cambian la trayectoria consultada. Se elige un fotograma por distancia ponderada y se mezcla desde su tiempo concreto; no es una FSM idle/walk. La reproducción manual sigue siendo independiente. La corrección de escala/proporciones se aplica a la animación, no a la malla. No se afirma equivalencia completa al sistema Pose Search de Unreal, ni validación visual de todos los clips.
- Movimiento procedural: prueba interactiva de IK de dos segmentos, escalones fijos y objetivo de mano, 49 huesos con rangos locales (rodillas: 0–125° en X, ±3° en Y/Z). Límite de alcance sin alargar huesos; clavícula/pelvis pueden compensar. Es un laboratorio; los límites restantes son conservadores y requieren validación artística por tipo de movimiento, no un solucionador universal de colisiones o balance.
- QA por clip: seis muestras, escala, valores no finitos y elongación de aristas en la malla ligera. Los resultados no prueban que cada fotograma intermedio carezca de intersecciones. Las animaciones de diagnóstico o esqueletos incompatibles aparecen como rechazadas en el informe local.

### Verificación de la biblioteca local

El procesamiento del ZIP suministrado encontró 2.161 entradas de biblioteca (más cinco exportaciones adicionales de selección). Se adaptaron 2.159; dos archivos de corrección facial/neck-only no contienen la anatomía corporal necesaria. El control de deformación por muestreo marcó 24 para revisión y 2.135 sin alertas del umbral configurado. El índice activo incluye 993 clips y 46.721 fotogramas de búsqueda. Se verificaron entradas de avance y lateral en el visor: el buscador cambió el clip y su tiempo. La malla maestra conserva su SHA-256 exacto. Véase [informe resumido](evidence/motion-summary.json). El informe no incluye datos de las animaciones.
