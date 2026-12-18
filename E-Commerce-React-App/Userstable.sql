show tables;

SELECT * from users;
desc users;
SHOW COLUMNS FROM users;

ALTER TABLE users
    ADD COLUMN otp_hash VARCHAR(255) NULL,
    ADD COLUMN otp_expires_at DATETIME NULL,
    ADD COLUMN otp_sent_at DATETIME NULL,
    ADD COLUMN otp_attempts INT UNSIGNED NOT NULL DEFAULT 0;


SELECT email, is_verified, otp_sent_at, otp_expires_at
FROM users
WHERE email = 'saketh@codegnan.com';

select * from users;