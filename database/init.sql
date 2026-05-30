-- Industrial Predictive Maintenance Database Schema
-- Initial schema creation script

-- =====================================================
-- 1. MACHINES TABLE
-- =====================================================
CREATE TABLE IF NOT EXISTS machines (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    machine_id VARCHAR(50) NOT NULL UNIQUE,
    name VARCHAR(100) NOT NULL,
    model VARCHAR(50),
    manufacturer VARCHAR(100),
    installation_date DATETIME,
    last_maintenance DATETIME,
    next_maintenance_due DATETIME,
    total_operating_hours FLOAT DEFAULT 0,
    status VARCHAR(20) DEFAULT 'ACTIVE',
    is_active BOOLEAN DEFAULT 1,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================
-- 2. SENSOR DATA TABLE
-- =====================================================
CREATE TABLE IF NOT EXISTS sensor_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    machine_id VARCHAR(50) NOT NULL,
    timestamp DATETIME NOT NULL,
    temperature FLOAT NOT NULL,
    vibration FLOAT NOT NULL,
    pressure FLOAT NOT NULL,
    rpm FLOAT NOT NULL,
    status VARCHAR(20) DEFAULT 'NORMAL',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (machine_id) REFERENCES machines(machine_id),
    INDEX idx_machine_timestamp (machine_id, timestamp),
    INDEX idx_timestamp (timestamp)
);

-- =====================================================
-- 3. FAILURE EVENTS TABLE
-- =====================================================
CREATE TABLE IF NOT EXISTS failure_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    machine_id VARCHAR(50) NOT NULL,
    timestamp DATETIME NOT NULL,
    failure_probability FLOAT NOT NULL,
    risk_level VARCHAR(10) NOT NULL,
    actual_failure_occurred BOOLEAN DEFAULT 0,
    actual_failure_time DATETIME,
    sensor_data JSON,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (machine_id) REFERENCES machines(machine_id),
    INDEX idx_machine_failure (machine_id, timestamp)
);

-- =====================================================
-- 4. ANOMALY LOGS TABLE
-- =====================================================
CREATE TABLE IF NOT EXISTS anomaly_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    machine_id VARCHAR(50) NOT NULL,
    timestamp DATETIME NOT NULL,
    anomaly_score FLOAT NOT NULL,
    severity VARCHAR(10) NOT NULL,
    affected_sensors VARCHAR(200),
    sensor_data JSON,
    is_resolved BOOLEAN DEFAULT 0,
    resolved_at DATETIME,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (machine_id) REFERENCES machines(machine_id),
    INDEX idx_machine_anomaly (machine_id, timestamp)
);

-- =====================================================
-- 5. RUL PREDICTIONS TABLE
-- =====================================================
CREATE TABLE IF NOT EXISTS rul_predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    machine_id VARCHAR(50) NOT NULL,
    current_cycle INTEGER NOT NULL,
    estimated_rul FLOAT NOT NULL,
    confidence_lower FLOAT NOT NULL,
    confidence_upper FLOAT NOT NULL,
    maintenance_urgency VARCHAR(10) NOT NULL,
    features_used INTEGER DEFAULT 0,
    model_used VARCHAR(50) DEFAULT 'XGBoost',
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (machine_id) REFERENCES machines(machine_id),
    INDEX idx_machine_rul (machine_id, timestamp)
);

-- =====================================================
-- 6. MAINTENANCE_LOGS TABLE
-- =====================================================
CREATE TABLE IF NOT EXISTS maintenance_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    machine_id VARCHAR(50) NOT NULL,
    maintenance_date DATETIME NOT NULL,
    maintenance_type VARCHAR(50) NOT NULL,
    description TEXT,
    cost FLOAT,
    technician_name VARCHAR(100),
    parts_replaced TEXT,
    next_maintenance_due DATETIME,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (machine_id) REFERENCES machines(machine_id),
    INDEX idx_maintenance_date (maintenance_date)
);

