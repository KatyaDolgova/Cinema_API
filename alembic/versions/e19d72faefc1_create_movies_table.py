"""create movies table

Revision ID: e19d72faefc1
Revises: 
Create Date: 2026-12-24 23:02:45.685045

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e19d72faefc1'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "movies",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("title", sa.Text, nullable=False),

    )


def downgrade() -> None:
    op.drop_table("movies")
