"""
Módulo Usuario - Sistema de Gestión de Biblioteca
Implementación de la clase Usuario con historial y gestión de multas
"""

from datetime import datetime


class Usuario:
    """Representa un usuario del sistema de biblioteca."""
    
    # Atributos de clase
    _id_siguiente = 1000
    _cedulas_registradas = set()
    
    # Constantes de configuración
    LIMITE_PRESTAMOS = 3
    MULTA_POR_DIA = 500  # Pesos por día de retraso
    DIAS_PRESTAMO = 14  # Días permitidos para préstamo
    
    def __init__(self, cedula, nombre, email, telefono=""):
        """
        Constructor de la clase Usuario.
        
        Args:
            cedula (str): Número de cédula único
            nombre (str): Nombre completo del usuario
            email (str): Correo electrónico
            telefono (str, optional): Número de teléfono
        """
        # Generar ID único automáticamente
        self.__id = Usuario._id_siguiente
        Usuario._id_siguiente += 1
        
        # Validar y asignar atributos usando setters
        self.cedula = cedula
        self.nombre = nombre
        self.email = email
        self.telefono = telefono
        
        # Atributos privados de gestión
        self.__libros_prestados = []  # Lista de objetos Libro
        self.__historial_completo = []  # Historial de todos los préstamos
        self.__multas_pendientes = 0.0
        self.__activo = True
        self.__fecha_registro = datetime.now()
    
    # ===== PROPERTIES Y VALIDACIONES =====
    
    @property
    def id_usuario(self):
        """Getter para ID (solo lectura)."""
        return self.__id
    
    @property
    def cedula(self):
        """Getter para cédula."""
        return self.__cedula
    
    @cedula.setter
    def cedula(self, valor):
        """Setter con validación de cédula única."""
        if not valor or len(valor) < 6:
            raise ValueError("Cédula debe tener al menos 6 caracteres")
        
        # Verificar que sea única (excepto en actualizaciones del mismo objeto)
        if valor in Usuario._cedulas_registradas and not hasattr(self, '_Usuario__cedula'):
            raise ValueError(f"Cédula {valor} ya está registrada")
        
        # Si es actualización, remover cédula anterior
        if hasattr(self, '_Usuario__cedula'):
            Usuario._cedulas_registradas.discard(self.__cedula)
        
        self.__cedula = valor.strip()
        Usuario._cedulas_registradas.add(self.__cedula)
    
    @property
    def nombre(self):
        """Getter para nombre."""
        return self.__nombre
    
    @nombre.setter
    def nombre(self, valor):
        """Setter con validación de nombre."""
        if not valor or len(valor) < 3:
            raise ValueError("Nombre debe tener al menos 3 caracteres")
        self.__nombre = valor.strip().title()
    
    @property
    def email(self):
        """Getter para email."""
        return self.__email
    
    @email.setter
    def email(self, valor):
        """Setter con validación básica de email."""
        if not valor or '@' not in valor or '.' not in valor:
            raise ValueError("Email inválido")
        self.__email = valor.strip().lower()
    
    @property
    def telefono(self):
        """Getter para teléfono."""
        return self.__telefono
    
    @telefono.setter
    def telefono(self, valor):
        """Setter para teléfono (opcional)."""
        self.__telefono = valor.strip() if valor else ""
    
    @property
    def activo(self):
        """Getter para estado activo."""
        return self.__activo
    
    @property
    def multas_pendientes(self):
        """Getter para multas pendientes."""
        return self.__multas_pendientes
    
    @property
    def cantidad_libros_prestados(self):
        """Property calculada: cantidad de libros actualmente prestados."""
        return len(self.__libros_prestados)
    
    @property
    def puede_pedir_prestamo(self):
        """Property calculada: verifica si puede pedir más libros."""
        return (self.__activo and 
                self.cantidad_libros_prestados < Usuario.LIMITE_PRESTAMOS and
                self.__multas_pendientes == 0)
    
    @property
    def total_libros_historico(self):
        """Property calculada: total de libros prestados históricamente."""
        return len(self.__historial_completo)
    
    # ===== MÉTODOS DE GESTIÓN DE PRÉSTAMOS =====
    
    def agregar_prestamo(self, libro):
        """
        Registra un nuevo préstamo de libro.
        
        Args:
            libro: Objeto Libro a prestar
            
        Returns:
            bool: True si se agregó exitosamente
        """
        if not self.puede_pedir_prestamo:
            return False
        
        if libro not in self.__libros_prestados:
            self.__libros_prestados.append(libro)
            self.__registrar_en_historial(libro, "Préstamo")
            return True
        return False
    
    def quitar_prestamo(self, libro):
        """
        Registra la devolución de un libro.
        
        Args:
            libro: Objeto Libro a devolver
            
        Returns:
            bool: True si se quitó exitosamente
        """
        if libro in self.__libros_prestados:
            self.__libros_prestados.remove(libro)
            self.__registrar_en_historial(libro, "Devolución")
            return True
        return False
    
    def __registrar_en_historial(self, libro, accion):
        """Registra una acción en el historial del usuario."""
        registro = {
            "fecha": datetime.now(),
            "libro": libro.titulo,
            "isbn": libro.isbn,
            "accion": accion
        }
        self.__historial_completo.append(registro)
    
    def agregar_multa(self, monto):
        """
        Agrega una multa al usuario.
        
        Args:
            monto (float): Monto de la multa
        """
        if monto > 0:
            self.__multas_pendientes += monto
    
    def pagar_multa(self, monto):
        """
        Registra el pago de multas.
        
        Args:
            monto (float): Monto a pagar
            
        Returns:
            float: Saldo restante de multas
        """
        if monto <= 0:
            raise ValueError("Monto debe ser positivo")
        
        if monto > self.__multas_pendientes:
            print(f"⚠️  Monto excede la multa. Solo se pagará ${self.__multas_pendientes:.2f}")
            monto = self.__multas_pendientes
        
        self.__multas_pendientes -= monto
        print(f"✅ Pago de ${monto:.2f} registrado. Saldo pendiente: ${self.__multas_pendientes:.2f}")
        return self.__multas_pendientes
    
    def suspender(self):
        """Suspende la cuenta del usuario."""
        self.__activo = False
    
    def activar(self):
        """Activa la cuenta del usuario."""
        if self.__multas_pendientes == 0:
            self.__activo = True
            return True
        else:
            print("⚠️  No se puede activar usuario con multas pendientes")
            return False
    
    def obtener_libros_prestados(self):
        """Retorna lista de libros actualmente prestados."""
        return self.__libros_prestados.copy()
    
    # ===== SOBRECARGA DE OPERADORES =====
    
    def __eq__(self, otro):
        """Sobrecarga == para comparar por cédula."""
        if not isinstance(otro, Usuario):
            return False
        return self.__cedula == otro.__cedula
    
    def __lt__(self, otro):
        """Sobrecarga < para comparar por nombre."""
        if not isinstance(otro, Usuario):
            return NotImplemented
        return self.__nombre < otro.__nombre
    
    def __hash__(self):
        """Hash basado en cédula para usar en sets y diccionarios."""
        return hash(self.__cedula)
    
    def __str__(self):
        """Representación en string del usuario."""
        estado = "✅ Activo" if self.__activo else "❌ Suspendido"
        return f"[{self.__id}] {self.__nombre} - {estado} - Libros: {self.cantidad_libros_prestados}/{Usuario.LIMITE_PRESTAMOS}"
    
    def __repr__(self):
        """Representación técnica del objeto."""
        return f"Usuario(id={self.__id}, cedula='{self.__cedula}', nombre='{self.__nombre}')"
    
    # ===== MÉTODOS DE INFORMACIÓN =====
    
    def info_completa(self):
        """Retorna información detallada del usuario."""
        info = f"""
{'='*60}
INFORMACIÓN DEL USUARIO
{'='*60}
ID:                 {self.__id}
Cédula:             {self.__cedula}
Nombre:             {self.__nombre}
Email:              {self.__email}
Teléfono:           {self.__telefono if self.__telefono else 'No registrado'}
Estado:             {'Activo' if self.__activo else 'Suspendido'}
Fecha registro:     {self.__fecha_registro.strftime('%d/%m/%Y')}
Multas pendientes:  ${self.__multas_pendientes:.2f}
Libros prestados:   {self.cantidad_libros_prestados}/{Usuario.LIMITE_PRESTAMOS}
Total histórico:    {self.total_libros_historico} préstamos
"""
        
        if self.__libros_prestados:
            info += "\nLIBROS ACTUALMENTE PRESTADOS:\n"
            for libro in self.__libros_prestados:
                info += f"  • {libro.titulo} - {libro.autor}\n"
        
        info += "="*60
        return info
    
    def mostrar_historial(self, ultimos=10):
        """
        Muestra el historial de préstamos del usuario.
        
        Args:
            ultimos (int): Cantidad de registros a mostrar
        """
        if not self.__historial_completo:
            print("No hay historial de préstamos")
            return
        
        print(f"\n{'='*70}")
        print(f"HISTORIAL DE PRÉSTAMOS - {self.__nombre}")
        print(f"{'='*70}")
        
        registros_mostrar = self.__historial_completo[-ultimos:]
        for i, registro in enumerate(reversed(registros_mostrar), 1):
            fecha = registro['fecha'].strftime('%d/%m/%Y %H:%M')
            print(f"{i}. [{fecha}] {registro['accion']:12} - {registro['libro']}")
        
        print(f"{'='*70}\n")
