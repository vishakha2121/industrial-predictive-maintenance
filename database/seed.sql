-- Seed data for Industrial Predictive Maintenance System
-- =====================================================
-- Database Seeding Script
-- =====================================================

-- =====================================================
-- INSERT MACHINES
-- =====================================================
INSERT OR IGNORE INTO machines (machine_id, name, model, manufacturer, installation_date, last_maintenance, total_operating_hours, status) VALUES
('M-001', 'CNC Lathe Machine', 'CNC-5000', 'Haas Automation', '2023-01-15', '2024-11-01', 3450, 'ACTIVE'),
('M-002', 'Milling Machine', 'VM-3000', 'DMG Mori', '2023-03-20', '2024-10-15', 2890, 'ACTIVE'),
('M-003', 'Press Machine', 'HP-200', 'Schuler Group', '2023-06-10', '2024-11-10', 2100, 'ACTIVE'),
('M-004', 'Grinding Machine', 'G-150', 'Okamoto', '2023-08-05', '2024-10-20', 1670, 'MAINTENANCE'),
('M-005', 'Drilling Machine', 'D-100', 'Mazak', '2023-10-12', '2024-11-05', 890, 'ACTIVE');

-- =====================================================
-- INSERT SENSOR DATA (Last 7 days simulation)
-- =====================================================

-- Machine M-001 (Normal operation with slight degradation)
INSERT INTO sensor_data (machine_id, timestamp, temperature, vibration, pressure, rpm, status) VALUES
('M-001', datetime('now', '-7 days', '+2 hours'), 74.5, 0.42, 101.2, 1498, 'NORMAL'),
('M-001', datetime('now', '-7 days', '+4 hours'), 75.2, 0.44, 101.3, 1502, 'NORMAL'),
('M-001', datetime('now', '-7 days', '+6 hours'), 76.1, 0.46, 101.1, 1505, 'NORMAL'),
('M-001', datetime('now', '-6 days', '+2 hours'), 75.8, 0.45, 101.4, 1500, 'NORMAL'),
('M-001', datetime('now', '-6 days', '+4 hours'), 76.5, 0.48, 101.2, 1503, 'NORMAL'),
('M-001', datetime('now', '-6 days', '+6 hours'), 77.2, 0.51, 101.0, 1510, 'WARNING'),
('M-001', datetime('now', '-5 days', '+2 hours'), 76.9, 0.52, 101.3, 1508, 'WARNING'),
('M-001', datetime('now', '-5 days', '+4 hours'), 77.5, 0.55, 101.1, 1512, 'WARNING'),
('M-001', datetime('now', '-5 days', '+6 hours'), 78.1, 0.58, 100.9, 1515, 'WARNING'),
('M-001', datetime('now', '-4 days', '+2 hours'), 77.8, 0.56, 101.2, 1513, 'WARNING'),
('M-001', datetime('now', '-4 days', '+4 hours'), 78.5, 0.60, 101.0, 1518, 'WARNING'),
('M-001', datetime('now', '-4 days', '+6 hours'), 79.2, 0.63, 100.8, 1520, 'WARNING'),
('M-001', datetime('now', '-3 days', '+2 hours'), 78.9, 0.62, 101.1, 1519, 'WARNING'),
('M-001', datetime('now', '-3 days', '+4 hours'), 79.5, 0.65, 100.9, 1522, 'CRITICAL'),
('M-001', datetime('now', '-3 days', '+6 hours'), 80.1, 0.68, 100.7, 1525, 'CRITICAL'),
('M-001', datetime('now', '-2 days', '+2 hours'), 79.8, 0.66, 101.0, 1523, 'CRITICAL'),
('M-001', datetime('now', '-2 days', '+4 hours'), 80.5, 0.70, 100.8, 1528, 'CRITICAL'),
('M-001', datetime('now', '-2 days', '+6 hours'), 81.2, 0.73, 100.6, 1530, 'CRITICAL'),
('M-001', datetime('now', '-1 days', '+2 hours'), 80.9, 0.71, 100.9, 1527, 'CRITICAL'),
('M-001', datetime('now', '-1 days', '+4 hours'), 81.5, 0.75, 100.7, 1532, 'CRITICAL'),
('M-001', datetime('now', '-1 days', '+6 hours'), 82.1, 0.78, 100.5, 1535, 'CRITICAL'),
('M-001', datetime('now', 'today', '+2 hours'), 81.8, 0.76, 100.8, 1533, 'CRITICAL'),
('M-001', datetime('now', 'today', '+4 hours'), 82.5, 0.80, 100.6, 1538, 'CRITICAL'),
('M-001', datetime('now', 'today', '+6 hours'), 83.2, 0.83, 100.4, 1540, 'CRITICAL');

