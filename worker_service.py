from genesis_common_utility.logger.logger import LoggerService
from genesis_common_utility.services.error_handling import ErrorHandlingService

logger = LoggerService(__name__)


class WorkerService:
    def __init__(self, raw_message: dict) -> None:
        logger.info("Worker Service initialized")
        self.message = raw_message
        self.error_processor = ErrorHandlingService()

    def start_processing(self) -> None:
        logger.info("Worker Service started processing")
        self.error_processor.process_error(self.message["head"], self.message["body"])