-- =====================================================
-- 7. ALERTS TABLE
-- =====================================================
CREATE TABLE IF NOT EXISTS alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    machine_id VARCHAR(50) NOT NULL,
    alert_type VARCHAR(50) NOT NULL,
    severity VARCHAR(10) NOT NULL,
    message TEXT NOT NULL,
    is_read BOOLEAN DEFAULT 0,
    is_acknowledged BOOLEAN DEFAULT 0,
    acknowledged_by VARCHAR(100),
    acknowledged_at DATETIME,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (machine_id) REFERENCES machines(machine_id),
    INDEX idx_alerts_created (created_at)
);

-- =====================================================
-- 8. MODEL_PERFORMANCE TABLE
-- =====================================================
CREATE TABLE IF NOT EXISTS model_performance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    model_name VARCHAR(50) NOT NULL,
    model_version VARCHAR(20) NOT NULL,
    accuracy FLOAT,
    precision_score FLOAT,
    recall_score FLOAT,
    f1_score FLOAT,
    training_date DATETIME,
    training_samples INTEGER,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================
-- 9. USER_ACTIVITY TABLE
-- =====================================================
CREATE TABLE IF NOT EXISTS user_activity (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id VARCHAR(50),
    action VARCHAR(100) NOT NULL,
    details JSON,
    ip_address VARCHAR(45),
    user_agent TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_user_activity (created_at)
);

-- =====================================================
-- CREATE INDEXES FOR PERFORMANCE
-- =====================================================
CREATE INDEX IF NOT EXISTS idx_sensor_machine ON sensor_data(machine_id);
CREATE INDEX IF NOT EXISTS idx_sensor_timestamp ON sensor_data(timestamp);
CREATE INDEX IF NOT EXISTS idx_failure_machine ON failure_events(machine_id);
CREATE INDEX IF NOT EXISTS idx_anomaly_machine ON anomaly_logs(machine_id);
CREATE INDEX IF NOT EXISTS idx_rul_machine ON rul_predictions(machine_id);
CREATE INDEX IF NOT EXISTS idx_maintenance_machine ON maintenance_logs(machine_id);
CREATE INDEX IF NOT EXISTS idx_alerts_machine ON alerts(machine_id);

-- =====================================================
-- CREATE TRIGGERS
-- =====================================================

-- Update updated_at timestamp for machines
CREATE TRIGGER IF NOT EXISTS update_machines_timestamp 
AFTER UPDATE ON machines
BEGIN
    UPDATE machines SET updated_at = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;

-- Auto-update next maintenance due when maintenance is logged
CREATE TRIGGER IF NOT EXISTS update_next_maintenance
AFTER INSERT ON maintenance_logs
BEGIN
    UPDATE machines 
    SET last_maintenance = NEW.maintenance_date,
        next_maintenance_due = DATE(NEW.maintenance_date, '+30 days')
    WHERE machine_id = NEW.machine_id;
END;

-- =====================================================
-- CREATE VIEWS FOR ANALYTICS
-- =====================================================

-- Machine Health Dashboard View
CREATE VIEW IF NOT EXISTS v_machine_health_dashboard AS
SELECT 
    m.machine_id,
    m.name,
    m.model,
    m.status,
    m.total_operating_hours,
    (SELECT AVG(failure_probability) FROM failure_events WHERE machine_id = m.machine_id AND timestamp >= datetime('now', '-7 days')) as avg_failure_probability,
    (SELECT COUNT(*) FROM anomaly_logs WHERE machine_id = m.machine_id AND timestamp >= datetime('now', '-7 days')) as anomaly_count_7d,
    (SELECT estimated_rul FROM rul_predictions WHERE machine_id = m.machine_id ORDER BY timestamp DESC LIMIT 1) as latest_rul
FROM machines m
WHERE m.is_active = 1;

-- Daily Summary View
CREATE VIEW IF NOT EXISTS v_daily_summary AS
SELECT 
    DATE(timestamp) as date,
    COUNT(DISTINCT machine_id) as active_machines,
    COUNT(*) as total_readings,
    AVG(temperature) as avg_temperature,
    AVG(vibration) as avg_vibration,
    AVG(pressure) as avg_pressure,
    AVG(rpm) as avg_rpm
FROM sensor_data
GROUP BY DATE(timestamp);