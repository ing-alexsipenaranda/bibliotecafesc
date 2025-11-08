

from biblioteca import Biblioteca
from libro import Libro
from usuario import Usuario
from datetime import datetime


def imprimir_separador(titulo=""):
    """Imprime un separador visual."""
    if titulo:
        print(f"\n{'='*80}")
        print(f"  {titulo}")
        print(f"{'='*80}\n")
    else:
        print(f"\n{'-'*80}\n")


def menu_principal():
    """Muestra el menú principal del sistema."""
    print("""
╔════════════════════════════════════════════════════════════════════╗
║          SISTEMA DE GESTIÓN DE BIBLIOTECA - FESC                   ║
║                    Programación Orientada a Objetos                ║
╚════════════════════════════════════════════════════════════════════╝

1.  📚 Agregar libro al catálogo
2.  🔍 Buscar libros
3.  📋 Listar libros disponibles
4.  ➕ Registrar usuario
5.  👤 Buscar usuario
6.  📖 Realizar préstamo
7.  📥 Realizar devolución
8.  🔄 Renovar préstamo
9.  💰 Pagar multa
10. 📊 Ver estadísticas generales
11. 📝 Ver préstamos activos
12. ⚠️  Ver usuarios con multas
13. 📚 Ver información de libro
14. 👥 Ver información de usuario
15. 🧪 Ejecutar demostración completa
0.  🚪 Salir

""")


