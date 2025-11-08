
from biblioteca import Biblioteca
from libro import Libro
from usuario import Usuario


def ejemplo_validaciones():
    print("=" * 80)
    print("EJEMPLO 1: VALIDACIONES")
    print("=" * 80)
    
    print("\n1. Validación de ISBN:")
    try:
        libro = Libro("123", "Título", "Autor", "Ficción", 2020)
    except ValueError as e:
        print(f"   ✅ Error capturado: {e}")
    
    print("\n2. Validación de categoría:")
    try:
        libro = Libro("1234567890", "Título", "Autor", "NoExiste", 2020)
    except ValueError as e:
        print(f"   ✅ Error capturado: {e}")
    
    print("\n3. Validación de año:")
    try:
        libro = Libro("1234567890", "Título", "Autor", "Ficción", 3000)
    except ValueError as e:
        print(f"   ✅ Error capturado: {e}")
    
    print("\n4. Validación de email de usuario:")
    try:
        usuario = Usuario("123456", "Juan Pérez", "email-invalido", "300123")
    except ValueError as e:
        print(f"   ✅ Error capturado: {e}")
    
    print("\n5. Validación de ISBN único:")
    biblioteca = Biblioteca("Test")
    biblioteca.agregar_libro("978-1234567890", "Libro 1", "Autor", "Ficción", 2020)
    print("   Intentando agregar libro con ISBN duplicado:")
    biblioteca.agregar_libro("978-1234567890", "Libro 2", "Otro", "Historia", 2021)


def ejemplo_properties():
    """Demuestra el uso de properties."""
    print("\n\n" + "=" * 80)
    print("EJEMPLO 2: PROPERTIES Y ENCAPSULAMIENTO")
    print("=" * 80)
    
    # Crear libro
    libro = Libro("978-9999999999", "Python Avanzado", "John Doe", "Técnico", 2015)
    
    print("\n1. Properties de solo lectura:")
    print(f"   • ISBN: {libro.isbn}")
    print(f"   • Antigüedad: {libro.antiguedad} años (calculada automáticamente)")
    print(f"   • Veces prestado: {libro.veces_prestado}")
    
    print("\n2. Intentando modificar atributo privado directamente:")
    try:
        libro.__saldo = 100  # No afecta el atributo privado real
        print("   ⚠️  Python permite crear nuevo atributo, pero NO modifica el privado")
    except:
        print("   ✅ Acceso denegado")
    
    print("\n3. Usando setter con validación:")
    print(f"   Año actual: {libro.anio_publicacion}")
    try:
        libro.anio_publicacion = 3000  # Inválido
    except ValueError as e:
        print(f"   ✅ Validación funcionó: {e}")
    
    # Crear usuario
    usuario = Usuario("999888777", "Ana López", "ana@email.com")
    
    print("\n4. Property calculada 'puede_pedir_prestamo':")
    print(f"   • Estado: {usuario.puede_pedir_prestamo}")
    print(f"   • Libros prestados: {usuario.cantidad_libros_prestados}/{Usuario.LIMITE_PRESTAMOS}")
    print(f"   • Multas: ${usuario.multas_pendientes}")


def ejemplo_sobrecarga_operadores():
    """Demuestra la sobrecarga de operadores."""
    print("\n\n" + "=" * 80)
    print("EJEMPLO 3: SOBRECARGA DE OPERADORES")
    print("=" * 80)
    
    # Crear libros
    libro1 = Libro("978-AAAA111111", "Aprendiendo Python", "John Doe", "Técnico", 2020)
    libro2 = Libro("978-BBBB222222", "Python Avanzado", "Jane Smith", "Técnico", 2021)
    
    print("\n1. Operador == (compara por ISBN):")
    print(f"   libro1 == libro2: {libro1 == libro2}")
    print(f"   libro1 == libro1: {libro1 == libro1}")
    
    print("\n2. Operador < (compara por título alfabéticamente):")
    print(f"   '{libro1.titulo}' < '{libro2.titulo}': {libro1 < libro2}")
    
    print("\n3. Operadores de comparación encadenados:")
    libros = [libro2, libro1]
    libros_ordenados = sorted(libros)
    print(f"   Libros ordenados alfabéticamente:")
    for libro in libros_ordenados:
        print(f"      • {libro.titulo}")
    
    print("\n4. Método __str__ (representación amigable):")
    print(f"   {libro1}")
    
    print("\n5. Método __repr__ (representación técnica):")
    print(f"   {repr(libro1)}")
    
    print("\n6. Uso en sets (requiere __hash__ y __eq__):")
    libros_set = {libro1, libro2}
    print(f"   Set de libros únicos: {len(libros_set)} libros")


