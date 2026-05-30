"""Initial migration for Industrial Predictive Maintenance System

Revision ID: 001_initial_migration
Revises: 
Create Date: 2024-01-01 00:00:00.000000

"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects.sqlite import JSON

# revision identifiers, used by Alembic.
revision = '001_initial_migration'
down_revision = None
branch_labels = None
depends_on = None

def upgrade() -> None:
    """Create all tables"""
    
    # Create machines table
    op.create_table(
        'machines',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('machine_id', sa.String(50), nullable=False),
        sa.Column('name', sa.String(100), nullable=False),
        sa.Column('model', sa.String(50), nullable=True),
        sa.Column('manufacturer', sa.String(100), nullable=True),
        sa.Column('installation_date', sa.DateTime(), nullable=True),
        sa.Column('last_maintenance', sa.DateTime(), nullable=True),
        sa.Column('next_maintenance_due', sa.DateTime(), nullable=True),
        sa.Column('total_operating_hours', sa.Float(), nullable=True, server_default='0'),
        sa.Column('status', sa.String(20), nullable=True, server_default='ACTIVE'),
        sa.Column('is_active', sa.Boolean(), nullable=True, server_default='1'),
        sa.Column('created_at', sa.DateTime(), nullable=True, server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.Column('updated_at', sa.DateTime(), nullable=True, server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('machine_id')
    )
    op.create_index('idx_machines_machine_id', 'machines', ['machine_id'])
    
    # Create sensor_data table
    op.create_table(
        'sensor_data',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('machine_id', sa.String(50), nullable=False),
        sa.Column('timestamp', sa.DateTime(), nullable=False),
        sa.Column('temperature', sa.Float(), nullable=False),
        sa.Column('vibration', sa.Float(), nullable=False),
        sa.Column('pressure', sa.Float(), nullable=False),
        sa.Column('rpm', sa.Float(), nullable=False),
        sa.Column('status', sa.String(20), nullable=True, server_default='NORMAL'),
        sa.Column('created_at', sa.DateTime(), nullable=True, server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.ForeignKeyConstraint(['machine_id'], ['machines.machine_id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('idx_sensor_machine_timestamp', 'sensor_data', ['machine_id', 'timestamp'])
    op.create_index('idx_sensor_timestamp', 'sensor_data', ['timestamp'])
    
    # Create failure_events table
    op.create_table(
        'failure_events',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('machine_id', sa.String(50), nullable=False),
        sa.Column('timestamp', sa.DateTime(), nullable=False),
        sa.Column('failure_probability', sa.Float(), nullable=False),
        sa.Column('risk_level', sa.String(10), nullable=False),
        sa.Column('actual_failure_occurred', sa.Boolean(), nullable=True, server_default='0'),
        sa.Column('actual_failure_time', sa.DateTime(), nullable=True),
        sa.Column('sensor_data', JSON(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=True, server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.ForeignKeyConstraint(['machine_id'], ['machines.machine_id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('idx_failure_machine_timestamp', 'failure_events', ['machine_id', 'timestamp'])
    
    # Create anomaly_logs table
    op.create_table(
        'anomaly_logs',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('machine_id', sa.String(50), nullable=False),
        sa.Column('timestamp', sa.DateTime(), nullable=False),
        sa.Column('anomaly_score', sa.Float(), nullable=False),
        sa.Column('severity', sa.String(10), nullable=False),
        sa.Column('affected_sensors', sa.String(200), nullable=True),
        sa.Column('sensor_data', JSON(), nullable=True),
        sa.Column('is_resolved', sa.Boolean(), nullable=True, server_default='0'),
        sa.Column('resolved_at', sa.DateTime(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=True, server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.ForeignKeyConstraint(['machine_id'], ['machines.machine_id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('idx_anomaly_machine_timestamp', 'anomaly_logs', ['machine_id', 'timestamp'])
    
    # Create rul_predictions table
    op.create_table(
        'rul_predictions',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('machine_id', sa.String(50), nullable=False),
        sa.Column('current_cycle', sa.Integer(), nullable=False),
        sa.Column('estimated_rul', sa.Float(), nullable=False),
        sa.Column('confidence_lower', sa.Float(), nullable=False),
        sa.Column('confidence_upper', sa.Float(), nullable=False),
        sa.Column('maintenance_urgency', sa.String(10), nullable=False),
        sa.Column('features_used', sa.Integer(), nullable=True, server_default='0'),
        sa.Column('model_used', sa.String(50), nullable=True, server_default='XGBoost'),
        sa.Column('timestamp', sa.DateTime(), nullable=True, server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.ForeignKeyConstraint(['machine_id'], ['machines.machine_id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('idx_rul_machine_timestamp', 'rul_predictions', ['machine_id', 'timestamp'])
    
    # Create maintenance_logs table
    op.create_table(
        'maintenance_logs',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('machine_id', sa.String(50), nullable=False),
        sa.Column('maintenance_date', sa.DateTime(), nullable=False),
        sa.Column('maintenance_type', sa.String(50), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('cost', sa.Float(), nullable=True),
        sa.Column('technician_name', sa.String(100), nullable=True),
        sa.Column('parts_replaced', sa.Text(), nullable=True),
        sa.Column('next_maintenance_due', sa.DateTime(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=True, server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.ForeignKeyConstraint(['machine_id'], ['machines.machine_id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('idx_maintenance_date', 'maintenance_logs', ['maintenance_date'])
    
    # Create alerts table
    op.create_table(
        'alerts',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('machine_id', sa.String(50), nullable=False),
        sa.Column('alert_type', sa.String(50), nullable=False),
        sa.Column('severity', sa.String(10), nullable=False),
        sa.Column('message', sa.Text(), nullable=False),
        sa.Column('is_read', sa.Boolean(), nullable=True, server_default='0'),
        sa.Column('is_acknowledged', sa.Boolean(), nullable=True, server_default='0'),
        sa.Column('acknowledged_by', sa.String(100), nullable=True),
        sa.Column('acknowledged_at', sa.DateTime(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=True, server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.ForeignKeyConstraint(['machine_id'], ['machines.machine_id'], ),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('idx_alerts_created', 'alerts', ['created_at'])
    
    # Create model_performance table
    op.create_table(
        'model_performance',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('model_name', sa.String(50), nullable=False),
        sa.Column('model_version', sa.String(20), nullable=False),
        sa.Column('accuracy', sa.Float(), nullable=True),
        sa.Column('precision_score', sa.Float(), nullable=True),
        sa.Column('recall_score', sa.Float(), nullable=True),
        sa.Column('f1_score', sa.Float(), nullable=True),
        sa.Column('training_date', sa.DateTime(), nullable=True),
        sa.Column('training_samples', sa.Integer(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=True, server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.PrimaryKeyConstraint('id')
    )
    
    # Create user_activity table
    op.create_table(
        'user_activity',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.String(50), nullable=True),
        sa.Column('action', sa.String(100), nullable=False),
        sa.Column('details', JSON(), nullable=True),
        sa.Column('ip_address', sa.String(45), nullable=True),
        sa.Column('user_agent', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=True, server_default=sa.text('CURRENT_TIMESTAMP')),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('idx_user_activity_created', 'user_activity', ['created_at'])

def downgrade() -> None:
    """Drop all tables"""
    op.drop_table('user_activity')
    op.drop_table('model_performance')
    op.drop_table('alerts')
    op.drop_table('maintenance_logs')
    op.drop_table('rul_predictions')
    op.drop_table('anomaly_logs')
    op.drop_table('failure_events')
    op.drop_table('sensor_data')
    op.drop_table('machines')