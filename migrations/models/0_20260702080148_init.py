from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE IF NOT EXISTS "users" (
    "id" INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    "username" VARCHAR(50) NOT NULL UNIQUE,
    "email" VARCHAR(100) NOT NULL UNIQUE,
    "is_active" INT NOT NULL DEFAULT 1,
    "created_at" TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updated_at" TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS "aerich" (
    "id" INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    "version" VARCHAR(255) NOT NULL,
    "app" VARCHAR(100) NOT NULL,
    "content" JSON NOT NULL
);"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        """


MODELS_STATE = (
    "eJztl11P2zAUhv+K5atO6qY2o4B610InOtF2grBNTFPkJm5q4djBPgEq1v8+2Umaj34I2B"
    "hD4q59zznJOY/t+u09jmRAuf5woanCXXSPBYko7qKK3kSYxHGhGgHIlNvERFNlFTLVoIgP"
    "uItmhGvaRDig2lcsBiYF7iKRcG5E6WtQTISFlAh2nVAPZEhhbhv58bOJMBMBvaM6/xpfeT"
    "NGeVDpkwXm3Vb3YBFbbSjgk000b5t6vuRJJIrkeAFzKVbZTIBRQyqoIkDN40Elpn3TXTZm"
    "PlHaaZGStliqCeiMJBxK4z6QgS+F4ccEmIHvcWje8t5p7x3sHX7c3ztsImw7WSkHy3S8Yv"
    "a00BIYu3hp4wRImmExFtzMstnPa/SO5kRtxleuqUHUoOoQc2QvSjEidx6nIoQ57qJOawey"
    "r72zo5PeWaPTemcmkYr46QYfZxHHhgzVgiKNCOOPQbgqeI382q2HAGy3thO0sSpCpj3iA7"
    "vZsBP7UnJKxJazXK6r0ZxKyZ+CMxcKnsUvWQ50RfhJQHfw608mp6bpSOtrboWhW+N4MeoP"
    "zhpti1dfcwa0fNgLpr6iZmqPwDrUYwIUWEQ3U61W1rAGWemH/MNzMf7DTasoCSaCL7LV2s"
    "HcHY4G525v9KUC/rjnDkzEseqipjb2a9t79RD0beieIPMVXU7GA0tQagiVfWOR515i0xNJ"
    "QHpC3nokKB3dXM3BVBY2iYMnLmy18m1hX3Rh7a40lmaWWZqVx5kS/+qWqMBbi0hHbstdD0"
    "VOVFeIIKE9bubQmC4zh9ejivnzTd4vi+x0f6TIebN/r8j+3VClTUuPsC6lkr9jXv7BTVCx"
    "L06n8wD74nQ6W+2LjVWvWnM0HgExS3+dAJ/F//lSAE3/glUhfj6fjLeYlKKkfpExH9AvxJ"
    "mG/xPocjs/M2/FhuTYGqPe9zrRo9NJv34NmQf08fJlL5blb44vM5M="
)
