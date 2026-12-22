# Fuente de la web

Todo lo necesario para regenerar `index.html` y los mockups.

- `generadores/`: scripts de Python que generan la web y los mockups a partir del mismo código.
  - `gen.py`: estilos comunes, cabecera, pie, agente y rutas de salida.
  - `home.py`: página de inicio (`python3 home.py <alto escritorio> <alto móvil>`).
  - `blocks.py`: las cinco páginas de bloque (recibe un JSON con los altos de cada página).
  - `site.py`: junta todo en un solo `index.html` (logo y fotos incrustados, navegación, ventana "Hablemos").
- `imagenes/`: logo negro y fotos de Claudia y Florencia ya recortadas.
- `mockups/`: los archivos del lienzo de diseño (escritorio y móvil de cada página, ventana "Hablemos" y estudio del agente).

Las rutas de los scripts apuntan a las carpetas de trabajo donde se crearon (`/home/claude/...`). Para usarlos en otro sitio, cambia `OUT` y `PHOTOS` en `gen.py` y las rutas del final de `site.py`.

Cómo actualizar la web: ver `04-operaciones/sops/sop-actualizar-web.md` en el brain.
