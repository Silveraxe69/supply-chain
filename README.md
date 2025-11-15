# Supply Chain AI Platform — Deployment

This repository contains a React frontend and an Express/MongoDB backend. The project can be run locally for development or deployed via Docker Compose.

## Run locally (development)

- Backend:

```powershell
cd backend
npm install
$env:PORT=5001; npm run dev
```

- Frontend:

```powershell
cd frontend
npm install
$env:PORT=3003; npm start
```

## Production (Docker Compose)

This will build the frontend, build the backend image, and start a MongoDB service.

```powershell
cd "c:\New folder"
docker-compose up --build -d
```

After the containers start, the app will be available at `http://localhost:5000` and MongoDB will be at `mongodb://localhost:27017`.

## Notes
- Environment variables are read from the backend `.env` in development. In production via Docker Compose we pass `MONGODB_URI` and `NODE_ENV` in the compose file.
- If you want to use a cloud-managed MongoDB (Atlas), update the `MONGODB_URI` environment variable in `docker-compose.yml` or set it in your hosting provider.
