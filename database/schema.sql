CREATE DATABASE IF NOT EXISTS rehabilitacion_db;
USE rehabilitacion_db;

CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL,
    email VARCHAR(120) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    rol ENUM('paciente', 'especialista', 'admin') NOT NULL DEFAULT 'paciente',
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS ejercicios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL UNIQUE,
    descripcion TEXT NOT NULL,
    zona_corporal VARCHAR(80) NOT NULL,
    repeticiones_objetivo INT NOT NULL DEFAULT 10,
    angulo_minimo DECIMAL(5,2) NOT NULL,
    angulo_maximo DECIMAL(5,2) NOT NULL
);

CREATE TABLE IF NOT EXISTS sesiones (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT NOT NULL,
    ejercicio_id INT NOT NULL,
    estado VARCHAR(30) NOT NULL,
    precision_promedio DECIMAL(5,2) NOT NULL,
    feedback TEXT NOT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_sesiones_usuario FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
    CONSTRAINT fk_sesiones_ejercicio FOREIGN KEY (ejercicio_id) REFERENCES ejercicios(id)
);

CREATE TABLE IF NOT EXISTS resultados (
    id INT AUTO_INCREMENT PRIMARY KEY,
    sesion_id INT NOT NULL,
    angulo_detectado DECIMAL(6,2) NOT NULL,
    precision_resultado DECIMAL(5,2) NOT NULL,
    es_correcta BOOLEAN NOT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_resultados_sesion FOREIGN KEY (sesion_id) REFERENCES sesiones(id)
);

INSERT INTO ejercicios (
    nombre,
    descripcion,
    zona_corporal,
    repeticiones_objetivo,
    angulo_minimo,
    angulo_maximo
)
VALUES
    ('Elevacion de rodilla', 'Ejercicio para mejorar la movilidad de rodilla.', 'pierna', 12, 80, 110),
    ('Flexion de hombro', 'Ejercicio de rehabilitacion para hombro.', 'hombro', 10, 70, 100),
    ('Extension de codo', 'Ejercicio de fortalecimiento y rango articular.', 'brazo', 15, 85, 120)
ON DUPLICATE KEY UPDATE nombre = VALUES(nombre);
