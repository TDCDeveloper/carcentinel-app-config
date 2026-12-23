# carcentinel-app-config

Configuración remota **pública** que lee la app CarCentinel.
No guardar aquí secretos ni datos internos.

URL: https://tdcdeveloper.github.io/carcentinel-app-config/app_config.json

| Campo | Efecto |
|-------|--------|
| `android/ios.min_build` | Builds menores deben actualizar (bloqueo) |
| `android/ios.latest_build` | Builds menores ven un aviso opcional |
| `fleetcentinel.show_dialog` | Diálogo de FleetCentinel en Home para sesiones Fleet |
| `fleetcentinel.show_in_login` | Tab camión del login: descarga (`true`) o formulario (`false`) |
| `fleetcentinel.dialog_blocking` | Home: `true` el diálogo no se puede cerrar. Ausente o `false`: descartable |

El build es el número tras `+` en `pubspec.yaml` (p. ej. `2.7.2+268` → `268`).

Reglas:
- Cambios siempre por PR con revisión; el check `validate` debe pasar.
- Subir `min_build` solo cuando ese build esté disponible al 100 % en la tienda.
- Borrar este archivo **no** desbloquea a nadie: la app usa la última copia válida.
- GitHub Pages puede tardar unos minutos en servir los cambios.