def demo_completa():
    """Ejecuta una demostración completa del sistema."""
    imprimir_separador("DEMOSTRACIÓN COMPLETA DEL SISTEMA")
    
    # Crear biblioteca
    print("1️⃣  Creando biblioteca...")
    biblioteca = Biblioteca("Biblioteca FESC", "Campus Universitario")
    print(f"   ✅ {biblioteca}")
    
    imprimir_separador("2️⃣  AGREGANDO LIBROS AL CATÁLOGO")
    
    libros_data = [
        ("978-0134685991", "Effective Java", "Joshua Bloch", "Técnico", 2017),
        ("978-0135957059", "Clean Code", "Robert C. Martin", "Técnico", 2008),
        ("978-0596009205", "Head First Design Patterns", "Eric Freeman", "Técnico", 2004),
        ("978-0451524935", "1984", "George Orwell", "Ficción", 1949),
        ("978-0061120084", "To Kill a Mockingbird", "Harper Lee", "Ficción", 1960),
        ("978-0307387899", "Sapiens", "Yuval Noah Harari", "Historia", 2011),
        ("978-1501124020", "Leonardo da Vinci", "Walter Isaacson", "Historia", 2017),
        ("978-0375758256", "A Brief History of Time", "Stephen Hawking", "Ciencia", 1988),
        ("978-0385537858", "The Gene", "Siddhartha Mukherjee", "Ciencia", 2016),
        ("978-0714867366", "The Art Book", "Phaidon Press", "Arte", 2020),
    ]
    
    for isbn, titulo, autor, categoria, anio in libros_data:
        biblioteca.agregar_libro(isbn, titulo, autor, categoria, anio)
    
    imprimir_separador("3️⃣  REGISTRANDO USUARIOS")
    
    usuarios_data = [
        ("1234567890", "Juan Pérez", "juan.perez@fesc.edu.co", "3001234567"),
        ("0987654321", "María García", "maria.garcia@fesc.edu.co", "3009876543"),
        ("1122334455", "Carlos López", "carlos.lopez@fesc.edu.co", "3112233445"),
        ("5544332211", "Ana Martínez", "ana.martinez@fesc.edu.co", "3155443322"),
        ("6677889900", "Pedro Rodríguez", "pedro.rodriguez@fesc.edu.co", "3166778899"),
    ]
    
    for cedula, nombre, email, telefono in usuarios_data:
        biblioteca.registrar_usuario(cedula, nombre, email, telefono)
    
    imprimir_separador("4️⃣  REALIZANDO PRÉSTAMOS")
    
    # Juan pide 3 libros
    print("\n📚 Juan Pérez solicita 3 libros:")
    biblioteca.realizar_prestamo("978-0134685991", "1234567890")
    biblioteca.realizar_prestamo("978-0135957059", "1234567890")
    biblioteca.realizar_prestamo("978-0596009205", "1234567890")
    
    # María pide 1 libro
    print("\n📚 María García solicita 1 libro:")
    biblioteca.realizar_prestamo("978-0451524935", "0987654321")
    
    # Carlos pide 2 libros
    print("\n📚 Carlos López solicita 2 libros:")
    biblioteca.realizar_prestamo("978-0375758256", "1122334455")
    biblioteca.realizar_prestamo("978-0307387899", "1122334455")
    
    # Ana pide 1 libro
    print("\n📚 Ana Martínez solicita 1 libro:")
    biblioteca.realizar_prestamo("978-0714867366", "5544332211")
    
    imprimir_separador("5️⃣  INTENTOS DE PRÉSTAMO CON VALIDACIONES")
    
    # Juan intenta pedir un 4to libro (límite alcanzado)
    print("\n⚠️  Juan intenta pedir un 4to libro (límite: 3):")
    biblioteca.realizar_prestamo("978-1501124020", "1234567890")
    
    # Intento de préstamo de libro ya prestado
    print("\n⚠️  Pedro intenta pedir un libro ya prestado:")
    biblioteca.realizar_prestamo("978-0134685991", "6677889900")
    
    imprimir_separador("6️⃣  LISTANDO PRÉSTAMOS ACTIVOS")
    biblioteca.listar_prestamos_activos()
    
    imprimir_separador("7️⃣  REALIZANDO DEVOLUCIONES")
    
    # María devuelve su libro
    print("\n📥 María devuelve '1984':")
    biblioteca.realizar_devolucion("978-0451524935")
    
    # Juan devuelve un libro
    print("\n📥 Juan devuelve 'Effective Java':")
    biblioteca.realizar_devolucion("978-0134685991")
    
    imprimir_separador("8️⃣  BÚSQUEDAS EN EL CATÁLOGO")
    
    # Buscar por título
    print("\n🔍 Buscar libros con 'Design' en el título:")
    resultados = biblioteca.buscar_libros_por_titulo("Design")
    for libro in resultados:
        print(f"   • {libro}")
    
    # Buscar por autor
    print("\n🔍 Buscar libros de 'Isaacson':")
    resultados = biblioteca.buscar_libros_por_autor("Isaacson")
    for libro in resultados:
        print(f"   • {libro}")
    
    # Buscar por categoría
    print("\n🔍 Buscar libros de categoría 'Técnico':")
    resultados = biblioteca.buscar_libros_por_categoria("Técnico")
    for libro in resultados:
        print(f"   • {libro}")
    
    imprimir_separador("9️⃣  RENOVACIÓN DE PRÉSTAMO")
    
    print("\n🔄 Carlos renueva el préstamo de 'A Brief History of Time':")
    biblioteca.renovar_prestamo("978-0375758256")
    
    imprimir_separador("🔟  INFORMACIÓN DETALLADA")
    
    # Información de un libro
    libro = biblioteca.buscar_libro("978-0135957059")
    if libro:
        print(libro.info_completa())
    
    # Información de un usuario
    usuario = biblioteca.buscar_usuario("1234567890")
    if usuario:
        print(usuario.info_completa())
        usuario.mostrar_historial()
    
    imprimir_separador("1️⃣1️⃣  DEMOSTRACIÓN DE SOBRECARGA DE OPERADORES")
    
    # Comparación de libros
    libro1 = biblioteca.buscar_libro("978-0134685991")
    libro2 = biblioteca.buscar_libro("978-0135957059")
    libro3 = biblioteca.buscar_libro("978-0134685991")
    
    print(f"\n📚 Libro 1: {libro1.titulo}")
    print(f"📚 Libro 2: {libro2.titulo}")
    print(f"📚 Libro 3: {libro3.titulo}")
    
    print(f"\n🔍 libro1 == libro2: {libro1 == libro2}")
    print(f"🔍 libro1 == libro3: {libro1 == libro3}")
    print(f"🔍 libro1 < libro2 (alfabético): {libro1 < libro2}")
    
    # Comparación de usuarios
    user1 = biblioteca.buscar_usuario("1234567890")
    user2 = biblioteca.buscar_usuario("0987654321")
    
    print(f"\n👤 Usuario 1: {user1.nombre}")
    print(f"👤 Usuario 2: {user2.nombre}")
    print(f"🔍 user1 < user2 (alfabético): {user1 < user2}")
    
    imprimir_separador("1️⃣2️⃣  SIMULACIÓN DE MULTAS")
    
    print("\n💰 Simulando devolución con retraso...")
    print("   (En el sistema real, esto se calcularía por días transcurridos)")
    
    # Agregar multa manualmente para demostración
    usuario_multa = biblioteca.buscar_usuario("1122334455")
    usuario_multa.agregar_multa(2500)
    print(f"   ⚠️  {usuario_multa.nombre} tiene multa de ${usuario_multa.multas_pendientes:.2f}")
    
    print("\n📋 Listando usuarios con multas:")
    biblioteca.listar_usuarios_con_multas()
    
    print("\n💵 Carlos paga su multa:")
    usuario_multa.pagar_multa(2500)
    
    imprimir_separador("1️⃣3️⃣  ESTADÍSTICAS FINALES DEL SISTEMA")
    biblioteca.generar_estadisticas()
    
    imprimir_separador("1️⃣4️⃣  DEMOSTRACIÓN DE PROPERTIES CALCULADAS")
    
    print("\n🔢 Properties calculadas de la Biblioteca:")
    print(f"   • Total de libros: {biblioteca.total_libros}")
    print(f"   • Libros disponibles: {biblioteca.libros_disponibles}")
    print(f"   • Libros prestados: {biblioteca.libros_prestados}")
    print(f"   • Total de usuarios: {biblioteca.total_usuarios}")
    print(f"   • Usuarios activos: {biblioteca.usuarios_activos}")
    
    libro_demo = biblioteca.buscar_libro("978-0451524935")
    print(f"\n📖 Properties calculadas del libro '1984':")
    print(f"   • Antigüedad: {libro_demo.antiguedad} años")
    print(f"   • Veces prestado: {libro_demo.veces_prestado}")
    print(f"   • Disponible: {libro_demo.disponible}")
    
    usuario_demo = biblioteca.buscar_usuario("1234567890")
    print(f"\n👤 Properties calculadas de Juan Pérez:")
    print(f"   • Libros prestados actualmente: {usuario_demo.cantidad_libros_prestados}")
    print(f"   • Total histórico de préstamos: {usuario_demo.total_libros_historico}")
    print(f"   • Puede pedir préstamo: {usuario_demo.puede_pedir_prestamo}")
    print(f"   • Multas pendientes: ${usuario_demo.multas_pendientes:.2f}")
    
    imprimir_separador("✅ DEMOSTRACIÓN COMPLETADA EXITOSAMENTE")
    
    return biblioteca


