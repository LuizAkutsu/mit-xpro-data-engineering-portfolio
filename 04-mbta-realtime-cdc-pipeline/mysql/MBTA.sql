CREATE DATABASE IF NOT EXISTS MBTAdb;
USE MBTAdb;

DROP TABLE IF EXISTS mbta_buses;

CREATE TABLE mbta_buses (
    record_num            INT AUTO_INCREMENT PRIMARY KEY,
    id                    VARCHAR(255)   NOT NULL,
    longitude             DECIMAL(11, 8) NOT NULL,
    latitude              DECIMAL(11, 8) NOT NULL,
    bearing               INT,
    current_status        VARCHAR(255),
    current_stop_sequence INT,
    direction_id          INT,
    label                 VARCHAR(255),
    occupancy_status      VARCHAR(255),
    speed                 DECIMAL(6, 2),
    updated_at            DATETIME
);
