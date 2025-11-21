import time
import psutil
import logging
from typing import Dict, Any
from confluent_kafka.admin import AdminClient
from confluent_kafka import Consumer, KafkaError, KafkaException
from utils.helpers import format_uptime
from contextlib import contextmanager
import os
from dotenv import load_dotenv

load_dotenv(override=True)

logger = logging.getLogger(__name__)

class HealthService:
    def __init__(self, start_time: float):
        self.start_time = start_time

        self._kafka_config = {
            'bootstrap.servers': os.getenv("KAFKA_BROKERS"),
            'group.id': os.getenv("KAFKA_CONSUMER_GROUP"),
            'security.protocol': 'SASL_SSL',  # Add SSL configuration
            'sasl.mechanisms': 'PLAIN',
            'sasl.username': os.getenv("KAFKA_USERNAME"),  # Add to AppConfig
            'sasl.password': os.getenv("KAFKA_PASSWORD"),  # Add to AppConfig
            # 'ssl.ca.location': AppConfig.KAFKA_CA_CERT,  # Optional: path to CA certificate
            'client.id': 'health-check-client',
            'socket.timeout.ms': 10000,  # 10 seconds timeout
            'request.timeout.ms': 15000,
            'metadata.max.age.ms': 10000,
            'receive.message.max.bytes': 100000000 
        }


    @contextmanager
    def _create_kafka_consumer(self):
        consumer = Consumer(self._kafka_config)
        try:
            yield consumer
        finally:
            consumer.close()

    def check_system_health(self) -> Dict[str, Any]:
        try:
            process = psutil.Process()
            memory = process.memory_info()
            uptime = format_uptime(time.time() - self.start_time)
            health_info = {
                "status": "up",
                "service": "Backend Service",
                "uptime": uptime,
                "memory": {
                    "rss": f"{memory.rss / (1024 * 1024):.2f} MB",
                    "vms": f"{memory.vms / (1024 * 1024):.2f} MB",
                    "percent": f"{process.memory_percent():.1f}%",
                },
                "cpu": {
                    "percent": f"{process.cpu_percent(interval=0.1):.1f}%",
                    "threads": process.num_threads(),
                }
            }
            return health_info
        except Exception as e:
            logger.error(f"System health check failed: {str(e)}", exc_info=True)
            return {
                "status": "down",
                "error": "System health check failed",
                "details": str(e)
            }
    

    def check_kafka_health(self) -> Dict[str, Any]:
        start_time = time.time()
        kafka_topic = os.getenv("KAFKA_TOPICS")
        consumer_group_status = "down"
        
        try:
            
            admin_client = AdminClient(self._kafka_config)
            metadata = admin_client.list_topics(timeout=10)
            
            topics_available = list(metadata.topics.keys())
            logger.info(f"Available topics: {topics_available}")
            
            missing_topics = [topic for topic in [kafka_topic] if topic not in topics_available]
            
            with self._create_kafka_consumer() as consumer:
                consumer.subscribe([kafka_topic])
                consumer.poll(timeout=5.0)
                consumer_group_status = "up"
            
            response_time = round((time.time() - start_time) * 1000)
            
            health_status = {
                "responseTime": f"{response_time}ms",
                "broker": os.getenv("KAFKA_BROKERS"),
                "topics": {
                    "configured": [kafka_topic],
                    "available": topics_available,
                },
                "consumerGroup": {
                    "id": os.getenv("KAFKA_CONSUMER_GROUP"),
                    "status": consumer_group_status,
                }
            }

            return {
                "status": "up" if not missing_topics else "down",
                "details": health_status
            }

        except KafkaException as e:
            logger.error(f"Kafka Exception during health check: {str(e)}", exc_info=True)
            return {
                "status": "down",
                "error": str(e),
                "details": {
                    "broker": os.getenv("KAFKA_BROKERS"),
                    "error_code": e.args[0].code() if e.args else None,
                    "consumer_group_status": consumer_group_status
                }
            }
        except Exception as e:
            logger.error(f"Unexpected error during Kafka health check: {str(e)}", exc_info=True)
            return {
                "status": "down",
                "error": str(e),
                "details": {
                    "broker": os.getenv("KAFKA_BROKERS"),
                    "consumer_group_status": consumer_group_status
                }
            }