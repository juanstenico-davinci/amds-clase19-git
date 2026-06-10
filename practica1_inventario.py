"""
================================================================================
 PRÁCTICA 1 - "El Equipo Fantasma" (individual)
 Análisis y Metodología de Sistemas · Clase 16 - Git Profesional
================================================================================
 App de inventario de ejemplo. Vas a versionar ESTE archivo con Git jugando
 los DOS roles (autor y revisor) vos solo, usando ramas.

 Corré los comandos en la TERMINAL de VS Code  (Ver -> Terminal).
--------------------------------------------------------------------------------
 PARTE A - Feature + Pull Request
   1.  git checkout main && git pull
   2.  git checkout -b feature/categoria
   3.  Editá el código -> ver bloque  [PASO A3]  más abajo (agregar 'categoria')
   4.  git add .
   5.  git commit -m "feat: agrega campo categoria al producto"
   6.  git push origin feature/categoria
   7.  En GitHub: abrí el Pull Request (feature/categoria -> main) y describí el cambio
   8.  Revisor de vos mismo: dejá 1 comentario, aprobá y MERGEÁ el PR
   9.  git checkout main && git pull

 PARTE B - Provocá y resolvé un conflicto (dos ramas, MISMA línea)
   10. git checkout -b precio-version-a
         -> editá la [LÍNEA DE CONFLICTO] a:   precio_final = self.subtotal * 1.21
         -> git commit -am "fix: precio con IVA incluido"
   11. git checkout main
       git checkout -b precio-version-b
         -> editá la MISMA línea a:            precio_final = self.subtotal + iva
         -> git commit -am "fix: precio sumando IVA aparte"
   12. git checkout main
       git merge precio-version-a      # entra sin drama
       git merge precio-version-b      # >>> CONFLICTO <<<
   13. Abrí este archivo: vas a ver los marcadores  <<<<<<<  =======  >>>>>>>
       Elegí o combiná la versión correcta y BORRÁ los tres marcadores.
   14. git add . && git commit -m "fix: resuelve conflicto en calculo de precio"
--------------------------------------------------------------------------------
 RESULTADO ESPERADO
   [x] rama feature/categoria con su commit convencional
   [x] 1 Pull Request mergeado en GitHub (con al menos 1 comentario)
   [x] 1 conflicto provocado y resuelto, con su commit de cierre
   [x] main estable y con todo integrado

 EL "NO" QUE MÁS CAE
   - resolver el conflicto borrando una version sin leer
   - dejar los marcadores <<<< pegados en el codigo (rompe la app)
================================================================================
"""

IVA = 0.21  # 21%


class Producto:
    """Representa un item del inventario."""

    # ---------------------------------------------------------------------
    # [PASO A3]  FEATURE: agregar la categoria del producto.
    #   1) Sumá el parametro 'categoria' a este __init__:
    #          def __init__(self, nombre, subtotal, categoria):
    #   2) Guardalo como atributo:
    #          self.categoria = categoria
    #   3) Pasá una categoria al crear cada Producto en main()  (ej: "Perifericos")
    # ---------------------------------------------------------------------
    def __init__(self, nombre: str, subtotal: float, categoria):
        self.nombre = nombre
        self.subtotal = subtotal
        self.categoria = categoria

    def precio_final(self) -> float:
        """Devuelve el precio final con IVA, redondeado a 2 decimales."""
        iva = self.subtotal * IVA

        # =====================================================================
        # [LÍNEA DE CONFLICTO]  (PARTE B)
        # Editá ESTA línea distinto en cada rama (precio-version-a / -b)
        # para provocar el conflicto a propósito.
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


if __name__ == "__main__":
    main()
