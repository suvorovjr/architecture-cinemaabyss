import logging

from faststream.kafka.fastapi import KafkaMessage, KafkaRouter

from src.config import settings
from src.presentation.schemas import MovieSchema, PaymentSchema, UserSchema

logger = logging.getLogger(__name__)
router = KafkaRouter(settings.kafka.kafka_brokers)


@router.subscriber(settings.kafka.movie_event_topic)
async def movies_subscriber(msg: KafkaMessage, movie: MovieSchema):
    logger.info(msg.headers)
    logger.info(movie)


@router.subscriber(settings.kafka.user_event_topic)
async def user_subscriber(msg: KafkaMessage, user: UserSchema):
    logger.info(msg.headers)
    logger.info(user)


@router.subscriber(settings.kafka.payment_event_topic)
async def payment_subscriber(msg: KafkaMessage, payment: PaymentSchema):
    logger.info(msg.headers)
    logger.info(payment)
