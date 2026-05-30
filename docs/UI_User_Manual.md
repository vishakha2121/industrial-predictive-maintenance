
# UI User Manual - Industrial Predictive Maintenance System

## Dashboard Overview

The dashboard provides real-time monitoring of all connected machines.

### Key Metrics Cards
- **Overall Health Score**: Average health of all machines (0-100%)
- **Active Alerts**: Number of unacknowledged alerts
- **Avg. RUL**: Average Remaining Useful Life across machines
- **Active Machines**: Number of currently active machines

### Charts
- **Sensor Trends**: Real-time sensor readings over time
- **Health Trend**: Health score progression
- **Anomaly Heatmap**: Sensor correlation visualization

## Failure Prediction Page

### How to Use
1. Select machine ID from dropdown
2. Enter current sensor readings or use sliders
3. Click "Predict Failure"
4. View probability and recommendations

### Understanding Results
- **Low Risk (<30%)**: Normal operation
- **Medium Risk (30-70%)**: Schedule preventive maintenance
- **High Risk (>70%)**: Immediate action required

## RUL Estimation Page

### Features
- Enter current cycle number
- Provide historical sensor data (at least 10 readings)
- View estimated remaining life with confidence interval
- Get maintenance urgency level

### RUL Categories
- **Critical (<50 hours)**: Immediate maintenance
- **High (50-100 hours)**: Schedule within 24-48 hours
- **Medium (100-200 hours)**: Plan for next week
- **Low (>200 hours)**: Normal monitoring

## Anomaly Detection Page

### Real-time Detection
1. Enter current sensor values
2. Click "Detect Anomaly"
3. View anomaly score and affected sensors

### Severity Levels
- **CRITICAL**: Immediate shutdown recommended
- **HIGH**: Urgent investigation needed
- **MEDIUM**: Monitor closely
- **LOW**: Normal deviation

### Anomaly Table
- Historical anomalies with timestamps
- Sort and filter options
- Acknowledge and resolve anomalies

## IoT Simulation Page

### Starting Simulation
1. Enter machine ID for simulation
2. Set interval between readings (0.5-5 seconds)
3. Select failure mode:
   - Normal: Stable operation
   - Degrading: Gradual wear
   - Rapid: Fast degradation
   - Sporadic: Random spikes
4. Click "Start Simulation"

### Live Feed
- Real-time sensor readings
- Health score updates
- Anomaly alerts

## Reports Page

### Available Reports
- Monthly Maintenance Report
- Anomaly Detection Summary
- RUL Forecast Report
- Machine Health Dashboard

### Generating Reports
1. Select report type
2. Choose date range
3. Click "Generate"
4. Download as PDF/Excel

### Scheduling Reports
- Set frequency (Daily/Weekly/Monthly)
- Configure email recipients
- Auto-generate and send

## Settings Page

### General Settings
- Theme (Light/Dark)
- Language
- Timezone

### Notification Preferences
- Email alerts
- Push notifications
- Anomaly alerts
- Maintenance reminders

### API Configuration
- API endpoint URL
- API key management
- Rate limit settings

### Data Management
- Auto-save interval
- Data retention period
- Backup configuration

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl + D` | Go to Dashboard |
| `Ctrl + P` | Go to Prediction |
| `Ctrl + R` | Go to RUL |
| `Ctrl + A` | Go to Anomaly |
| `Ctrl + S` | Start/Stop Simulation |
| `Ctrl + /` | Open Help |

## Troubleshooting UI Issues

### Page not loading
- Check if backend is running
- Verify API URL in .env
- Clear browser cache

### Charts not updating
- Check WebSocket connection status
- Refresh the page
- Check browser console for errors

### Slow performance
- Reduce chart time range
- Use sample data instead of full dataset
- Clear browser cache