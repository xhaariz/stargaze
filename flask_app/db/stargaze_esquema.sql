-- MySQL Workbench Forward Engineering

SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0;
SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0;
SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION';

-- -----------------------------------------------------
-- Schema esquema_stargaze
-- -----------------------------------------------------
DROP SCHEMA IF EXISTS `esquema_stargaze` ;

-- -----------------------------------------------------
-- Schema esquema_stargaze
-- -----------------------------------------------------
CREATE SCHEMA IF NOT EXISTS `esquema_stargaze` DEFAULT CHARACTER SET utf8 ;
USE `esquema_stargaze` ;

-- -----------------------------------------------------
-- Table `esquema_stargaze`.`usuarios`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `esquema_stargaze`.`usuarios` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `nombre` VARCHAR(45) NOT NULL,
  `apellido` VARCHAR(45) NOT NULL,
  `email` VARCHAR(255) NOT NULL,
  `password` VARCHAR(255) NOT NULL,
  `created_at` DATETIME NULL,
  `updated_at` DATETIME NULL,
  PRIMARY KEY (`id`),
  UNIQUE INDEX `email_UNIQUE` (`email` ASC) VISIBLE)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `esquema_stargaze`.`publicaciones`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `esquema_stargaze`.`publicaciones` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `nombre_estrella` VARCHAR(100) NOT NULL,
  `fecha_encuentro` DATETIME NOT NULL,
  `lugar_encuentro` VARCHAR(255) NOT NULL,
  `descripcion` TEXT NOT NULL,
  `created_at` DATETIME NULL,
  `updated_at` DATETIME NULL,
  `usuario_id` INT NOT NULL,
  PRIMARY KEY (`id`),
  INDEX `fk_publicaciones_usuarios1_idx` (`usuario_id` ASC) VISIBLE,
  CONSTRAINT `fk_publicaciones_usuarios1`
    FOREIGN KEY (`usuario_id`)
    REFERENCES `esquema_stargaze`.`usuarios` (`id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `esquema_stargaze`.`me_gustas`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `esquema_stargaze`.`me_gustas` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `created_at` DATETIME NULL,
  `updated_at` DATETIME NULL,
  `publicacion_id` INT NOT NULL,
  `usuario_id` INT NOT NULL,
  PRIMARY KEY (`id`),
  INDEX `fk_me_gustas_publicaciones_idx` (`publicacion_id` ASC) VISIBLE,
  INDEX `fk_me_gustas_usuarios1_idx` (`usuario_id` ASC) VISIBLE,
  CONSTRAINT `fk_me_gustas_publicaciones`
    FOREIGN KEY (`publicacion_id`)
    REFERENCES `esquema_stargaze`.`publicaciones` (`id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION,
  CONSTRAINT `fk_me_gustas_usuarios1`
    FOREIGN KEY (`usuario_id`)
    REFERENCES `esquema_stargaze`.`usuarios` (`id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;


SET SQL_MODE=@OLD_SQL_MODE;
SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS;
SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS;
