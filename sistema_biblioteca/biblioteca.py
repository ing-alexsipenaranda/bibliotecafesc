"""
Módulo Biblioteca - Sistema de Gestión de Biblioteca
Implementación de la clase Biblioteca con gestión completa del sistema
"""

from datetime import datetime, timedelta
from libro import Libro
from usuario import Usuario


class Biblioteca:

    def __init__(self, nombre, direccion=""):

        self.__nombre = nombre
        self.__direccion = direccion
        
        # Colecciones principales
        self.__catalogo = {}  # {isbn: objeto Libro}
        self.__usuarios = {}  # {cedula: objeto Usuario}
        
        # Registro de préstamos activos
        self.__prestamos_activos = {}  # {isbn: {'usuario': obj, 'fecha': datetime}}
        
        # Estadísticas
        self.__total_prestamos_historico = 0
        self.__multas_cobradas = 0.0
        
        # Configuración
        self.__fecha_fundacion = datetime.now()
    
    # ===== PROPERTIES =====
    
    @property
    def nombre(self):
        """Getter para nombre de la biblioteca."""
        return self.__nombre
    
    @property
    def total_libros(self):
        """Property calculada: total de libros en catálogo."""
        return len(self.__catalogo)
    
    @property
    def total_usuarios(self):
        """Property calculada: total de usuarios registrados."""
        return len(self.__usuarios)
    
    @property
    def libros_disponibles(self):
        """Property calculada: cantidad de libros disponibles."""
        return sum(1 for libro in self.__catalogo.values() if libro.disponible)
    
    @property
    def libros_prestados(self):
        """Property calculada: cantidad de libros prestados."""
        return len(self.__prestamos_activos)
    
    @property
    def usuarios_activos(self):
        """Property calculada: usuarios con préstamos activos."""
        usuarios_con_prestamos = set()
        for libro_isbn in self.__prestamos_activos:
            usuario = self.__prestamos_activos[libro_isbn]['usuario']
            usuarios_con_prestamos.add(usuario)
        return len(usuarios_con_prestamos)
    
    # ===== GESTIÓN DE LIBROS =====
    
    def agregar_libro(self, isbn, titulo, autor, categoria, anio_publicacion):
        """
        Agrega un nuevo libro al catálogo.
        
        Args:
            isbn (str): Código ISBN
            titulo (str): Título del libro
            autor (str): Autor del libro
            categoria (str): Categoría
            anio_publicacion (int): Año de publicación
            
        Returns:
            Libro: Objeto Libro creado o None si falla
        """
        try:
            if isbn in self.__catalogo:
                print(f"⚠️  El libro con ISBN {isbn} ya existe en el catálogo")
                return None
            
            libro = Libro(isbn, titulo, autor, categoria, anio_publicacion)
            self.__catalogo[isbn] = libro
            print(f"✅ Libro agregado: {titulo}")
            return libro
            
        except ValueError as e:
            print(f"❌ Error al agregar libro: {e}")
            return None
    
    def buscar_libro(self, isbn):
        """
        Busca un libro por ISBN.
        
        Args:
            isbn (str): ISBN del libro
            
        Returns:
            Libro: Objeto Libro o None si no existe
        """
        return self.__catalogo.get(isbn)
    
    def buscar_libros_por_titulo(self, titulo_parcial):
        """
        Busca libros cuyo título contenga el texto especificado.
        
        Args:
            titulo_parcial (str): Texto a buscar
            
        Returns:
            list: Lista de objetos Libro que coinciden
        """
        titulo_busqueda = titulo_parcial.lower()
        return [libro for libro in self.__catalogo.values() 
                if titulo_busqueda in libro.titulo.lower()]
    
    def buscar_libros_por_autor(self, autor_parcial):
        """
        Busca libros por nombre del autor.
        
        Args:
            autor_parcial (str): Texto a buscar
            
        Returns:
            list: Lista de objetos Libro que coinciden
        """
        autor_busqueda = autor_parcial.lower()
        return [libro for libro in self.__catalogo.values() 
                if autor_busqueda in libro.autor.lower()]
    
    def buscar_libros_por_categoria(self, categoria):
        """
        Busca libros de una categoría específica.
        
        Args:
            categoria (str): Categoría a buscar
            
        Returns:
            list: Lista de objetos Libro de esa categoría
        """
        return [libro for libro in self.__catalogo.values() 
                if libro.categoria == categoria]
    
    def listar_libros_disponibles(self):
        """Retorna lista de libros disponibles para préstamo."""
        return [libro for libro in self.__catalogo.values() if libro.disponible]
    
    def eliminar_libro(self, isbn):
        """
        Elimina un libro del catálogo (solo si está disponible).
        
        Args:
            isbn (str): ISBN del libro a eliminar
            
        Returns:
            bool: True si se eliminó exitosamente
        """
        libro = self.__catalogo.get(isbn)
        if not libro:
            print(f"⚠️  Libro con ISBN {isbn} no encontrado")
            return False
        
        if not libro.disponible:
            print(f"❌ No se puede eliminar libro prestado")
            return False
        
        del self.__catalogo[isbn]
        print(f"✅ Libro eliminado: {libro.titulo}")
        return True
    
    # ===== GESTIÓN DE USUARIOS =====
    
    def registrar_usuario(self, cedula, nombre, email, telefono=""):
        """
        Registra un nuevo usuario en el sistema.
        
        Args:
            cedula (str): Número de cédula
            nombre (str): Nombre completo
            email (str): Correo electrónico
            telefono (str, optional): Teléfono
            
        Returns:
            Usuario: Objeto Usuario creado o None si falla
        """
        try:
            if cedula in self.__usuarios:
                print(f"⚠️  Usuario con cédula {cedula} ya está registrado")
                return None
            
            usuario = Usuario(cedula, nombre, email, telefono)
            self.__usuarios[cedula] = usuario
            print(f"✅ Usuario registrado: {nombre} (ID: {usuario.id_usuario})")
            return usuario
            
        except ValueError as e:
            print(f"❌ Error al registrar usuario: {e}")
            return None
    
    def buscar_usuario(self, cedula):
        """
        Busca un usuario por cédula.
        
        Args:
            cedula (str): Cédula del usuario
            
        Returns:
            Usuario: Objeto Usuario o None si no existe
        """
        return self.__usuarios.get(cedula)
    
    def buscar_usuario_por_nombre(self, nombre_parcial):
        """
        Busca usuarios cuyo nombre contenga el texto especificado.
        
        Args:
            nombre_parcial (str): Texto a buscar
            
        Returns:
            list: Lista de objetos Usuario que coinciden
        """
        nombre_busqueda = nombre_parcial.lower()
        return [usuario for usuario in self.__usuarios.values() 
                if nombre_busqueda in usuario.nombre.lower()]
    
    def listar_usuarios_activos(self):
        """Retorna lista de usuarios activos."""
        return [usuario for usuario in self.__usuarios.values() if usuario.activo]
    
    def eliminar_usuario(self, cedula):
        """
        Elimina un usuario del sistema (solo si no tiene préstamos).
        
        Args:
            cedula (str): Cédula del usuario
            
        Returns:
            bool: True si se eliminó exitosamente
        """
        usuario = self.__usuarios.get(cedula)
        if not usuario:
            print(f"⚠️  Usuario con cédula {cedula} no encontrado")
            return False
        
        if usuario.cantidad_libros_prestados > 0:
            print(f"❌ No se puede eliminar usuario con libros prestados")
            return False
        
        if usuario.multas_pendientes > 0:
            print(f"❌ No se puede eliminar usuario con multas pendientes")
            return False
        
        del self.__usuarios[cedula]
        print(f"✅ Usuario eliminado: {usuario.nombre}")
        return True
    
    # ===== GESTIÓN DE PRÉSTAMOS =====
    
    def realizar_prestamo(self, isbn, cedula):
        """
        Realiza el préstamo de un libro a un usuario.
        
        Args:
            isbn (str): ISBN del libro
            cedula (str): Cédula del usuario
            
        Returns:
            bool: True si el préstamo fue exitoso
        """
        # Validar libro
        libro = self.buscar_libro(isbn)
        if not libro:
            print(f"❌ Libro con ISBN {isbn} no encontrado")
            return False
        
        if not libro.disponible:
            print(f"❌ Libro '{libro.titulo}' no está disponible")
            return False
        
        # Validar usuario
        usuario = self.buscar_usuario(cedula)
        if not usuario:
            print(f"❌ Usuario con cédula {cedula} no encontrado")
            return False
        
        if not usuario.puede_pedir_prestamo:
            razones = []
            if not usuario.activo:
                razones.append("usuario suspendido")
            if usuario.cantidad_libros_prestados >= Usuario.LIMITE_PRESTAMOS:
                razones.append(f"límite de {Usuario.LIMITE_PRESTAMOS} libros alcanzado")
            if usuario.multas_pendientes > 0:
                razones.append(f"multas pendientes: ${usuario.multas_pendientes:.2f}")
            
            print(f"❌ No se puede realizar préstamo: {', '.join(razones)}")
            return False
        
        # Realizar préstamo
        if libro.prestar(usuario) and usuario.agregar_prestamo(libro):
            self.__prestamos_activos[isbn] = {
                'usuario': usuario,
                'fecha': datetime.now(),
                'dias_permitidos': Usuario.DIAS_PRESTAMO
            }
            self.__total_prestamos_historico += 1
            
            fecha_devolucion = datetime.now() + timedelta(days=Usuario.DIAS_PRESTAMO)
            print(f"""
✅ PRÉSTAMO EXITOSO
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📚 Libro:    {libro.titulo}
👤 Usuario:  {usuario.nombre}
📅 Fecha:    {datetime.now().strftime('%d/%m/%Y %H:%M')}
⏰ Devolver: {fecha_devolucion.strftime('%d/%m/%Y')}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
            """)
            return True
        
        return False
    
    def realizar_devolucion(self, isbn):
        """
        Realiza la devolución de un libro.
        
        Args:
            isbn (str): ISBN del libro
            
        Returns:
            bool: True si la devolución fue exitosa
        """
        # Validar que el libro esté prestado
        if isbn not in self.__prestamos_activos:
            print(f"❌ El libro con ISBN {isbn} no está prestado")
            return False
        
        libro = self.buscar_libro(isbn)
        prestamo = self.__prestamos_activos[isbn]
        usuario = prestamo['usuario']
        fecha_prestamo = prestamo['fecha']
        
        # Calcular días transcurridos
        dias_transcurridos = (datetime.now() - fecha_prestamo).days
        dias_retraso = max(0, dias_transcurridos - Usuario.DIAS_PRESTAMO)
        
        # Calcular multa si hay retraso
        multa = 0
        if dias_retraso > 0:
            multa = dias_retraso * Usuario.MULTA_POR_DIA
            usuario.agregar_multa(multa)
            self.__multas_cobradas += multa
        
        # Realizar devolución
        libro.devolver()
        usuario.quitar_prestamo(libro)
        del self.__prestamos_activos[isbn]
        
        print(f"""
✅ DEVOLUCIÓN EXITOSA
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📚 Libro:           {libro.titulo}
👤 Usuario:         {usuario.nombre}
📅 Prestado:        {fecha_prestamo.strftime('%d/%m/%Y')}
📅 Devuelto:        {datetime.now().strftime('%d/%m/%Y')}
⏱️  Días totales:    {dias_transcurridos}
{'⚠️  Días de retraso: ' + str(dias_retraso) if dias_retraso > 0 else '✅ A tiempo'}
{'💰 Multa: $' + f'{multa:.2f}' if multa > 0 else ''}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        """)
        
        return True
    
    def renovar_prestamo(self, isbn):
        """
        Renueva un préstamo por 7 días adicionales (solo si no hay retraso).
        
        Args:
            isbn (str): ISBN del libro
            
        Returns:
            bool: True si la renovación fue exitosa
        """
        if isbn not in self.__prestamos_activos:
            print(f"❌ El libro con ISBN {isbn} no está prestado")
            return False
        
        prestamo = self.__prestamos_activos[isbn]
        fecha_prestamo = prestamo['fecha']
        dias_transcurridos = (datetime.now() - fecha_prestamo).days
        
        if dias_transcurridos > Usuario.DIAS_PRESTAMO:
            print(f"❌ No se puede renovar préstamo con retraso")
            return False
        
        # Extender 7 días
        prestamo['dias_permitidos'] += 7
        nueva_fecha_limite = fecha_prestamo + timedelta(days=prestamo['dias_permitidos'])
        
        print(f"✅ Préstamo renovado hasta {nueva_fecha_limite.strftime('%d/%m/%Y')}")
        return True
    
    # ===== ESTADÍSTICAS Y REPORTES =====
    
    def generar_estadisticas(self):
        """Genera y muestra estadísticas completas de la biblioteca."""
        # Calcular estadísticas por categoría
        categorias_prestamos = {}
        for libro in self.__catalogo.values():
            cat = libro.categoria
            if cat not in categorias_prestamos:
                categorias_prestamos[cat] = {'total': 0, 'prestados': 0, 'disponibles': 0}
            
            categorias_prestamos[cat]['total'] += 1
            if libro.disponible:
                categorias_prestamos[cat]['disponibles'] += 1
            else:
                categorias_prestamos[cat]['prestados'] += 1
        
        # Encontrar categoría más popular
        categoria_popular = max(categorias_prestamos.items(), 
                               key=lambda x: x[1]['prestados'],
                               default=(None, {'prestados': 0}))
        
        # Encontrar usuario más activo
        usuario_mas_activo = max(self.__usuarios.values(), 
                                key=lambda u: u.total_libros_historico,
                                default=None)
        
        # Calcular multas totales pendientes
        multas_pendientes = sum(u.multas_pendientes for u in self.__usuarios.values())
        
        # Generar reporte
        print(f"""
{'='*70}
ESTADÍSTICAS DE BIBLIOTECA - {self.__nombre}
{'='*70}

📚 CATÁLOGO
   Total de libros:        {self.total_libros}
   Libros prestados:       {self.libros_prestados}
   Libros disponibles:     {self.libros_disponibles}

👥 USUARIOS
   Total registrados:      {self.total_usuarios}
   Usuarios activos:       {self.usuarios_activos}
   
📊 PRÉSTAMOS
   Total histórico:        {self.__total_prestamos_historico}
   Préstamos activos:      {len(self.__prestamos_activos)}

💰 MULTAS
   Multas pendientes:      ${multas_pendientes:.2f}
   Total multas cobradas:  ${self.__multas_cobradas:.2f}

📖 CATEGORÍAS
""")
        
        for categoria, datos in sorted(categorias_prestamos.items()):
            print(f"   {categoria:15} Total: {datos['total']:3} | "
                  f"Prestados: {datos['prestados']:3} | "
                  f"Disponibles: {datos['disponibles']:3}")
        
        if categoria_popular[0]:
            print(f"\n🏆 Categoría más popular: {categoria_popular[0]} "
                  f"({categoria_popular[1]['prestados']} préstamos activos)")
        
        if usuario_mas_activo:
            print(f"👑 Usuario más activo: {usuario_mas_activo.nombre} "
                  f"({usuario_mas_activo.total_libros_historico} libros históricos)")
        
        print(f"{'='*70}\n")
    
    def listar_prestamos_activos(self):
        """Lista todos los préstamos activos con información detallada."""
        if not self.__prestamos_activos:
            print("No hay préstamos activos")
            return
        
        print(f"\n{'='*90}")
        print(f"PRÉSTAMOS ACTIVOS - {self.__nombre}")
        print(f"{'='*90}")
        print(f"{'ISBN':15} {'Título':30} {'Usuario':20} {'Días':5} {'Estado':10}")
        print(f"{'-'*90}")
        
        for isbn, prestamo in self.__prestamos_activos.items():
            libro = self.__catalogo[isbn]
            usuario = prestamo['usuario']
            fecha = prestamo['fecha']
            dias = (datetime.now() - fecha).days
            dias_permitidos = prestamo['dias_permitidos']
            
            if dias <= dias_permitidos:
                estado = f"✅ {dias_permitidos - dias}d"
            else:
                estado = f"⚠️  +{dias - dias_permitidos}d"
            
            print(f"{isbn:15} {libro.titulo[:28]:30} {usuario.nombre[:18]:20} "
                  f"{dias:5} {estado:10}")
        
        print(f"{'='*90}\n")
    
    def listar_usuarios_con_multas(self):
        """Lista usuarios que tienen multas pendientes."""
        usuarios_con_multas = [u for u in self.__usuarios.values() if u.multas_pendientes > 0]
        
        if not usuarios_con_multas:
            print("No hay usuarios con multas pendientes")
            return
        
        print(f"\n{'='*70}")
        print(f"USUARIOS CON MULTAS PENDIENTES")
        print(f"{'='*70}")
        print(f"{'Cédula':12} {'Nombre':25} {'Multa':15}")
        print(f"{'-'*70}")
        
        total_multas = 0
        for usuario in sorted(usuarios_con_multas, key=lambda u: u.multas_pendientes, reverse=True):
            print(f"{usuario.cedula:12} {usuario.nombre[:23]:25} ${usuario.multas_pendientes:>12.2f}")
            total_multas += usuario.multas_pendientes
        
        print(f"{'-'*70}")
        print(f"{'TOTAL':37} ${total_multas:>12.2f}")
        print(f"{'='*70}\n")
    
    # ===== MÉTODOS ESPECIALES =====
    
    def __str__(self):
        """Representación en string de la biblioteca."""
        return f"Biblioteca '{self.__nombre}' - {self.total_libros} libros, {self.total_usuarios} usuarios"
    
    def __repr__(self):
        """Representación técnica del objeto."""
        return f"Biblioteca(nombre='{self.__nombre}', libros={self.total_libros}, usuarios={self.total_usuarios})"
