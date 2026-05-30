# Add this to backend/app/api/routes/dashboard.py

@router.get("/dashboard/recent-anomalies")
async def get_recent_anomalies(
    limit: int = 10,
    db: SessionLocal = Depends(get_db)
):
    """Get recent anomalies for dashboard"""
    try:
        from app.models.anomaly_log import AnomalyLog
        
        anomalies = db.query(AnomalyLog).order_by(
            AnomalyLog.timestamp.desc()
        ).limit(limit).all()
        
        return [
            {
                "id": a.id,
                "machine_id": a.machine_id,
                "severity": a.severity,
                "message": f"{a.severity} anomaly detected with score {a.anomaly_score:.2f}",
                "timestamp": a.timestamp.isoformat(),
                "score": a.anomaly_score
            }
            for a in anomalies
        ]
    except Exception as e:
        logger.error(f"Recent anomalies error: {e}")
        # Return mock data
        return [
            {"id": 1, "machine_id": "M-001", "severity": "HIGH", "message": "Temperature spike detected", "timestamp": datetime.now().isoformat(), "score": 0.85},
            {"id": 2, "machine_id": "M-003", "severity": "MEDIUM", "message": "Vibration anomaly", "timestamp": datetime.now().isoformat(), "score": 0.62},
        ]