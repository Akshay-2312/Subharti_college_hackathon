<action_plan>
Phase 4.2: Patient Mobile App & Housekeeping Portals
</action_plan>

<task>
1. **Patient Action Interface (`/patient`)**
   - Goal: High-conversion, extremely simple layout simulating a Mobile viewport.
   - Features a massive bold "Request Wheelchair" CTA button with vibrant gradient pulsing styling (so it stands out strongly to the user/judges).
   - Generates an intuitive slider/toggle form querying basic vulnerability statuses (`is_senior`, `is_disabled`, `requires_o2`).
   - Executes a native `POST /requests` fetch, rendering a success modal once the backend verifies it.

2. **Housekeeping Queue Interface (`/housekeeping`)**
   - Displays a clean vertically stacked `<div className="...">` list of every hardware model globally flagged as `NEEDS_CLEANING`.
   - Each hardware block possesses a green generic "Mark Detailed" button doing a `PUT /wheelchairs/{id}/status`.
   - Demonstrating immediate list refreshing utilizing real-time arrays parsing over Context.
</task>

## Success Criteria
- [x] Patients can successfully post a new request payload directly to SQLite.
- [x] Housekeeping list accurately isolates only dirty / infected wheelchairs.