-- Machine M-002 (Healthy operation)
INSERT INTO sensor_data (machine_id, timestamp, temperature, vibration, pressure, rpm, status) VALUES
('M-002', datetime('now', '-7 days', '+2 hours'), 73.5, 0.38, 101.5, 1495, 'NORMAL'),
('M-002', datetime('now', '-7 days', '+4 hours'), 73.8, 0.39, 101.6, 1498, 'NORMAL'),
('M-002', datetime('now', '-6 days', '+2 hours'), 74.0, 0.40, 101.4, 1500, 'NORMAL'),
('M-002', datetime('now', '-6 days', '+4 hours'), 73.9, 0.38, 101.5, 1497, 'NORMAL'),
('M-002', datetime('now', '-5 days', '+2 hours'), 74.2, 0.41, 101.3, 1502, 'NORMAL'),
('M-002', datetime('now', '-5 days', '+4 hours'), 73.8, 0.39, 101.6, 1499, 'NORMAL'),
('M-002', datetime('now', '-4 days', '+2 hours'), 74.1, 0.40, 101.4, 1501, 'NORMAL'),
('M-002', datetime('now', '-4 days', '+4 hours'), 73.7, 0.38, 101.5, 1496, 'NORMAL'),
('M-002', datetime('now', '-3 days', '+2 hours'), 74.3, 0.42, 101.3, 1503, 'NORMAL'),
('M-002', datetime('now', '-3 days', '+4 hours'), 73.9, 0.39, 101.6, 1498, 'NORMAL'),
('M-002', datetime('now', '-2 days', '+2 hours'), 74.0, 0.40, 101.5, 1500, 'NORMAL'),
('M-002', datetime('now', '-2 days', '+4 hours'), 73.8, 0.38, 101.4, 1497, 'NORMAL'),
('M-002', datetime('now', '-1 days', '+2 hours'), 74.2, 0.41, 101.3, 1502, 'NORMAL'),
('M-002', datetime('now', '-1 days', '+4 hours'), 73.9, 0.39, 101.6, 1499, 'NORMAL'),
('M-002', datetime('now', 'today', '+2 hours'), 74.1, 0.40, 101.5, 1501, 'NORMAL'),
('M-002', datetime('now', 'today', '+4 hours'), 73.8, 0.38, 101.4, 1498, 'NORMAL');

-- =====================================================
-- INSERT FAILURE EVENTS
-- =====================================================
INSERT INTO failure_events (machine_id, timestamp, failure_probability, risk_level, actual_failure_occurred, sensor_data) VALUES
('M-001', datetime('now', '-5 days'), 0.45, 'MEDIUM', 0, '{"temperature": 76.5, "vibration": 0.48, "pressure": 101.2, "rpm": 1510}'),
('M-001', datetime('now', '-3 days'), 0.68, 'HIGH', 0, '{"temperature": 79.5, "vibration": 0.65, "pressure": 100.9, "rpm": 1522}'),
('M-001', datetime('now', '-1 days'), 0.85, 'HIGH', 0, '{"temperature": 81.5, "vibration": 0.75, "pressure": 100.7, "rpm": 1532}'),
('M-001', datetime('now', 'today'), 0.92, 'HIGH', 0, '{"temperature": 82.5, "vibration": 0.80, "pressure": 100.6, "rpm": 1538}'),
('M-003', datetime('now', '-4 days'), 0.32, 'LOW', 0, '{"temperature": 75.2, "vibration": 0.44, "pressure": 101.3, "rpm": 1505}'),
('M-003', datetime('now', '-2 days'), 0.48, 'MEDIUM', 0, '{"temperature": 76.8, "vibration": 0.52, "pressure": 101.0, "rpm": 1515}');

-- =====================================================
-- INSERT ANOMALY LOGS
-- =====================================================
INSERT INTO anomaly_logs (machine_id, timestamp, anomaly_score, severity, affected_sensors, is_resolved) VALUES
('M-001', datetime('now', '-5 days', '+6 hours'), 0.52, 'MEDIUM', 'temperature,vibration', 1),
('M-001', datetime('now', '-4 days', '+4 hours'), 0.65, 'HIGH', 'temperature,vibration', 1),
('M-001', datetime('now', '-3 days', '+2 hours'), 0.71, 'HIGH', 'temperature,vibration,pressure', 1),
('M-001', datetime('now', '-2 days', '+6 hours'), 0.78, 'HIGH', 'temperature,vibration', 0),
('M-001', datetime('now', '-1 days', '+4 hours'), 0.85, 'CRITICAL', 'temperature,vibration,pressure,rpm', 0),
('M-001', datetime('now', 'today', '+2 hours'), 0.88, 'CRITICAL', 'temperature,vibration', 0),
('M-003', datetime('now', '-3 days', '+4 hours'), 0.45, 'MEDIUM', 'vibration', 1),
('M-003', datetime('now', '-1 days', '+6 hours'), 0.58, 'HIGH', 'vibration,temperature', 0);

