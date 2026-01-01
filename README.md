# Telugu Astrology MVP (Panchangam-matching Basics)

This monorepo hosts a FastAPI backend plus minimal web and mobile clients for calculating basic Panchangam results using Swiss Ephemeris.

## Repository Layout

- `services/api` — FastAPI backend, astrology calculations, geocoding, timezone resolution
- `apps/web` — Next.js web client
- `apps/mobile` — Expo React Native client
- `packages/shared` — shared types/constants (reserved for future use)

## Tooling

We use **mise** to manage language runtimes and tooling. Install mise, then run:

```bash
mise install
```

Each app/service has its own README with setup steps:

- `services/api/README.md`
- `apps/web/README.md`
- `apps/mobile/README.md`

## API Conventions

- **Calculation method**: Drik (Swiss Ephemeris)
- **Ayanamsa**: Lahiri
- **Nodes**: Mean node for Rahu; Ketu = Rahu + 180°
- **Ascendant**: Whole sign (for display)

## Example Request

```bash
curl -X POST http://localhost:8000/v1/compute/birth \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "Sita",
    "last_name": "Devi",
    "dob": "1990-01-01",
    "tob": "10:30",
    "place": "Hyderabad",
    "options": {
      "ayanamsa": "LAHIRI",
      "node_type": "MEAN",
      "include_planets": true,
      "debug": true
    }
  }'
```

## Licensing Notice (Swiss Ephemeris)

**Swiss Ephemeris is dual-licensed: AGPL or Swiss Ephemeris Professional License.**
If you run calculations on a server and users connect via browser/app, this is considered “use on a server” under the professional license. If you choose AGPL, you must comply with AGPL requirements. **Consult legal counsel and review Swiss Ephemeris licensing documentation** before production use.
