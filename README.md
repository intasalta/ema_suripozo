# Estación Meteorológica Automática — Suri Pozo Olleros

Proyecto independiente listo para publicar en GitHub Pages con actualización automática desde **Ecowitt.net (enlace compartido público, sin necesidad de API keys ni login)**.

- **Estación:** Suri Pozo Olleros (`suri_pozo`)
- **Organización:** Eco Desarrollo Salta S.A. / Olmedo Agropecuaria S.A.
- **Ubicación:** Olleros, Anta, Salta (Lat -25.100656 | Long -64.225711, Altitud: 408 msnm)
- **Ecowitt Share ID:** `219632`
- **Modelo / Gateway:** Ecowitt (Estación Automática)
- **Enlace Ecowitt:** https://www.ecowitt.net/home/share?authorize=13TK28&device_id=SUVGQkRoVzJXQW1ObTZWVjJLNTZ4dz09

> **Nota técnica:** En el relevamiento inicial se observó que entre 15:15 y 15:40 solo actualizaba presión en la tabla diaria mientras los sensores exteriores figuraban '-', aunque las tarjetas en vivo sí reportaban datos.

## Archivos generados automáticamente

- `current.json`: Condiciones actuales + extremos diarios, mensuales y anuales + alertas de sensor.
- `archive_cache.json`: Caché móvil de registros recientes (últimos 10 días).
- `downld02.txt` / `.csv` / `.xlsx`: Reporte de las últimas 48 horas (intervalos de 30 min).
- `downld08.txt` / `.csv` / `.xlsx`: Reporte de los últimos 8 días (intervalos de 30 min).
- `ecowitt_diario.csv` / `.xlsx` / `.xls`: Último día en formato original de doble encabezado Ecowitt (5 min).
- `datos_diarios.json` / `.csv` / `.xlsx`: Acumulado diario histórico persistente.
- `NOAAMO.TXT` y `NOAAYR.TXT`: Resúmenes mensuales y anuales en formato NOAA.
- `YYYY_MM.pdf` e `informes.json`: Informes climatológicos mensuales en PDF generados automáticamente al cierre de cada mes.
- `index.html`, `resumen.html`, `tiempo_hoy.html`: Tablero principal, resumen mensual/anual con descargas Excel/PDF y vista móvil PWA.

## Imágenes institucionales requeridas

Para mostrar los logotipos institucionales en el encabezado, pie de página y PWA, copiar en esta carpeta:

- `logo_inta.png`
- `MECON-Agricultura-BLANCO.png`
- `icono_app.png`

## Configuración en GitHub Pages

1. Crear un repositorio en GitHub y subir el contenido completo de esta carpeta.
2. En **Settings → Actions → General**, verificar permisos de lectura y escritura para *Workflow permissions*.
3. En **Settings → Pages**, habilitar **Deploy from a branch** (`main` / `root`).
4. El workflow `.github/workflows/actualizar_clima.yml` actualizará los datos cada 30 minutos automáticamente. **No requiere configurar Secrets.**

## Ejecución local / Backfill histórico

```bash
pip install pandas openpyxl reportlab
python actualizar_clima.py
# Descarga histórica desde Ecowitt y generación de PDFs mensuales:
python backfill_anio.py --start 2026-01-01 --include-current-pdf
```
