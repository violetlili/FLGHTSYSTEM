/*
 Navicat Premium Data Transfer

 Source Server         : 飞机售票系统
 Source Server Type    : MySQL
 Source Server Version : 80040 (8.0.40)
 Source Host           : localhost:3306
 Source Schema         : ticket_service

 Target Server Type    : MySQL
 Target Server Version : 80040 (8.0.40)
 File Encoding         : 65001

 Date: 27/07/2025 15:09:40
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for flights
-- ----------------------------
DROP TABLE IF EXISTS `flights`;
CREATE TABLE `flights`  (
  `flight_id` int NOT NULL AUTO_INCREMENT,
  `flight_number` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL COMMENT 'CA1234',
  `airline` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL COMMENT '所属航空公司',
  `route_id` int NOT NULL COMMENT '航线ID（外键）',
  `aircraft_id` int NOT NULL COMMENT '执飞机型ID（外键）',
  `departure_time` datetime NOT NULL COMMENT '预计起飞时间',
  `arrival_time` datetime NOT NULL COMMENT '预计到达时间',
  `business_price` decimal(10, 2) NOT NULL COMMENT '商务舱单价',
  `economy_price` decimal(10, 2) NOT NULL COMMENT '经济舱单价',
  `first_class_price` decimal(10, 2) NOT NULL COMMENT '头等舱单价',
  `business_seats_available` smallint NOT NULL COMMENT '可售商务舱座位数',
  `economy_seats_available` smallint NOT NULL COMMENT '可售经济舱座位数',
  `first_class_seats_available` smallint NOT NULL COMMENT '可售头等舱座位数',
  `status` enum('计划中','已起飞','已到达','延误','取消') CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT '计划中' COMMENT '航班状态',
  PRIMARY KEY (`flight_id`) USING BTREE,
  UNIQUE INDEX `flight_number`(`flight_number` ASC) USING BTREE,
  INDEX `route_id`(`route_id` ASC) USING BTREE,
  INDEX `aircraft_id`(`aircraft_id` ASC) USING BTREE,
  CONSTRAINT `flights_ibfk_1` FOREIGN KEY (`route_id`) REFERENCES `routes` (`route_id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `flights_ibfk_2` FOREIGN KEY (`aircraft_id`) REFERENCES `aircraft` (`aircraft_id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 142 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

SET FOREIGN_KEY_CHECKS = 1;
