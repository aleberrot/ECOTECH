-- -----------------------------------------------------
-- DB EcoTech
-- -----------------------------------------------------

-- -----------------------------------------------------
-- Tabla: usuario
-- (Corresponde a la clase abstracta Usuario)
-- -----------------------------------------------------

CREATE TABLE usuario (
    id_usuario       INT PRIMARY KEY AUTO_INCREMENT,
    nombre           VARCHAR(100) NOT NULL,
    email            VARCHAR(150) NOT NULL UNIQUE,
    contrasena_hash  VARCHAR(255) NOT NULL,  -- bcrypt, no texto plano
    rol              ENUM('ADMIN', 'EMPLEADO') NOT NULL,
    fecha_creacion   DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- -----------------------------------------------------
-- Tabla: administrador
-- (Herencia de Usuario → Relación 1:1 con usuario)
-- -----------------------------------------------------
CREATE TABLE administrador (
    id_administrador INT PRIMARY KEY,
    CONSTRAINT fk_admin_usuario 
        FOREIGN KEY (id_administrador) REFERENCES usuario(id_usuario) ON DELETE CASCADE
);

-- -----------------------------------------------------
-- Tabla: departamento
-- -----------------------------------------------------
CREATE TABLE departamento (
    id_departamento  INT PRIMARY KEY AUTO_INCREMENT,
    nombre           VARCHAR(100) NOT NULL UNIQUE,
    gerente_id       INT  -- Un empleado es gerente 
);

-- -----------------------------------------------------
-- Tabla: empleado
-- (Herencia de Usuario → Relación 1:1 con usuario)
-- -----------------------------------------------------
CREATE TABLE empleado (
    id_empleado      INT PRIMARY KEY,
    direccion        VARCHAR(255),
    telefono         VARCHAR(20),
    fecha_inicio     DATE NOT NULL,
    salario_cifrado  TEXT,  -- Datos sensibles cifrados (AES)
    departamento_id  INT,
    CONSTRAINT fk_empleado_usuario 
        FOREIGN KEY (id_empleado) REFERENCES usuario(id_usuario) ON DELETE CASCADE,
    CONSTRAINT fk_empleado_departamento 
        FOREIGN KEY (departamento_id) REFERENCES departamento(id_departamento)
);

-- -----------------------------------------------------
-- Tabla: proyecto
-- -----------------------------------------------------
CREATE TABLE proyecto (
    id_proyecto      INT PRIMARY KEY AUTO_INCREMENT,
    nombre           VARCHAR(100) NOT NULL,
    descripcion      TEXT,
    fecha_inicio     DATE NOT NULL,
    estado           VARCHAR(50) DEFAULT 'ACTIVO'
);

-- -----------------------------------------------------
-- Tabla: empleado_proyecto (Relación N:M)
-- -----------------------------------------------------
CREATE TABLE empleado_proyecto (
    empleado_id      INT,
    proyecto_id      INT,
    fecha_asignacion DATETIME DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (empleado_id, proyecto_id),
    CONSTRAINT fk_ep_empleado 
        FOREIGN KEY (empleado_id) REFERENCES empleado(id_empleado) ON DELETE CASCADE,
    CONSTRAINT fk_ep_proyecto 
        FOREIGN KEY (proyecto_id) REFERENCES proyecto(id_proyecto) ON DELETE CASCADE
);

-- -----------------------------------------------------
-- Tabla: registro_tiempo
-- (Composición con Proyecto → Se elimina si se elimina el proyecto)
-- -----------------------------------------------------
CREATE TABLE registro_tiempo (
    id_registro      INT PRIMARY KEY AUTO_INCREMENT,
    fecha            DATE NOT NULL,
    horas            DECIMAL(5,2) NOT NULL CHECK (horas > 0),
    descripcion      TEXT,
    empleado_id      INT NOT NULL,
    proyecto_id      INT NOT NULL,
    CONSTRAINT fk_rt_empleado 
        FOREIGN KEY (empleado_id) REFERENCES empleado(id_empleado),
    CONSTRAINT fk_rt_proyecto 
        FOREIGN KEY (proyecto_id) REFERENCES proyecto(id_proyecto) ON DELETE CASCADE
);

-- Tabla para almacenar indicadores económicos consultados
CREATE TABLE indicadores_economicos (
    id_registro INT PRIMARY KEY AUTO_INCREMENT,
    nombre_indicador VARCHAR(10) NOT NULL, -- 'UF', 'DOLAR', etc.
    fecha_indicador DATE NOT NULL,         -- Fecha del valor del indicador
    valor DECIMAL(15, 2) NOT NULL,         -- Valor del indicador
    fecha_consulta DATETIME DEFAULT CURRENT_TIMESTAMP, -- Fecha de la consulta
    usuario_consulta_id INT,               -- ID del usuario que consultó
    proveedor VARCHAR(50) DEFAULT 'findic.cl', -- Proveedor de la API
    FOREIGN KEY (usuario_consulta_id) REFERENCES usuario(id_usuario) ON DELETE SET NULL
);


ALTER TABLE departamento
ADD CONSTRAINT fk_departamento_gerente 
FOREIGN KEY (gerente_id) REFERENCES empleado(id_empleado);