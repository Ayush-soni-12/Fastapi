"""create a phone_no column for user table

Revision ID: ffbe38b4a81a
Revises: 
Create Date: 2025-12-26 22:13:38.503089

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ffbe38b4a81a'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('users',sa.Column('phone_no',sa.String(20),nullable=True))
    pass


def downgrade() -> None:
    op.drop_column('users','phone_no')
    pass
