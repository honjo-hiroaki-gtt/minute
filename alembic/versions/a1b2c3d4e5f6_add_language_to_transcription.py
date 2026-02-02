"""add_language_to_transcription

Revision ID: a1b2c3d4e5f6
Revises: 9d080ca9fe6c
Create Date: 2026-02-01 12:00:00.000000

"""

from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "a1b2c3d4e5f6"
down_revision: str | None = "9d080ca9fe6c"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column(
        "transcription",
        sa.Column("language", sa.String(), nullable=False, server_default="en-GB"),
    )


def downgrade() -> None:
    op.drop_column("transcription", "language")
