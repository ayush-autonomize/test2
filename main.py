import asyncio
import threading

from genesis_common_utility.config.app_config import AppConfig
from genesis_common_utility.logger.logger import LoggerService
from genesis_common_utility.queue_connector.consumer import QueueConsumer
from httpServer import run_http_server

logger = LoggerService(__name__)

specific_configs = {
    "ENV": AppConfig.validators.non_empty_string,
    "KAFKA_BROKERS": AppConfig.validators.non_empty_string,
    "KAFKA_USERNAME": AppConfig.validators.non_empty_string,
    "KAFKA_PASSWORD": AppConfig.validators.non_empty_string,
    "KAFKA_TOPICS": AppConfig.validators.non_empty_string,
    "KAFKA_CONSUMER_GROUP": AppConfig.validators.non_empty_string,
}

AppConfig.register_configs(specific_configs)


class ErrorProcessor:
    def __init__(self) -> None:
        self.consumer = QueueConsumer()

    def start_consuming(self) -> None:
        logger.info("Starting Kafka consumer for topic ")
        try:
            asyncio.run(self.consumer.receive_messages())
        except KeyboardInterrupt:
            logger.info("Stopping Kafka consumer...")


if __name__ == "__main__":
    http_server_thread = threading.Thread(target=run_http_server)
    http_server_thread.daemon = True
    http_server_thread.start()

    processor = ErrorProcessor()
    processor.start_consuming()