def modo_interactivo():
    """Modo interactivo del sistema."""
    biblioteca = Biblioteca("Biblioteca FESC", "Campus Universitario")
    
    print("""
╔════════════════════════════════════════════════════════════════════╗
║              BIENVENIDO AL SISTEMA DE BIBLIOTECA FESC              ║
╚════════════════════════════════════════════════════════════════════╝
""")
    
    while True:
        menu_principal()
        opcion = input("Seleccione una opción: ").strip()
        
        if opcion == "0":
            print("\n✅ Gracias por usar el sistema. ¡Hasta pronto!\n")
            break
        
        elif opcion == "1":
            imprimir_separador("AGREGAR LIBRO")
            isbn = input("ISBN: ").strip()
            titulo = input("Título: ").strip()
            autor = input("Autor: ").strip()
            print(f"Categorías disponibles: {', '.join(Libro.categorias_validas)}")
            categoria = input("Categoría: ").strip()
            anio = input("Año de publicación: ").strip()
            try:
                biblioteca.agregar_libro(isbn, titulo, autor, categoria, int(anio))
            except ValueError as e:
                print(f"❌ Error: {e}")
        
        elif opcion == "2":
            imprimir_separador("BUSCAR LIBROS")
            print("1. Por título")
            print("2. Por autor")
            print("3. Por categoría")
            print("4. Por ISBN")
            sub_opcion = input("Seleccione tipo de búsqueda: ").strip()
            
            if sub_opcion == "1":
                texto = input("Título (parcial): ").strip()
                resultados = biblioteca.buscar_libros_por_titulo(texto)
            elif sub_opcion == "2":
                texto = input("Autor (parcial): ").strip()
                resultados = biblioteca.buscar_libros_por_autor(texto)
            elif sub_opcion == "3":
                texto = input("Categoría: ").strip()
                resultados = biblioteca.buscar_libros_por_categoria(texto)
            elif sub_opcion == "4":
                isbn = input("ISBN: ").strip()
                libro = biblioteca.buscar_libro(isbn)
                resultados = [libro] if libro else []
            else:
                resultados = []
            
            if resultados:
                print(f"\n✅ Se encontraron {len(resultados)} resultado(s):")
                for libro in resultados:
                    print(f"   {libro}")
            else:
                print("❌ No se encontraron resultados")
        
        elif opcion == "3":
            imprimir_separador("LIBROS DISPONIBLES")
            disponibles = biblioteca.listar_libros_disponibles()
            if disponibles:
                for libro in sorted(disponibles):
                    print(f"   {libro}")
            else:
                print("No hay libros disponibles")
        
        elif opcion == "4":
            imprimir_separador("REGISTRAR USUARIO")
            cedula = input("Cédula: ").strip()
            nombre = input("Nombre completo: ").strip()
            email = input("Email: ").strip()
            telefono = input("Teléfono (opcional): ").strip()
            biblioteca.registrar_usuario(cedula, nombre, email, telefono)
        
        elif opcion == "5":
            imprimir_separador("BUSCAR USUARIO")
            print("1. Por cédula")
            print("2. Por nombre")
            sub_opcion = input("Seleccione tipo de búsqueda: ").strip()
            
            if sub_opcion == "1":
                cedula = input("Cédula: ").strip()
                usuario = biblioteca.buscar_usuario(cedula)
                resultados = [usuario] if usuario else []
            elif sub_opcion == "2":
                nombre = input("Nombre (parcial): ").strip()
                resultados = biblioteca.buscar_usuario_por_nombre(nombre)
            else:
                resultados = []
            
            if resultados:
                print(f"\n✅ Se encontraron {len(resultados)} resultado(s):")
                for usuario in resultados:
                    print(f"   {usuario}")
            else:
                print("❌ No se encontraron resultados")
        
        elif opcion == "6":
            imprimir_separador("REALIZAR PRÉSTAMO")
            isbn = input("ISBN del libro: ").strip()
            cedula = input("Cédula del usuario: ").strip()
            biblioteca.realizar_prestamo(isbn, cedula)
        
        elif opcion == "7":
            imprimir_separador("REALIZAR DEVOLUCIÓN")
            isbn = input("ISBN del libro: ").strip()
            biblioteca.realizar_devolucion(isbn)
        
        elif opcion == "8":
            imprimir_separador("RENOVAR PRÉSTAMO")
            isbn = input("ISBN del libro: ").strip()
            biblioteca.renovar_prestamo(isbn)
        
        elif opcion == "9":
            imprimir_separador("PAGAR MULTA")
            cedula = input("Cédula del usuario: ").strip()
            usuario = biblioteca.buscar_usuario(cedula)
            if usuario:
                print(f"Multa pendiente: ${usuario.multas_pendientes:.2f}")
                if usuario.multas_pendientes > 0:
                    monto = input("Monto a pagar: ").strip()
                    try:
                        usuario.pagar_multa(float(monto))
                    except ValueError as e:
                        print(f"❌ Error: {e}")
                else:
                    print("✅ No tiene multas pendientes")
            else:
                print("❌ Usuario no encontrado")
        
        elif opcion == "10":
            imprimir_separador("ESTADÍSTICAS GENERALES")
            biblioteca.generar_estadisticas()
        
        elif opcion == "11":
            imprimir_separador("PRÉSTAMOS ACTIVOS")
            biblioteca.listar_prestamos_activos()
        
        elif opcion == "12":
            imprimir_separador("USUARIOS CON MULTAS")
            biblioteca.listar_usuarios_con_multas()
        
        elif opcion == "13":
            imprimir_separador("INFORMACIÓN DE LIBRO")
            isbn = input("ISBN: ").strip()
            libro = biblioteca.buscar_libro(isbn)
            if libro:
                print(libro.info_completa())
            else:
                print("❌ Libro no encontrado")
        
        elif opcion == "14":
            imprimir_separador("INFORMACIÓN DE USUARIO")
            cedula = input("Cédula: ").strip()
            usuario = biblioteca.buscar_usuario(cedula)
            if usuario:
                print(usuario.info_completa())
                ver_historial = input("\n¿Ver historial de préstamos? (s/n): ").strip().lower()
                if ver_historial == 's':
                    usuario.mostrar_historial()
            else:
                print("❌ Usuario no encontrado")
        
        elif opcion == "15":
            demo_completa()
        
        else:
            print("❌ Opción no válida")
        
        input("\nPresione Enter para continuar...")


if __name__ == "__main__":
    print("""
╔════════════════════════════════════════════════════════════════════╗
║                SISTEMA DE GESTIÓN DE BIBLIOTECA                    ║
║                    Universidad FESC - 2025                         ║
║                                                                    ║
║              Taller Práctico - POO en Python                       ║
╚════════════════════════════════════════════════════════════════════╝

Seleccione el modo de ejecución:

1. 🎮 Modo Interactivo (menú completo)
2. 🧪 Demostración Automática (ejecuta todos los casos de prueba)
0. 🚪 Salir

""")
    
    modo = input("Opción: ").strip()
    
    if modo == "1":
        modo_interactivo()
    elif modo == "2":
        demo_completa()
    elif modo == "0":
        print("\n✅ Hasta pronto!\n")
    else:
        print("❌ Opción no válida")
