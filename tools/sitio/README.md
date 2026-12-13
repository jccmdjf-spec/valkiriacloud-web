# Generador del sitio

`build.py` escribe las páginas HTML del sitio a partir de `productos.json`
(empresa, productos, textos y capturas). No se copia al web root.

```powershell
python -I tools/sitio/build.py . <carpeta_legales_origen>
```

- Productos, textos verificados y capturas: editar `productos.json`.
- Capturas: `assets/img/capturas/<producto>/`, solo con datos ficticios
  (empresa demo «Internet Demo S.A.S.»). Las de celular llevan `"movil": true`.
- Legales: el texto vigente es el de las versiones del 30-oct-2026 (commit
  `0994453`); el segundo argumento apunta a esa copia sin modificar.
