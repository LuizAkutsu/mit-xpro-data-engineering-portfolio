-- MRTS (Monthly Retail Trade Survey) schema
DROP SCHEMA IF EXISTS mrts;
CREATE SCHEMA mrts;
USE mrts;

CREATE TABLE mrts (
    type          VARCHAR(255),
    adjusted      VARCHAR(50),
    naics_code    VARCHAR(100),
    business_kind VARCHAR(100),
    value         DECIMAL(10, 2),
    month         INT,
    year          INT
);