-- =====================================================
-- INSERT RUL PREDICTIONS
-- =====================================================
INSERT INTO rul_predictions (machine_id, current_cycle, estimated_rul, confidence_lower, confidence_upper, maintenance_urgency, model_used) VALUES
('M-001', 3450, 142, 128, 156, 'MEDIUM', 'XGBoost'),
('M-001', 3500, 128, 112, 144, 'HIGH', 'LSTM'),
('M-001', 3550, 110, 95, 125, 'HIGH', 'XGBoost'),
('M-001', 3600, 85, 72, 98, 'CRITICAL', 'LSTM'),
('M-002', 2890, 320, 290, 350, 'LOW', 'XGBoost'),
('M-002', 2950, 305, 275, 335, 'LOW', 'LSTM'),
('M-003', 2100, 185, 165, 205, 'MEDIUM', 'XGBoost'),
('M-003', 2150, 168, 148, 188, 'MEDIUM', 'LSTM'),
('M-004', 1670, 95, 80, 110, 'HIGH', 'XGBoost'),
('M-005', 890, 420, 390, 450, 'LOW', 'XGBoost');

-- =====================================================
-- INSERT MAINTENANCE LOGS
-- =====================================================
INSERT INTO maintenance_logs (machine_id, maintenance_date, maintenance_type, description, cost, technician_name, parts_replaced) VALUES
('M-001', '2024-11-01 10:00:00', 'PREVENTIVE', 'Routine maintenance and calibration', 2500.00, 'John Smith', 'Filters, Lubricants'),
('M-002', '2024-10-15 14:30:00', 'PREVENTIVE', 'Scheduled maintenance', 2200.00, 'Sarah Johnson', 'Belts, Filters'),
('M-003', '2024-11-10 09:00:00', 'CORRECTIVE', 'Vibration issue resolved', 3500.00, 'Mike Wilson', 'Bearings, Shaft'),
('M-004', '2024-10-20 11:00:00', 'PREVENTIVE', 'Major overhaul', 5800.00, 'John Smith', 'Multiple parts'),
('M-001', '2024-10-01 13:00:00', 'EMERGENCY', 'Emergency repair due to overheating', 4200.00, 'David Brown', 'Cooling system parts');

-- =====================================================
-- INSERT ALERTS
-- =====================================================
INSERT INTO alerts (machine_id, alert_type, severity, message, is_read, is_acknowledged, acknowledged_by) VALUES
('M-001', 'HIGH_TEMPERATURE', 'HIGH', 'Temperature exceeding threshold (82.5°C)', 0, 0, NULL),
('M-001', 'HIGH_VIBRATION', 'HIGH', 'Vibration level critical (0.80 mm/s)', 0, 0, NULL),
('M-003', 'MEDIUM_VIBRATION', 'MEDIUM', 'Vibration above normal range', 1, 1, 'admin'),
('M-001', 'RUL_CRITICAL', 'CRITICAL', 'RUL below 100 hours! Immediate maintenance required', 0, 0, NULL),
('M-004', 'MAINTENANCE_DUE', 'MEDIUM', 'Scheduled maintenance due in 5 days', 1, 1, 'technician');

-- =====================================================
-- INSERT MODEL PERFORMANCE RECORDS
-- =====================================================
INSERT INTO model_performance (model_name, model_version, accuracy, precision_score, recall_score, f1_score, training_date, training_samples) VALUES
('XGBoost_Failure', '1.0.0', 0.942, 0.938, 0.945, 0.941, '2024-10-01', 15000),
('LSTM_RUL', '1.0.0', 0.891, 0.885, 0.892, 0.888, '2024-10-05', 12000),
('Isolation_Forest', '1.0.0', 0.923, 0.915, 0.928, 0.921, '2024-10-10', 18000),
('Prophet_Forecast', '1.0.0', 0.867, 0.862, 0.870, 0.866, '2024-10-12', 8000);

