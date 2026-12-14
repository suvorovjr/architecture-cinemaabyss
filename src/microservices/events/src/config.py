from pydantic_settings import BaseSettings, SettingsConfigDict


class KafkaSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    kafka_brokers: str = "kafka:9092"
    movie_event_topic: str = "movie-events"
    user_event_topic: str = "user-events"
    payment_event_topic: str = "payment-events"


class Settings:
    kafka: KafkaSettings = KafkaSettings()


settings = Settings()
