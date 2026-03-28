<action_plan>
Phase 4.3: High-Density Analytics & Interactive Live Maps
</action_plan>

<task>
1. **The Pulse Map Overlay (`/staff`)**
   - Import the vector map from phase 1.
   - Layer the map heavily behind absolutely positioned mapping DOM elements matching `(x, y)` percentages mapped out from the WebSocket telemetry hook.
   - Style dots visually decoding their backend `.status`. A `MAINTENANCE` risk generates a glowing yellow ring, an `IDLE_LOST` generates an alarming red pulse.
   - Inject a manual `Assign Request` interaction modal tied to the backend algorithms.

2. **The Executive Command Canvas (`/admin`)**
   - Consume multiple independent chart instances (`recharts`) tracking:
      1. Immediate utilization percentages (Wheelchairs In_Use vs Free).
      2. Fetching `GET /analytics/demand-forecast` mapping a beautiful continuous `AreaChart` rendering 12 hours out reflecting Prophet AI spikes.
   - Add a massive "CODE RED" manual trigger blasting emergency events over WebSockets to force-reroute the entire facility, triggering native Javascript `<audio>` or CSS red-alert warning strobe animations for the hackathon judges demo.
</task>

## Success Criteria
- [x] Map visually handles X/Y plots mapping live moving BLE telemetry precisely.
- [x] Prophet AI boundaries graph properly as an AreaChart.
- [x] The "CODE RED" system successfully impacts the global view visually and functionally.
