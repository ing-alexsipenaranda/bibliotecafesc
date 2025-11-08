"""
Módulo Libro - Sistema de Gestión de Biblioteca
Implementación de la clase Libro con encapsulamiento y validaciones
"""

from datetime import datetime


class Libro:
    """Representa un libro en el sistema de biblioteca."""
    
    # Atributos de clase
    _isbn_registrados = set()
    categorias_validas = {"Ficción", "Técnico", "Historia", "Ciencia", "Arte"}
    
    def __init__(self, isbn, titulo, autor, categoria, anio_publicacion):
        """
        Constructor de la clase Libro.
        
        Args:
            isbn (str): Código ISBN único del libro
            titulo (str): Título del libro
            autor (str): Nombre del autor
            categoria (str): Categoría del libro
            anio_publicacion (int): Año de publicación
        """
        # Validar y asignar atributos usando setters
        self.isbn = isbn
        self.titulo = titulo
        self.autor = autor
        self.categoria = categoria
        self.anio_publicacion = anio_publicacion
        
        # Atributos privados de estado
        self.__disponible = True
        self.__veces_prestado = 0
        self.__usuario_actual = None
        self.__fecha_prestamo = None
    
    # ===== PROPERTIES Y VALIDACIONES =====
    
    @property
    def isbn(self):
        """Getter para ISBN."""
        return self.__isbn
    
    @isbn.setter
    def isbn(self, valor):
        """Setter con validación de ISBN único."""
        if not valor or len(valor) < 10:
            raise ValueError("ISBN debe tener al menos 10 caracteres")
        if valor in Libro._isbn_registrados and not hasattr(self, '_Libro__isbn'):
            raise ValueError(f"ISBN {valor} ya está registrado")
        
        # Si es una actualización, remover el ISBN anterior
        if hasattr(self, '_Libro__isbn'):
            Libro._isbn_registrados.discard(self.__isbn)
        
        self.__isbn = valor.strip()
        Libro._isbn_registrados.add(self.__isbn)
    
    @property
    def titulo(self):
        """Getter para título."""
        return self.__titulo
    
    @titulo.setter
    def titulo(self, valor):
        """Setter con validación de título."""
        if not valor or len(valor) < 2:
            raise ValueError("Título debe tener al menos 2 caracteres")
        self.__titulo = valor.strip().title()
    
    @property
    def autor(self):
        """Getter para autor."""
        return self.__autor
    
    @autor.setter
    def autor(self, valor):
        """Setter con validación de autor."""
        if not valor or len(valor) < 2:
            raise ValueError("Nombre del autor debe tener al menos 2 caracteres")
        self.__autor = valor.strip().title()
    
    @property
    def categoria(self):
        """Getter para categoría."""
        return self.__categoria
    
    @categoria.setter
    def categoria(self, valor):
        """Setter con validación de categoría."""
        if valor not in Libro.categorias_validas:
            raise ValueError(f"Categoría debe ser una de: {Libro.categorias_validas}")
        self.__categoria = valor
    
    @property
    def anio_publicacion(self):
        """Getter para año de publicación."""
        return self.__anio_publicacion
    
    @anio_publicacion.setter
    def anio_publicacion(self, valor):
        """Setter con validación de año."""
        anio_actual = datetime.now().year
        if valor < 1000 or valor > anio_actual:
            raise ValueError(f"Año de publicación debe estar entre 1000 y {anio_actual}")
        self.__anio_publicacion = int(valor)
    
    @property
    def disponible(self):
        """Getter para disponibilidad."""
        return self.__disponible
    
    @property
    def veces_prestado(self):
        """Getter para cantidad de veces prestado."""
        return self.__veces_prestado
    
    @property
    def usuario_actual(self):
        """Getter para usuario que tiene el libro."""
        return self.__usuario_actual
    
    @property
    def antiguedad(self):
        """Property calculada: años desde publicación."""
        return datetime.now().year - self.__anio_publicacion
    
    # ===== MÉTODOS DE GESTIÓN =====
    
    def prestar(self, usuario):
        """
        Registra el préstamo del libro a un usuario.
        
        Args:
            usuario: Objeto Usuario que solicita el libro
            
        Returns:
            bool: True si el préstamo fue exitoso
        """
        if not self.__disponible:
            print(f"❌ El libro '{self.titulo}' no está disponible")
            return False
        
        self.__disponible = False
        self.__usuario_actual = usuario
        self.__veces_prestado += 1
        self.__fecha_prestamo = datetime.now()
        return True
    
    def devolver(self):
        """
        Registra la devolución del libro.
        
        Returns:
            datetime: Fecha del préstamo (para calcular multas)
        """
        fecha_prestamo = self.__fecha_prestamo
        self.__disponible = True
        self.__usuario_actual = None
        self.__fecha_prestamo = None
        return fecha_prestamo
    
    # ===== SOBRECARGA DE OPERADORES =====
    
    def __eq__(self, otro):
        """Sobrecarga == para comparar por ISBN."""
        if not isinstance(otro, Libro):
            return False
        return self.__isbn == otro.__isbn
    
    def __lt__(self, otro):
        """Sobrecarga < para comparar por título (orden alfabético)."""
        if not isinstance(otro, Libro):
            return NotImplemented
        return self.__titulo < otro.__titulo
    
    def __le__(self, otro):
        """Sobrecarga <= para comparar por título."""
        if not isinstance(otro, Libro):
            return NotImplemented
        return self.__titulo <= otro.__titulo
    
    def __gt__(self, otro):
        """Sobrecarga > para comparar por título."""
        if not isinstance(otro, Libro):
            return NotImplemented
        return self.__titulo > otro.__titulo
    
    def __ge__(self, otro):
        """Sobrecarga >= para comparar por título."""
        if not isinstance(otro, Libro):
            return NotImplemented
        return self.__titulo >= otro.__titulo
    
    def __hash__(self):
        """Hash basado en ISBN para usar en sets y diccionarios."""
        return hash(self.__isbn)
    
    def __str__(self):
        """Representación en string del libro."""
        estado = "📗 Disponible" if self.__disponible else "📕 Prestado"
        return f"[{self.__isbn}] {self.__titulo} - {self.__autor} ({self.__anio_publicacion}) - {estado}"
    
    def __repr__(self):
        """Representación técnica del objeto."""
        return f"Libro(isbn='{self.__isbn}', titulo='{self.__titulo}', autor='{self.__autor}')"
    
    # ===== MÉTODOS ESPECIALES =====
    
    def info_completa(self):
        """Retorna información detallada del libro."""
        info = f"""
{'='*50}
INFORMACIÓN DEL LIBRO
{'='*50}
ISBN:           {self.__isbn}
Título:         {self.__titulo}
Autor:          {self.__autor}
Categoría:      {self.__categoria}
Año:            {self.__anio_publicacion}
Antigüedad:     {self.antiguedad} años
Estado:         {'Disponible' if self.__disponible else 'Prestado'}
Veces prestado: {self.__veces_prestado}
"""
        if not self.__disponible:
            info += f"Prestado a:     {self.__usuario_actual}\n"
            info += f"Desde:          {self.__fecha_prestamo.strftime('%d/%m/%Y %H:%M')}\n"
        
        info += "="*50
        return info
