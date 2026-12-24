"""create showtimes table

Revision ID: c49f91b460fd
Revises: e19d72faefc1
Create Date: 2026-12-24 23:39:48.460180

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c49f91b460fd'
down_revision: Union[str, Sequence[str], None] = 'e19d72faefc1'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "showtimes",
        sa.Column("id",sa.Integer(),primary_key=True),
        sa.Column("movie_id",
                  sa.Integer(),
                  sa.ForeignKey("movies.id"),
                  nullable=False,
                  ),
        sa.Column("starts_at", sa.DateTime(timezone=False), nullable=False),
    )


def downgrade() -> None:
    op.drop_table("showtimes")
