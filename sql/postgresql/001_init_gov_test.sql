-- =====================================================
-- 文件名称:
-- 001_init_gov_test.sql
--
-- 数据库:
-- PostgreSQL
--
-- 说明:
-- 初始化测试数据库 gov_test
-- 创建test schema
-- 创建person测试表
--
-- 创建时间:
-- 2026-07-29
-- =====================================================



-- 创建数据库
CREATE DATABASE gov_test;



-- 以下连接 gov_test 后执行



-- 创建schema

CREATE SCHEMA IF NOT EXISTS test;



-- 删除旧表

DROP TABLE IF EXISTS test.person;



-- 创建person表


CREATE TABLE test.person
(
    id BIGINT,

    name VARCHAR(50),

    age INTEGER,

    gender VARCHAR(10),

    dept VARCHAR(100),

    create_time TIMESTAMP
);


-- 验证

SELECT *
FROM test.person;