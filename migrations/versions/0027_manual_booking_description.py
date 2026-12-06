"""Optionale Beschreibung für manuelle Buchungen.

Revision ID: 0027
Revises: 0026
"""

from alembic import op
import sqlalchemy as sa


revision = "0027"
down_revision = "0026"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "manual_bookings",
        sa.Column("description", sa.String(255), nullable=True),
    )


def downgrade():
    op.drop_column("manual_bookings", "description")
