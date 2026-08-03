from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Numeric,
    ForeignKey,
)
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database.base import Base
from app.models.enums import BillingCycle, SubscriptionStatus


class Subscription(Base):

    __tablename__ = "subscriptions"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False
    )

    category_id = Column(
        Integer,
        ForeignKey("categories.id"),
        nullable=False
    )

    name = Column(
        String,
        nullable=False
    )

    price = Column(
        Numeric(10, 2),
        nullable=False
    )

    currency = Column(
        String,
        default="USD",
        nullable=False
    )

    billing_cycle = Column(
        String,
        nullable=False
    )

    status = Column(
        String,
        default="active",
        nullable=False
    )

    start_date = Column(
        DateTime,
        nullable=False
    )

    renewal_date = Column(
        DateTime,
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    user = relationship(
        "User",
        back_populates="subscriptions"
    )

    category = relationship(
    "Category",
    back_populates="subscriptions"
    )