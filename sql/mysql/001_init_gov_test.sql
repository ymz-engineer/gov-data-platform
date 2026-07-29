-- =====================================================
-- 文件名称:
-- 001_init_gov_test.sql
--
-- 数据库:
-- MySQL
--
-- 说明:
-- 初始化测试数据库 gov_test
-- 创建person测试表并插入数据
--
-- 创建时间:
-- 2026-07-29
-- =====================================================


-- 创建数据库

CREATE DATABASE IF NOT EXISTS gov_test
DEFAULT CHARACTER SET utf8mb4
COLLATE utf8mb4_general_ci;



USE gov_test;



-- 删除旧表

DROP TABLE IF EXISTS person;



-- 创建人员测试表

CREATE TABLE person
(
    id BIGINT PRIMARY KEY AUTO_INCREMENT,

    name VARCHAR(50)
    COMMENT '姓名',

    age INT
    COMMENT '年龄',

    gender VARCHAR(10)
    COMMENT '性别',

    dept VARCHAR(100)
    COMMENT '部门',

    create_time DATETIME
    COMMENT '创建时间'

)
COMMENT='人员信息测试表';



-- 插入测试数据


INSERT INTO person
(
name,
age,
gender,
dept,
create_time
)
VALUES
(
'张三',
30,
'男',
'数据局',
'2026-07-29 10:00:00'
),
(
'李四',
28,
'女',
'财政局',
'2026-07-29 11:00:00'
),
(
'王五',
35,
'男',
'人社局',
'2026-07-29 12:00:00'
);



-- 验证

SELECT *
FROM person;