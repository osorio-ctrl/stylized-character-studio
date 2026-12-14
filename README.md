# Chibi Motion Toolkit

Herramientas locales para pasar clips de Unreal a un personaje chibi riggeado y probarlos en Three.js. No contiene modelos ni animaciones de terceros.

1. Abre tu copia autorizada de Game Animation Sample en Unreal. Activa Python Editor Script Plugin si aún no está activo y el editor te pide reiniciar.
2. En el Content Browser, selecciona solo **Animation Sequence**, no Blend Spaces, Montages ni Pose Search Databases. Empieza por reposo, caminata, arranque, frenada y giro.
3. Ejecuta `export_selected_fbx.py` dentro de Unreal (File → Execute Python Script, si tu versión lo ofrece). Exporta a Descargas/ChibiMotionLocal, sin copiar el maniquí ni sobrescribir exportaciones existentes. Alternativa manual: abre la secuencia y elige Export Asset → Animation Data.
4. En Blender, adapta los clips al esqueleto de tu chibi, hornea las Actions, y exporta un GLB autocontenido con animaciones. Mantén una copia con la traslación y rotación del hueso raíz. Evita mover al personaje dos veces si un controlador ya aplica el desplazamiento.
5. Descarga `preview.html` y ábrelo en Chrome o Edge con Internet para cargar Three.js. Elige el GLB local. Para los clips de prueba evita compresión que requiera decodificadores externos. El visor comprueba clips individuales, no implementa retargeting ni Motion Matching.

Para la integración futura, construye un índice de poses en coordenadas relativas a la raíz (trayectoria, dirección y contactos de pies) y mide el deslizamiento antes de añadir IK. No envíes los assets marcados NoAI a una herramienta de IA ni los distribuyas por separado. Conserva los FBX/GLB con licencia fuera de Git y de la carpeta que despliegas. Consulta los términos de tu adquisición en Fab.

El código de estas herramientas se distribuye bajo MIT; esa licencia no cubre el contenido de Epic ni otros archivos importados.
