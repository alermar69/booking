"""edit column password in users

Revision ID: cf54febd553f
Revises: b45b5fb5b6ff
Create Date: 2025-12-16 18:37:10.388632

"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "cf54febd553f"
down_revision: Union[str, Sequence[str], None] = "b45b5fb5b6ff"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "users", sa.Column("hashed_password", sa.String(length=100), nullable=False)
    )
    op.drop_column("users", "password")


def downgrade() -> None:
    op.add_column(
        "users",
        sa.Column(
            "password", sa.VARCHAR(length=100), autoincrement=False, nullable=False
        ),
    )
    op.drop_column("users", "hashed_password")
