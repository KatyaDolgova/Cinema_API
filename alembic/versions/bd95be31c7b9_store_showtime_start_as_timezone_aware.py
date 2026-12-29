"""store showtime start as timezone aware

Revision ID: bd95be31c7b9
Revises: 5fd5ce78fb37
Create Date: 2026-12-26 22:08:52.245070

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'bd95be31c7b9'
down_revision: Union[str, Sequence[str], None] = '5fd5ce78fb37'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.alter_column(
        "showtimes",
        "starts_at",
        existing_type=sa.DateTime(timezone=False),
        type_=sa.DateTime(timezone=True),
        existing_nullable=False,
        postgresql_using = "starts_at AT TIME ZONE 'Europe/Moscow'",
    )


def downgrade() -> None:
    op.alter_column(
        "showtimes",
        "starts_at",
        existing_type=sa.DateTime(timezone=True),
            type_=sa.DateTime(timezone=False),
            existing_nullable=False,
            postgresql_using="starts_at AT TIME ZONE 'Europe/Moscow'",
        )