def ejemplo_gestion_completa():
    """Ejemplo completo de gestión de biblioteca."""
    print("\n\n" + "=" * 80)
    print("EJEMPLO 4: FLUJO COMPLETO DE GESTIÓN")
    print("=" * 80)
    
    biblioteca = Biblioteca("Biblioteca Central")
    
    # Agregar libros
    print("\n1. AGREGAR LIBROS:")
    biblioteca.agregar_libro("978-PRIN567890", "El Principito", "Antoine de Saint-Exupéry", "Ficción", 1943)
    biblioteca.agregar_libro("978-QUIJ654321", "Don Quijote", "Miguel de Cervantes", "Ficción", 1605)
    biblioteca.agregar_libro("978-CIEN334455", "Cien Años de Soledad", "Gabriel García Márquez", "Ficción", 1967)
    
    # Registrar usuarios
    print("\n2. REGISTRAR USUARIOS:")
    biblioteca.registrar_usuario("1001", "Carlos Ruiz", "carlos@email.com", "300111")
    biblioteca.registrar_usuario("1002", "Laura Gómez", "laura@email.com", "300222")
    
    # Préstamos
    print("\n3. REALIZAR PRÉSTAMOS:")
    biblioteca.realizar_prestamo("978-PRIN567890", "1001")
    biblioteca.realizar_prestamo("978-QUIJ654321", "1002")
    
    # Buscar libros
    print("\n4. BUSCAR LIBROS POR AUTOR:")
    resultados = biblioteca.buscar_libros_por_autor("García")
    for libro in resultados:
        print(f"   {libro}")
    
    # Ver préstamos activos
    print("\n5. PRÉSTAMOS ACTIVOS:")
    biblioteca.listar_prestamos_activos()
    
    # Devolución
    print("\n6. DEVOLUCIÓN:")
    biblioteca.realizar_devolucion("978-PRIN567890")
    
    # Estadísticas
    print("\n7. ESTADÍSTICAS:")
    biblioteca.generar_estadisticas()


def ejemplo_casos_borde():
    """Demuestra manejo de casos especiales."""
    print("\n\n" + "=" * 80)
    print("EJEMPLO 5: CASOS BORDE Y MANEJO DE ERRORES")
    print("=" * 80)
    
    biblioteca = Biblioteca("Test")
    biblioteca.agregar_libro("978-TEST111111", "Libro Test", "Autor", "Ficción", 2020)
    biblioteca.registrar_usuario("1001", "Usuario Test", "test@email.com")
    
    print("\n1. Intentar préstamo de libro inexistente:")
    biblioteca.realizar_prestamo("978-9999999999", "1001")
    
    print("\n2. Intentar préstamo a usuario inexistente:")
    biblioteca.realizar_prestamo("978-TEST111111", "9999")
    
    print("\n3. Intentar devolución de libro no prestado:")
    biblioteca.realizar_devolucion("978-TEST111111")
    
    print("\n4. Préstamo exitoso:")
    biblioteca.realizar_prestamo("978-TEST111111", "1001")
    
    print("\n5. Intentar prestar libro ya prestado:")
    biblioteca.realizar_prestamo("978-TEST111111", "1001")
    
    print("\n6. Usuario alcanza límite de libros:")
    usuario = biblioteca.buscar_usuario("1001")
    for i in range(3):
        isbn = f"978-222222222{i}"
        biblioteca.agregar_libro(isbn, f"Libro {i}", "Autor", "Técnico", 2020)
        biblioteca.realizar_prestamo(isbn, "1001")
    
    print("\n7. Buscar en catálogo vacío de categoría:")
    resultados = biblioteca.buscar_libros_por_categoria("Arte")
    if not resultados:
        print("   ✅ No hay libros de esa categoría")


