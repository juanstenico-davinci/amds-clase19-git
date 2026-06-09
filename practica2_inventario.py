"""
================================================================================
 PRÁCTICA 2 - "Misión Rescate" (individual)
 Análisis y Metodología de Sistemas · Clase 16 - Git Profesional
================================================================================
 Vas a meter A PROPÓSITO un commit que ROMPE la app y despues rescatarla con
 'git revert' (SIN borrar el historial). Todo sobre tu propio repo.

 Corré los comandos en la TERMINAL de VS Code  (Ver -> Terminal).
--------------------------------------------------------------------------------
 PARTE A - Romper a proposito (crear el escenario)
   1. git checkout main && git pull
   2. Editá la [LÍNEA DEL PRECIO] de abajo y rompela, por ejemplo:
          precio_final = self.subtotal * 0     # todos los precios quedan en 0
   3. git commit -am "feat: cambia calculo de precio"
   4. git push origin main
   5. Corré la app  ->  python practica2_inventario.py   ->  FALLA (precios en 0)

 PARTE B - Rescate con revert + versionado
   6. git log --oneline          # identificá el HASH del commit malo
   7. git revert <hash>          # crea un commit NUEVO que lo deshace
   8. (se abre el editor -> guardá el mensaje del revert)
   9. Corré la app de nuevo  ->  volvio a andar
  10. git push origin main
  11. git tag -a v1.0.0 -m "Version estable"
  12. git push origin v1.0.0
  13. Bonus: en GitHub, crea un Release desde el tag v1.0.0 con notas
--------------------------------------------------------------------------------
 revert  vs  reset   (el concepto clave)
   revert  -> crea un commit nuevo que ANULA al malo. El error queda visible en
              el historial y NADIE pierde trabajo.  -> ASÍ se hace.
   reset --hard / push --force  -> BORRAN el commit reescribiendo la historia
              compartida y le rompen el repo a todo el equipo.  -> NUNCA.
--------------------------------------------------------------------------------
 RESULTADO ESPERADO
   [x] el commit que rompia la app sigue en el historial (no se borro)
   [x] un commit de revert que deja la app andando de nuevo
   [x] historial completo e intacto: se ve el error Y su reversion
   [x] un tag v1.0.0 marcando la version estable (+ Release opcional)
================================================================================
"""

IVA = 0.21  # 21%


class Producto:
    """Representa un item del inventario."""

    def __init__(self, nombre: str, subtotal: float):
        self.nombre = nombre
        self.subtotal = subtotal

    def precio_final(self) -> float:
        """Devuelve el precio final con IVA, redondeado a 2 decimales."""
        iva = self.subtotal * IVA

        # =====================================================================
        # [LÍNEA DEL PRECIO]  (PARTE A)
        # Rompé ESTA línea a proposito (ej: * 0), commiteá y pusheá.
        # Despues la vas a rescatar con 'git revert'.
        # =====================================================================
        precio_final = self.subtotal + iva

        return round(precio_final, 2)

    def __str__(self) -> str:
        return f"{self.nombre:.<25} ${self.precio_final():>10,.2f}"


def main() -> None:
    inventario = [
        Producto("Teclado mecanico", 25000),
        Producto("Mouse inalambrico", 12000),
        Producto('Monitor 24"', 90000),
    ]

    print("=" * 40)
    print(" INVENTARIO")
    print("=" * 40)
    for producto in inventario:
        print(producto)
    print("=" * 40)

    # Chequeo simple para que se NOTE cuando la app esta rota (Parte A).
    if all(p.precio_final() == 0 for p in inventario):
        print("\n[ALERTA] Todos los precios dan 0 -> la app esta ROTA.")
        print("         Es momento de la Mision Rescate (git revert).")


if __name__ == "__main__":
    main()
