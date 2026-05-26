# Tienda funcional

Sí conecta frontend y backend: `frontend/src/api.js` usa Axios a `http://127.0.0.1:8000`.

Backend:
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
pip uninstall bcrypt -y
pip install bcrypt==4.0.1
copy .env.example .env
uvicorn main:app --reload
```

Frontend:
```bash
cd frontend
npm install
npm run dev
```

Si tenías tablas viejas, borra `users`, `products`, `orders` en phpMyAdmin y reinicia FastAPI.
