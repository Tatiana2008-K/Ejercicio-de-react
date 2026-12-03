CREATE DATABASE IF NOT EXISTS semillas CHARACTER SET utf8mb4;

USE semillas;

CREATE TABLE IF NOT EXISTS lote (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    nombre_cultivo VARCHAR(80) NOT NULL, 
    area VARCHAR(80) NOT NULL,
    descripcion_lote VARCHAR(100) NOT NULL, 
    cantidad_semilla INT(100) NOT NULL 
);