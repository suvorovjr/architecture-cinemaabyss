from datetime import UTC, datetime
from decimal import Decimal
from typing import Literal
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class EventResponseMeta[T: BaseModel](BaseModel):
    id: UUID
    type: str
    timestamp: datetime
    payload: T


class EventResponse(BaseModel):
    status: str = "success"
    partition: int
    offset: int
    event: EventResponseMeta


class EventHeaders(BaseModel, frozen=True):
    event_name: str
    event_version: int
    event_id: UUID = Field(default_factory=uuid4)
    occurred_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    source: str = "events-service"

    def to_kafka(self) -> dict[str, str]:
        return {k: str(v) for k, v in self.model_dump(mode="json").items()}


class EventMessage[T: BaseModel, H: EventHeaders](BaseModel):
    headers: H
    payload: T

    def to_response(self, partition: int, offset: int) -> EventResponse:
        return EventResponse(
            status="success",
            partition=partition,
            offset=offset,
            event=EventResponseMeta(
                id=self.headers.event_id,
                type=self.headers.event_name,
                timestamp=self.headers.occurred_at,
                payload=self.payload,
            ),
        )


# Movies schemas
class MovieSchema(BaseModel):
    movie_id: int
    title: str
    action: str
    user_id: int | None = None
    rating: float | None = None
    genres: list[str] | None = None
    descriptions: str | None = None


class MovieEventHeaders(EventHeaders, frozen=True):
    event_name: Literal["MovieEvent"] = "MovieEvent"
    event_version: int = 1


class MovieEventMessage(EventMessage[MovieSchema, MovieEventHeaders]):
    headers: MovieEventHeaders = Field(default_factory=MovieEventHeaders)


# User schemas
class UserSchema(BaseModel):
    user_id: int
    username: str | None = None
    email: str | None = None
    action: str
    timestamp: datetime


class UserEventHeaders(EventHeaders, frozen=True):
    event_name: Literal["UserEvent"] = "UserEvent"
    event_version: int = 1


class UserEventMessage(EventMessage[UserSchema, UserEventHeaders]):
    headers: UserEventHeaders = Field(default_factory=UserEventHeaders)


# Payment schemas
class PaymentSchema(BaseModel):
    payment_id: int
    user_id: int
    amount: Decimal
    status: str
    timestamp: datetime
    method_type: str | None = None


class PaymentEventHeaders(EventHeaders, frozen=True):
    event_name: Literal["PaymentEvent"] = "PaymentEvent"
    event_version: int = 1


class PaymentEventMessage(EventMessage[PaymentSchema, PaymentEventHeaders]):
    headers: PaymentEventHeaders = Field(default_factory=PaymentEventHeaders)
