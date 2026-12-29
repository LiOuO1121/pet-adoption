-- MySQL dump 10.13  Distrib 8.0.46, for Win64 (x86_64)
--
-- Host: localhost    Database: pet_adoption
-- ------------------------------------------------------
-- Server version	8.0.46

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `admin`
--

DROP TABLE IF EXISTS `admin`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `admin` (
  `admin_id` int NOT NULL AUTO_INCREMENT COMMENT '管理员编号',
  `username` varchar(50) NOT NULL COMMENT '用户名',
  `password` varchar(255) NOT NULL COMMENT '密码',
  `real_name` varchar(50) DEFAULT NULL COMMENT '真实姓名',
  PRIMARY KEY (`admin_id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci COMMENT='管理员表';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `admin`
--

LOCK TABLES `admin` WRITE;
/*!40000 ALTER TABLE `admin` DISABLE KEYS */;
INSERT INTO `admin` VALUES (1,'admin','123456','系统管理员');
/*!40000 ALTER TABLE `admin` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `adopter`
--

DROP TABLE IF EXISTS `adopter`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `adopter` (
  `adopter_id` int NOT NULL AUTO_INCREMENT COMMENT '领养人编号',
  `name` varchar(50) NOT NULL COMMENT '姓名',
  `phone` varchar(20) NOT NULL COMMENT '手机号',
  `address` varchar(200) DEFAULT NULL COMMENT '住址',
  `occupation` varchar(50) DEFAULT NULL COMMENT '职业',
  `reason` text COMMENT '领养理由',
  `create_time` datetime DEFAULT CURRENT_TIMESTAMP COMMENT '登记时间',
  PRIMARY KEY (`adopter_id`),
  UNIQUE KEY `phone` (`phone`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci COMMENT='领养人表';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `adopter`
--

LOCK TABLES `adopter` WRITE;
/*!40000 ALTER TABLE `adopter` DISABLE KEYS */;
INSERT INTO `adopter` VALUES (1,'林晓','13800000001','河南省郑州市金水区','学生','喜欢小动物，有时间照顾宠物','2026-12-29 12:53:14'),(2,'王梓涵','13800000002','河南省郑州市金水区','职员','家里有独立空间，希望领养一只猫','2026-12-29 12:53:14'),(3,'张宇轩','13800000003','河南省郑州市二七区','教师','有养宠经验，希望领养一只狗','2026-12-29 12:53:14');
/*!40000 ALTER TABLE `adopter` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `application`
--

DROP TABLE IF EXISTS `application`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `application` (
  `application_id` int NOT NULL AUTO_INCREMENT COMMENT '申请编号',
  `pet_id` int NOT NULL COMMENT '宠物编号',
  `adopter_id` int NOT NULL COMMENT '领养人编号',
  `apply_time` datetime DEFAULT CURRENT_TIMESTAMP COMMENT '申请时间',
  `status` varchar(20) DEFAULT '待审核' COMMENT '审核状态',
  `audit_opinion` text COMMENT '审核意见',
  `audit_time` datetime DEFAULT NULL COMMENT '审核时间',
  PRIMARY KEY (`application_id`),
  KEY `pet_id` (`pet_id`),
  KEY `adopter_id` (`adopter_id`),
  CONSTRAINT `application_ibfk_1` FOREIGN KEY (`pet_id`) REFERENCES `pet` (`pet_id`),
  CONSTRAINT `application_ibfk_2` FOREIGN KEY (`adopter_id`) REFERENCES `adopter` (`adopter_id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci COMMENT='领养申请表';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `application`
--

LOCK TABLES `application` WRITE;
/*!40000 ALTER TABLE `application` DISABLE KEYS */;
INSERT INTO `application` VALUES (1,3,1,'2026-12-29 12:53:14','待审核',NULL,NULL),(2,4,2,'2026-12-29 12:53:14','已通过','领养条件符合，同意领养','2026-12-28 10:00:00'),(3,1,3,'2026-12-29 12:53:14','已拒绝','暂不具备稳定的养宠条件','2026-12-28 14:30:00'),(4,1,1,'2026-12-29 13:09:27','已通过','领养条件符合，同意领养。','2026-12-29 13:10:13');
/*!40000 ALTER TABLE `application` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `pet`
--

DROP TABLE IF EXISTS `pet`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `pet` (
  `pet_id` int NOT NULL AUTO_INCREMENT COMMENT '宠物编号',
  `pet_name` varchar(50) NOT NULL COMMENT '宠物名字',
  `species` varchar(20) NOT NULL COMMENT '种类',
  `breed` varchar(50) DEFAULT NULL COMMENT '品种',
  `gender` varchar(10) DEFAULT NULL COMMENT '性别',
  `age` int DEFAULT NULL COMMENT '年龄',
  `health_status` varchar(255) DEFAULT NULL COMMENT '健康状况',
  `photo` varchar(255) DEFAULT NULL COMMENT '照片路径',
  `status` varchar(20) DEFAULT '待领养' COMMENT '领养状态',
  `create_time` datetime DEFAULT CURRENT_TIMESTAMP COMMENT '录入时间',
  PRIMARY KEY (`pet_id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci COMMENT='宠物表';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `pet`
--

LOCK TABLES `pet` WRITE;
/*!40000 ALTER TABLE `pet` DISABLE KEYS */;
INSERT INTO `pet` VALUES (1,'豆豆','狗','金毛','公',2,'已驱虫、已接种疫苗，身体健康',NULL,'已领养','2026-12-29 12:53:14'),(2,'奶糖','猫','英短','母',1,'已绝育、已接种疫苗，身体健康',NULL,'待领养','2026-12-29 12:53:14'),(3,'团子','猫','橘猫','公',3,'已绝育，身体健康',NULL,'审核中','2026-12-29 12:53:14'),(4,'小白','狗','中华田园犬','母',1,'已驱虫，正在观察',NULL,'已领养','2026-12-29 12:53:14'),(5,'可乐','兔子','垂耳兔','母',1,'身体健康',NULL,'待领养','2026-12-29 12:53:14'),(6,'布丁','猫','布偶猫','母',1,'已驱虫、已接种疫苗，身体健康',NULL,'审核中','2026-12-29 13:07:19');
/*!40000 ALTER TABLE `pet` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `visit`
--

DROP TABLE IF EXISTS `visit`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `visit` (
  `visit_id` int NOT NULL AUTO_INCREMENT COMMENT '回访编号',
  `application_id` int NOT NULL COMMENT '申请编号',
  `visit_time` datetime NOT NULL COMMENT '回访时间',
  `living_status` text COMMENT '宠物生活情况',
  `feedback` text COMMENT '领养人反馈',
  `remark` varchar(255) DEFAULT NULL COMMENT '备注',
  PRIMARY KEY (`visit_id`),
  KEY `application_id` (`application_id`),
  CONSTRAINT `visit_ibfk_1` FOREIGN KEY (`application_id`) REFERENCES `application` (`application_id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci COMMENT='回访记录表';
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `visit`
--

LOCK TABLES `visit` WRITE;
/*!40000 ALTER TABLE `visit` DISABLE KEYS */;
INSERT INTO `visit` VALUES (1,2,'2027-01-01 10:00:00','宠物适应良好，饮食和睡眠正常','领养人表示会继续按时接种疫苗并定期回访','首次回访'),(2,4,'2026-12-29 00:00:00','宠物适应良好，饮食和睡眠正常','领养人表示会按时喂食并定期回访','首次回访');
/*!40000 ALTER TABLE `visit` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-12-29 13:36:14
