# WheelTrack AIIMS - Specifications

**STATUS: FINALIZED**

## 1. Problem Statement
AIIMS Delhi serves over 10,000 patients daily with 2,500+ beds and 7 major blocks. The hospital faces a daily crisis: patients and attendants spend 15–30 minutes searching for a wheelchair, staff lack visibility into wheelchair locations, and 30% of the 450-wheelchair fleet is unavailable or lost.

We are building a complete AI-powered wheelchair lifecycle management system.

## 2. Core Constraints & Details
- **Budget**: Free open-source stack. 
- **Timeframe**: 24-hour hackathon.
- **Frontend Stack**: React + Vite + TailwindCSS.
- **Backend Stack**: FastAPI + Uvicorn + SQLite.
- **AI Models**: Facebook Prophet, IsolationForest, LogisticRegression.
- **Wheelchair Setup**: 450 wheelchairs distributed over 7 Zones (RAK OPD Block, Main Hospital, JPNA Trauma Centre, Cancer Hospital, CN Centre, Mother & Child Block, RP Eye Centre).

## 3. User Roles
- **Patient**: Mobile Web (QR Scan) interface. Checks availability. Features a English/Hindi toggle.
- **Staff / Ward Boy**: Desktop + Tablet interface. Shows live map, assigns wheelchair requests, gets AI-generated move instructions.
- **Housekeeping**: Mobile Web. Sees wheelchairs needing cleaning, confirms cleaning.
- **Admin / Management**: Desktop Dashboard. Fleet health, utilization reports, predictive maintenance, audit trail.

## 4. AI Layers
1. **Demand Prediction**: Facebook Prophet / LSTM to predict wheelchair demand at specific zones.
2. **QR Heatmap & Smart Redistribution**: Scan velocity detection to identify demand spikes and alert staff to move wheelchairs.
3. **Smart Priority Allocation**: Weighted scoring function based on vulnerability and zone urgency giving priority to trauma/elderly.
4. **Predictive Maintenance & Anomaly Detection**: Isolation Forest for idle/lost wheelchairs, Logistic Regression for breakdown prediction.

## 5. Wheelchair Lifecycle States
1. **AVAILABLE (Green)**: Ready, correct zone, cleaned.
2. **IN USE (Blue)**: Assigned to patient, actively used.
3. **NEEDS CLEANING (Yellow)**: Returned but uncleaned.
4. **IDLE / LOST (Orange)**: Stationary > 15 min non-patient zone.
5. **MAINTENANCE (Purple)**: Reported damaged, in repair queue.
6. **CONDEMNED (Grey)**: Removed from fleet, triggers procurement.

## 6. Real-World Handling
- Offline capability for staff.
- Strict compliance audit logs, append-only.
- Emergency mode capable of rerouting to designated crisis zones.