-- =====================================================
-- INSERT USER ACTIVITY
-- =====================================================
INSERT INTO user_activity (user_id, action, details, ip_address) VALUES
('admin', 'LOGIN', '{"method": "password"}', '192.168.1.100'),
('admin', 'VIEW_DASHBOARD', '{"duration": 300}', '192.168.1.100'),
('admin', 'PREDICTION_REQUEST', '{"machine_id": "M-001"}', '192.168.1.100'),
('technician', 'LOGIN', '{"method": "password"}', '192.168.1.101'),
('technician', 'VIEW_MAINTENANCE', '{"machine_id": "M-001"}', '192.168.1.101'),
('technician', 'UPDATE_ALERT', '{"alert_id": 3, "action": "acknowledge"}', '192.168.1.101'),
('admin', 'EXPORT_REPORT', '{"report_type": "monthly", "format": "pdf"}', '192.168.1.100'),
('admin', 'SIMULATION_START', '{"machine_id": "SIM-001", "duration": 3600}', '192.168.1.100'),
('viewer', 'LOGIN', '{"method": "oauth"}', '192.168.1.102');

-- =====================================================
-- UPDATE MACHINE STATISTICS (Based on sensor data)
-- =====================================================
UPDATE machines SET 
    total_operating_hours = total_operating_hours + 24,
    status = CASE 
        WHEN machine_id = 'M-001' THEN 'WARNING'
        WHEN machine_id = 'M-004' THEN 'MAINTENANCE'
        ELSE 'ACTIVE'
    END
WHERE is_active = 1;

-- =====================================================
-- VERIFY DATA COUNTS
-- =====================================================
SELECT 'Machines: ' || COUNT(*) as count FROM machines
UNION ALL
SELECT 'Sensor Data: ' || COUNT(*) FROM sensor_data
UNION ALL
SELECT 'Failure Events: ' || COUNT(*) FROM failure_events
UNION ALL
SELECT 'Anomaly Logs: ' || COUNT(*) FROM anomaly_logs
UNION ALL
SELECT 'RUL Predictions: ' || COUNT(*) FROM rul_predictions
UNION ALL
SELECT 'Maintenance Logs: ' || COUNT(*) FROM maintenance_logs
UNION ALL
SELECT 'Alerts: ' || COUNT(*) FROM alerts
UNION ALL
SELECT 'Model Performance: ' || COUNT(*) FROM model_performance
UNION ALL
SELECT 'User Activity: ' || COUNT(*) FROM user_activity;

-- =====================================================
-- CREATE SUMMARIES FOR REPORTING
-- =====================================================

-- Weekly Health Summary View
DROP VIEW IF EXISTS v_weekly_health_summary;
CREATE VIEW v_weekly_health_summary AS
SELECT 
    strftime('%Y-W%W', timestamp) as week,
    machine_id,
    AVG(temperature) as avg_temp,
    AVG(vibration) as avg_vib,
    AVG(pressure) as avg_pressure,
    AVG(rpm) as avg_rpm,
    COUNT(CASE WHEN status = 'CRITICAL' THEN 1 END) as critical_readings
FROM sensor_data
GROUP BY strftime('%Y-W%W', timestamp), machine_id;

-- Machine Downtime Analysis View
DROP VIEW IF EXISTS v_downtime_analysis;
CREATE VIEW v_downtime_analysis AS
SELECT 
    m.machine_id,
    m.name,
    COUNT(DISTINCT DATE(ml.maintenance_date)) as maintenance_days,
    IFNULL(SUM(ml.cost), 0) as total_maintenance_cost,
    IFNULL(AVG(ml.cost), 0) as avg_maintenance_cost
FROM machines m
LEFT JOIN maintenance_logs ml ON m.machine_id = ml.machine_id
GROUP BY m.machine_id, m.name;

-- Predictive Maintenance ROI View
DROP VIEW IF EXISTS v_roi_analysis;
CREATE VIEW v_roi_analysis AS
SELECT 
    'Total Maintenance Cost' as metric,
    IFNULL(SUM(cost), 0) as value
FROM maintenance_logs
UNION ALL
SELECT 
    'Estimated Savings' as metric,
    IFNULL(SUM(cost) * 0.4, 0) as value
FROM maintenance_logs
UNION ALL
SELECT 
    'ROI Percentage' as metric,
    ROUND(
        (SELECT IFNULL(SUM(cost) * 0.4, 0) FROM maintenance_logs) / 
        NULLIF((SELECT IFNULL(SUM(cost), 0) FROM maintenance_logs), 0) * 100, 
        2
    ) as value;

-- =====================================================
-- FINAL VERIFICATION MESSAGE
-- =====================================================
SELECT '=========================================' as '';
SELECT 'Database seeded successfully!' as '';
SELECT '=========================================' as '';