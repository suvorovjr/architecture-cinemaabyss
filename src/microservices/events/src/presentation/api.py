from fastapi import status
from faststream.kafka.fastapi import KafkaRouter

from src.config import settings
from src.presentation.schemas import (
    MovieEventMessage,
    MovieSchema,
    PaymentEventMessage,
    PaymentSchema,
    UserEventMessage,
    UserSchema,
)

router = KafkaRouter(settings.kafka.kafka_brokers, prefix="/api/events")


@router.get("/health")
async def health() -> dict[str, bool]:
    return {"status": True}


@router.post("/movie", status_code=status.HTTP_201_CREATED)
async def create_movie_event(movie: MovieSchema):
    msg = MovieEventMessage(payload=movie)
    meta = await router.broker.publish(
        msg.payload,
        topic=settings.kafka.movie_event_topic,
        key=str(movie.movie_id).encode(),
        headers=msg.headers.to_kafka(),
    )
    return msg.to_response(meta.partition, meta.offset)


@router.post("/user", status_code=status.HTTP_201_CREATED)
async def create_user_event(user: UserSchema):
    msg = UserEventMessage(payload=user)
    meta = await router.broker.publish(
        msg.payload,
        topic=settings.kafka.user_event_topic,
        key=str(user.user_id).encode(),
        headers=msg.headers.to_kafka(),
    )
    return msg.to_response(meta.partition, meta.offset)


@router.post("/payment", status_code=status.HTTP_201_CREATED)
async def create_payment_event(payment: PaymentSchema):
    msg = PaymentEventMessage(payload=payment)
    meta = await router.broker.publish(
        msg.payload,
        topic=settings.kafka.payment_event_topic,
        key=str(payment.payment_id).encode(),
        headers=msg.headers.to_kafka(),
    )
    return msg.to_response(meta.partition, meta.offset)
