"""create tickets history table.

Revision ID: 0d8438ecff3b
Revises: 7baa0521eb1a
Create Date: 2026-12-22 11:33:00.555351

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql
import sqlmodel

# revision identifiers, used by Alembic.
revision: str = '0d8438ecff3b'
down_revision: Union[str, Sequence[str], None] = '7baa0521eb1a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'tickets_history',
        sa.Column('id', sa.Uuid(), nullable=False),
        sa.Column('created_at', sqlmodel.sql.sqltypes.UTCDateTime(), nullable=False),
        sa.Column('updated_at', sqlmodel.sql.sqltypes.UTCDateTime(), nullable=False),
        sa.Column('ticket_id', sa.Uuid(), nullable=False),
        sa.Column('user_id', sa.Uuid(), nullable=False),
        sa.Column('changes', postgresql.JSONB(astext_type=sa.Text()), nullable=False),

        sa.ForeignKeyConstraint(
            ['ticket_id'],
            ['tickets.id'],
            name='fk_tickets_history_ticket_id_tickets'
        ),
        sa.ForeignKeyConstraint(
            ['user_id'],
            ['users.id'],
            name='fk_tickets_history_user_id_users'
        ),
        sa.PrimaryKeyConstraint('id', name='pk_tickets_history')
    )

    op.add_column('files', sa.Column('ticket_id', sa.Uuid(), nullable=False))
    op.add_column('files', sa.Column('uploaded_by_id', sa.Uuid(), nullable=False))

    op.create_foreign_key(
        'fk_files_ticket_id_tickets',
        'files',
        'tickets',
        ['ticket_id'],
        ['id']
    )

    op.create_foreign_key(
        'fk_files_uploaded_by_id_users',
        'files',
        'users',
        ['uploaded_by_id'],
        ['id']
    )


def downgrade() -> None:
    op.drop_constraint(
        'fk_files_uploaded_by_id_users',
        'files',
        type_='foreignkey'
    )

    op.drop_constraint(
        'fk_files_ticket_id_tickets',
        'files',
        type_='foreignkey'
    )

    op.drop_column('files', 'uploaded_by_id')
    op.drop_column('files', 'ticket_id')

    op.drop_table('tickets_history')
