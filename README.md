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