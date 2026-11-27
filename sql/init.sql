-- 1. Crear la base de datos
CREATE DATABASE IF NOT EXISTS coworking_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- 2. Crear un usuario específico para la aplicación
CREATE USER IF NOT EXISTS 'usuario_coworking'@'localhost' IDENTIFIED BY 'PasswordSeguro123';

-- 3. Asignar todos los permisos al usuario sobre la base de datos
GRANT ALL PRIVILEGES ON coworking_db.* TO 'usuario_coworking'@'localhost';

-- 4. Aplicar los cambios de privilegios
FLUSH PRIVILEGES;