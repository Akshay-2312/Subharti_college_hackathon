<action_plan>
Phase 4.1: React Frontend Foundations & Global State
</action_plan>

<task>
1. Run `npm i tailwindcss postcss autoprefixer react-router-dom lucide-react recharts` in `Frontend/`.
2. Configure `tailwind.config.js` and `postcss.config.js` for Vite compatibility.
3. Build the core visual CSS theming in `Frontend/src/index.css`. This MUST satisfy the hackathon's "Ultra-Modern UI" aesthetics:
   - Deep, sleek dark-mode background colors (e.g. `bg-slate-900`)
   - Reusable `glass-panel` utilities for all dashboard cards.
   - Smooth `animation-pulse` or `transition-transform` defaults.
4. Establish the `Frontend/src/components/Navigation.jsx` floating header logic spanning across endpoints.
5. Create `Frontend/src/hooks/useWebSocket.jsx`: A pure React-Context layer subscribing natively to the backend `ws://127.0.0.1:8000/ws` server, capturing global `Array<Wheelchair>` coordinates.
6. Refactor `App.jsx` holding `<BrowserRouter>` encapsulating all roles paths (`/staff`, `/patient`, `/admin`, `/housekeeping`).
</task>

## Success Criteria
- [ ] Tailwind processes correctly without console errors
- [ ] WebSocket connections correctly ping payload updates into a global hook
- [ ] Initial routes successfully navigate to blank placeholder pages
