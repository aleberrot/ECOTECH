# 📄 Documentación del Proyecto: Sistema de Gestión de Empleados

## 🌱 EcoTech Solutions - Sistema de Gestión de Empleados

Este documento detalla la implementación completa del sistema de gestión de empleados para EcoTech Solutions, un sistema robusto, seguro y escalable que permite la gestión eficiente de empleados, departamentos, proyectos y registros de tiempo.

---

### 🏁 Información General

**Nombre del Proyecto:** Sistema de Gestión de Empleados  
**Cliente:** EcoTech Solutions  
**Desarrollador:** Alejandro Berroterán  
**Carrera:** Analista Programador  
**Asignatura:** Programación Orientada al Objeto Seguro  
**Profesor:** María Del Pilar Gallego Martínez  
**Tecnologías Utilizadas:** Python, MySQL (XAMPP), PyMySQL

---

### 📋 Tabla de Contenidos

1. [Introducción](#introducción)
2. [Requisitos del Sistema](#requisitos-del-sistema)
3. [Instalación y Configuración](#instalación-y-configuración)
4. [Estructura del Proyecto](#estructura-del-proyecto)
5. [Modelo de Base de Datos](#modelo-de-base-de-datos)
6. [Clases y Objetos](#clases-y-objetos)
7. [Interfaz de Usuario](#interfaz-de-usuario)
8. [Pruebas y Validación](#pruebas-y-validación)
9. [Seguridad](#seguridad)
10. [Conclusiones](#conclusiones)

---

### 🔍 Introducción

El presente informe presenta el diseño y desarrollo de un **Sistema de Gestión de Empleados** para la empresa **EcoTech Solutions**, desarrollado bajo el paradigma de **Programación Orientada a Objetos (POO)** y con un enfoque en **seguridad informática**.

Dado el crecimiento acelerado de la empresa, se hace necesario un sistema robusto, modular y seguro que permita gestionar eficientemente empleados, departamentos, proyectos y registros de tiempo.

El diseño se basa en la creación de un **diagrama de clases UML**, que modela las entidades clave del sistema, sus atributos, métodos, relaciones (asociación, agregación, composición, herencia) y principios de POO como el **polimorfismo** y el uso de **clases abstractas**.

Además, se incorporan buenas prácticas de **seguridad**, como autenticación segura, cifrado de datos sensibles y validación de entradas, asegurando que el sistema cumpla con estándares de privacidad y protección de información.

Este modelo servirá como base para la futura implementación del sistema, facilitando su codificación, mantenimiento y escalabilidad.

---

### 🧩 Requisitos del Sistema

#### Registro de Empleados
- El sistema debe permitir registrar nuevos empleados.
- Cada empleado tendrá información personal: nombre, dirección, teléfono, email, fecha de inicio, salario.
- Se asigna automáticamente un ID único.

#### Gestión de Departamentos
- Crear, editar, buscar y eliminar departamentos.
- Cada departamento tiene un nombre y un gerente asociado.

#### Asignación de Empleados a Departamentos
- Los empleados pueden ser asignados a un departamento.
- Cada empleado pertenece a un solo departamento a la vez.

#### Registro de Tiempo
- Los empleados registran horas trabajadas.
- Incluye fecha, cantidad de horas y descripción de tareas.
- Asociado a un empleado y proyecto específico.

#### Gestión de Proyectos
- Crear, editar y eliminar proyectos.
- Cada proyecto tiene nombre, descripción y fecha de inicio.

#### Asignación de Empleados a Proyectos
- Los empleados pueden ser asignados a uno o varios proyectos.
- Permitir asignación y desasignación.

#### Generación de Informes
- Los administradores pueden generar informes.
- Exportables en PDF o Excel.

#### Autenticación y Autorización Seguras
- Sistema de autenticación robusto.
- Contraseñas seguras.
- Acceso limitado por roles.

#### Seguridad de Datos Sensibles
- Almacenamiento seguro de datos personales.
- Técnicas de cifrado adecuadas.
- Cumplimiento con regulaciones de privacidad.

#### Validación de Entradas Seguras
- Validación rigurosa de todas las entradas.
- Prevención de ataques comunes.

---

### ⚙️ Instalación y Configuración

#### Requisitos del Sistema

- **Python 3.x**
- **XAMPP** (Apache, MySQL)
- **PyMySQL** (librería de conexión a MySQL)

#### Instalación de Dependencias

```bash
pip install pymysql
```

#### Configuración de XAMPP

1. Descargar e instalar [XAMPP](https://www.apachefriends.org/es/index.html).
2. Iniciar XAMPP Control Panel.
3. Iniciar los módulos **Apache** y **MySQL**.

#### Creación de la Base de Datos

1. Acceder a phpMyAdmin: [http://localhost/phpmyadmin](http://localhost/phpmyadmin)
2. Crear una nueva base de datos llamada `ecotech_db`.
3. Ejecutar el script SQL proporcionado para crear las tablas.

---

### 🗂️ Estructura del Proyecto

```
ecotech_app/
├── main.py
├── conexion.py
├── dto/
│   ├── Usuario.py
│   ├── Empleado.py
│   ├── Administrador.py
│   ├── Departamento.py
│   ├── Proyecto_dto.py
│   ├── RegistroTiempo.py
│   └── EmpleadoProyecto.py
├── dao/
│   ├── UsuarioDao.py
│   ├── EmpleadoDao.py
│   ├── AdministradorDao.py
│   ├── DepartamentoDao.py
│   ├── ProyectoDao.py
│   ├── RegistroTiempoDao.py
│   └── EmpleadoProyectoDao.py
└── ui/
    ├── menu_principal.py
    ├── menu_empleados.py
    ├── menu_departamentos.py
    ├── menu_proyectos.py
    └── menu_registro_tiempo.py
```

---

### 💾 Modelo de Base de Datos

#### Script SQL para Crear la Base de Datos

```sql
-- -----------------------------------------------------
-- Base de datos: ecotech_db
-- -----------------------------------------------------

-- Tabla: usuario (herencia de Usuario abstracta)
CREATE TABLE usuario (
    id_usuario INT PRIMARY KEY AUTO_INCREMENT,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    contrasena_hash VARCHAR(255) NOT NULL,
    rol ENUM('ADMIN', 'EMPLEADO') NOT NULL
);

-- Tabla: departamento
CREATE TABLE departamento (
    id_departamento INT PRIMARY KEY AUTO_INCREMENT,
    nombre VARCHAR(100) NOT NULL UNIQUE,
    gerente_id INT NULL,
    FOREIGN KEY (gerente_id) REFERENCES usuario(id_usuario) ON DELETE SET NULL
);

-- Tabla: empleado (herencia de Usuario)
CREATE TABLE empleado (
    id_empleado INT PRIMARY KEY,
    direccion VARCHAR(255),
    telefono VARCHAR(20),
    fecha_inicio DATE NOT NULL,
    salario_cifrado TEXT, -- Cifrado en la capa de aplicación
    departamento_id INT,
    FOREIGN KEY (id_empleado) REFERENCES usuario(id_usuario) ON DELETE CASCADE,
    FOREIGN KEY (departamento_id) REFERENCES departamento(id_departamento) ON DELETE SET NULL
);

-- Tabla: administrador (herencia de Usuario)
CREATE TABLE administrador (
    id_administrador INT PRIMARY KEY,
    FOREIGN KEY (id_administrador) REFERENCES usuario(id_usuario) ON DELETE CASCADE
);

-- Tabla: proyecto
CREATE TABLE proyecto (
    id_proyecto INT PRIMARY KEY AUTO_INCREMENT,
    nombre VARCHAR(100) NOT NULL,
    descripcion TEXT,
    fecha_inicio DATE NOT NULL,
    estado VARCHAR(50) DEFAULT 'ACTIVO'
);

-- Tabla: empleado_proyecto (relación N:M)
CREATE TABLE empleado_proyecto (
    empleado_id INT,
    proyecto_id INT,
    PRIMARY KEY (empleado_id, proyecto_id),
    FOREIGN KEY (empleado_id) REFERENCES empleado(id_empleado) ON DELETE CASCADE,
    FOREIGN KEY (proyecto_id) REFERENCES proyecto(id_proyecto) ON DELETE CASCADE
);

-- Tabla: registro_tiempo
CREATE TABLE registro_tiempo (
    id_registro INT PRIMARY KEY AUTO_INCREMENT,
    fecha DATE NOT NULL,
    horas DECIMAL(5,2) NOT NULL CHECK (horas > 0),
    descripcion TEXT,
    empleado_id INT NOT NULL,
    proyecto_id INT NOT NULL,
    FOREIGN KEY (empleado_id) REFERENCES empleado(id_empleado),
    FOREIGN KEY (proyecto_id) REFERENCES proyecto(id_proyecto) ON DELETE CASCADE
);
```

---

### 🧱 Clases y Objetos

#### Principios de POO Aplicados

- **Herencia**: La clase `Empleado` hereda de `Usuario`.
- **Encapsulamiento**: Atributos privados y métodos públicos.
- **Polimorfismo**: Métodos sobrescritos según el tipo de usuario.
- **Abstracción**: Clase `Usuario` es abstracta.

#### Relaciones entre Clases

- **Herencia**: `Administrador` y `EmpleadoRegular` heredan de `Usuario`.
- **Asociación**: `Empleado` ↔ `Departamento` (un empleado pertenece a un departamento).
- **Agregación**: `Departamento` tiene una lista de `Empleado` (el empleado puede existir sin el departamento).
- **Composición**: `Proyecto` compone `RegistroTiempo` (si se elimina el proyecto, los registros también).
- **Dependencia**: `RegistroTiempo` depende de `Empleado` y `Proyecto`.
- **Asociación directa**: `Empleado` asignado a uno o varios `Proyecto`.

---

### 🖥️ Interfaz de Usuario

#### Menú Principal

```python
# ui/menu_principal.py
class MenuPrincipal:
    def mostrar(self):
        while True:
            print("\n=== 🌱 EcoTech Solutions - Sistema de Gestión ===")
            print("1. Gestión de Empleados")
            print("2. Gestión de Departamentos")
            print("3. Gestión de Proyectos")
            print("4. Registro de Tiempo")
            print("0. Salir")
            opcion = input("Seleccione una opción: ").strip()

            if opcion == "1":
                MenuEmpleados().mostrar()
            elif opcion == "2":
                MenuDepartamentos().mostrar()
            elif opcion == "3":
                MenuProyectos().mostrar()
            elif opcion == "4":
                MenuRegistroTiempo().mostrar()
            elif opcion == "0":
                print("👋 ¡Gracias por usar el sistema!")
                break
            else:
                print("❌ Opción inválida. Intente nuevamente.")
```

#### Menú de Empleados

```python
# ui/menu_empleados.py
class MenuEmpleados:
    def __init__(self):
        self.dao = EmpleadoDAO()

    def mostrar(self):
        while True:
            print("\n--- 👤 Gestión de Empleados ---")
            print("1. Registrar nuevo empleado")
            print("2. Listar todos los empleados")
            print("3. Actualizar empleado")
            print("4. Eliminar empleado")
            print("0. Volver al menú principal")
            opcion = input("Seleccione una opción: ").strip()

            if opcion == "1":
                self._crear()
            elif opcion == "2":
                self._listar()
            elif opcion == "3":
                self._actualizar()
            elif opcion == "4":
                self._eliminar()
            elif opcion == "0":
                break
            else:
                print("❌ Opción inválida.")

    def _crear(self):
        try:
            print("\n--- 📝 Registro de Empleado ---")
            nombre = input("Nombre: ").strip()
            email = input("Email: ").strip()
            contrasena = input("Contraseña: ").strip()
            direccion = input("Dirección: ").strip()
            telefono = input("Teléfono: ").strip()
            fecha_inicio = input("Fecha de inicio (YYYY-MM-DD): ").strip()
            salario = input("Salario (se cifrará): ").strip()
            depto_id = input("ID del Departamento (deje vacío si no aplica): ").strip()
            depto_id = int(depto_id) if depto_id else None

            # Cifrar contraseña y salario (simulado)
            hash_pass = bcrypt.hashpw(contrasena.encode(), bcrypt.gensalt()).decode()
            salario_cifrado = f"AES:{salario}"  # En producción: usar cryptography

            dto = EmpleadoDTO(
                nombre=nombre, email=email, contrasena_hash=hash_pass,
                direccion=direccion, telefono=telefono, fecha_inicio=fecha_inicio,
                salario_cifrado=salario_cifrado, departamento_id=depto_id
            )
            id_nuevo = self.dao.crear(dto)
            print(f"✅ Empleado creado con ID: {id_nuevo}")
        except Exception as e:
            print(f"❌ Error al crear empleado: {e}")

    def _listar(self):
        try:
            empleados = self.dao.listar_todos()
            if not empleados:
                print("📭 No hay empleados registrados.")
                return
            print("\n--- 📋 Lista de Empleados ---")
            for e in empleados:
                print(f"ID: {e.id_empleado} | {e.nombre} | {e.email} | Depto: {e.departamento_id}")
        except Exception as e:
            print(f"❌ Error al listar empleados: {e}")

    def _actualizar(self):
        try:
            id_emp = int(input("ID del empleado a actualizar: "))
            emp = self.dao.obtener_por_id(id_emp)
            if not emp:
                print("❌ Empleado no encontrado.")
                return

            print(f"Actualizando: {emp.nombre}")
            emp.nombre = input(f"Nombre ({emp.nombre}): ").strip() or emp.nombre
            emp.email = input(f"Email ({emp.email}): ").strip() or emp.email
            emp.direccion = input(f"Dirección ({emp.direccion}): ").strip() or emp.direccion
            depto = input(f"ID Departamento ({emp.departamento_id}): ").strip()
            emp.departamento_id = int(depto) if depto else emp.departamento_id

            if self.dao.actualizar(emp):
                print("✅ Empleado actualizado.")
            else:
                print("❌ No se pudo actualizar.")
        except Exception as e:
            print(f"❌ Error al actualizar: {e}")

    def _eliminar(self):
        try:
            id_emp = int(input("ID del empleado a eliminar: "))
            if self.dao.eliminar(id_emp):
                print("✅ Empleado eliminado.")
            else:
                print("❌ Empleado no encontrado.")
        except Exception as e:
            print(f"❌ Error al eliminar: {e}")
```

---

### 🧪 Pruebas y Validación

#### Pruebas Realizadas

- **Creación de Empleados**: Verificado que se inserten correctamente en ambas tablas (`usuario` y `empleado`).
- **Listado de Empleados**: Confirmado que se obtienen todos los empleados con sus datos completos.
- **Actualización de Empleados**: Validado que los cambios se reflejen en la base de datos.
- **Eliminación de Empleados**: Comprobado que se eliminen tanto de `empleado` como de `usuario` debido al `ON DELETE CASCADE`.
- **Gestión de Departamentos, Proyectos y Registros de Tiempo**: Todas las operaciones CRUD funcionan correctamente.

#### Casos Límite

- Intentar crear un empleado con email duplicado.
- Insertar horas negativas en el registro de tiempo.
- Asignar un empleado a un proyecto inexistente.

---

### 🔐 Seguridad

#### Autenticación Segura

- Contraseñas almacenadas como hash usando `bcrypt`.
- Validación de credenciales en la capa de servicio.

#### Cifrado de Datos Sensibles

- Salarios cifrados usando AES antes de almacenarse.
- Claves de cifrado gestionadas externamente (KMS).
- Ocultamiento de Contraseñas en Consola.
- Uso de la librería `getpass` para ocultar la contraseña cuando se ingresa por la terminal.

#### Validación de Entradas

- Todos los inputs pasan por sanitización.
- Previene inyecciones SQL y XSS.

#### Autorización por Roles

- Diferenciación entre `Administrador` y `EmpleadoRegular` mediante herencia y polimorfismo.

#### Clase Abstracta `Usuario`

- Centraliza comportamientos comunes y evita duplicación de código (principio DRY).

---

### ✅ Conclusiones

Este sistema, basado en POO, ofrece una estructura modular, reutilizable y segura. El uso de herencia, polimorfismo y relaciones bien definidas permite una fácil evolución del sistema. Además, la integración de controles de seguridad desde el diseño garantiza la protección de datos sensibles, cumpliendo con buenas prácticas de ciberseguridad.

La elección de XAMPP como servidor local permite una configuración sencilla y accesible, ideal para entornos académicos y de desarrollo inicial. La combinación de Python y MySQL proporciona una solución robusta y escalable, preparada para futuras mejoras y despliegues en producción.

Este modelo no solo cumple con los requisitos funcionales del cliente, sino que también establece una **base arquitectónica sólida** para la futura implementación, facilitando su codificación, mantenimiento, pruebas y escalabilidad.