def ejemplo_herramientas_busqueda():
    """Demuestra las diferentes herramientas de búsqueda."""
    print("\n\n" + "=" * 80)
    print("EJEMPLO 6: HERRAMIENTAS DE BÚSQUEDA AVANZADA")
    print("=" * 80)
    
    biblioteca = Biblioteca("Biblioteca Universitaria")
    
    # Agregar varios libros
    libros = [
        ("978-01", "Python para Principiantes", "John Smith", "Técnico", 2019),
        ("978-02", "Python Avanzado", "John Smith", "Técnico", 2020),
        ("978-03", "Java Básico", "Jane Doe", "Técnico", 2018),
        ("978-04", "El Arte de la Programación", "Donald Knuth", "Técnico", 1968),
        ("978-05", "Historia de la Computación", "Martin Campbell", "Historia", 2015),
        ("978-06", "1984", "George Orwell", "Ficción", 1949),
    ]
    
    for isbn, titulo, autor, cat, anio in libros:
        biblioteca.agregar_libro(isbn, titulo, autor, cat, anio)
    
    print("\n1. Búsqueda por título parcial 'Python':")
    resultados = biblioteca.buscar_libros_por_titulo("Python")
    for libro in resultados:
        print(f"   • {libro.titulo} - {libro.autor}")
    
    print("\n2. Búsqueda por autor 'John Smith':")
    resultados = biblioteca.buscar_libros_por_autor("John Smith")
    for libro in resultados:
        print(f"   • {libro.titulo} ({libro.anio_publicacion})")
    
    print("\n3. Búsqueda por categoría 'Técnico':")
    resultados = biblioteca.buscar_libros_por_categoria("Técnico")
    print(f"   Encontrados {len(resultados)} libros técnicos")
    
    print("\n4. Listar solo libros disponibles:")
    # Prestar algunos libros
    biblioteca.registrar_usuario("1001", "Test", "test@email.com")
    biblioteca.realizar_prestamo("978-01", "1001")
    biblioteca.realizar_prestamo("978-06", "1001")
    
    disponibles = biblioteca.listar_libros_disponibles()
    print(f"   {len(disponibles)} libros disponibles para préstamo")
    for libro in disponibles:
        print(f"   • {libro.titulo}")


if __name__ == "__main__":
    print("""
╔════════════════════════════════════════════════════════════════════╗
║           EJEMPLOS DE USO - SISTEMA DE BIBLIOTECA                  ║
║                  POO en Python - FESC 2025                         ║
╚════════════════════════════════════════════════════════════════════╝
""")
    
    # Ejecutar todos los ejemplos
    ejemplo_validaciones()
    ejemplo_properties()
    ejemplo_sobrecarga_operadores()
    ejemplo_gestion_completa()
    ejemplo_casos_borde()
    ejemplo_herramientas_busqueda()
    
    print("\n\n" + "=" * 80)
    print("✅ TODOS LOS EJEMPLOS COMPLETADOS")
    print("=" * 80)
    print("""
CONCEPTOS DEMOSTRADOS:
✓ Encapsulamiento (atributos privados con __)
✓ Properties (@property, @setter)
✓ Validaciones en setters
✓ Properties calculadas (solo lectura)
✓ Sobrecarga de operadores (__eq__, __lt__, __str__, etc.)
✓ Atributos de clase (variables compartidas)
✓ Manejo de excepciones
✓ Colecciones (diccionarios, sets, listas)
✓ Métodos especiales de Python
✓ Búsquedas y filtros avanzados
""")
