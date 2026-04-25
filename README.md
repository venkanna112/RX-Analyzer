🚀 Prescription Digitizer & Drug Conflict Checker

Turning Handwritten Prescriptions into Actionable Medical Intelligence

---

🧠 Overview

This project is a full-stack healthcare application that transforms handwritten prescriptions into structured, analyzable data and detects potential drug interactions in real time.

It is designed to solve a real-world problem:
illegible prescriptions and hidden drug conflicts that can lead to serious medical errors.

---

✨ Key Features

- 📷 Handwriting to Text (OCR)
  
  - Upload prescription images
  - Real-time text extraction using browser-based OCR
  - Editable output for correction

- 🧾 Structured Prescription Parsing
  
  - Extracts drug names, dosage, and frequency
  - Converts messy input into clean structured data

- ⚠️ Drug Interaction Detection
  
  - Checks interactions using a local database (500+ interactions)
  - Displays severity levels (Low / Medium / High)

- 🧠 Risk Analysis Engine
  
  - Provides clear explanations of interactions
  - Helps users understand medical risks instantly

- 🗄️ Database-Driven System
  
  - Stores prescriptions, drugs, and interactions
  - Works offline (no dependency on external APIs)

- 🎨 Modern UI/UX
  
  - Clean, responsive interface
  - Built for clarity, speed, and usability

---

🏗️ Tech Stack

Frontend

- React (Vite)
- Tailwind CSS
- Tesseract.js (OCR)
- Axios

Backend

- FastAPI (Python)
- PostgreSQL
- SQLAlchemy (ORM)
- Alembic (migrations)

DevOps

- Docker (PostgreSQL container)
- Environment-based configuration

---

⚙️ Installation & Setup

1️⃣ Clone the Repository

git clone <your-repo-url>
cd <project-folder>

---

2️⃣ Start PostgreSQL (Docker)

docker run -d \
  --name medweb-pg \
  -e POSTGRES_PASSWORD=password \
  -e POSTGRES_DB=medweb_db \
  -p 5432:5432 postgres:16

---

3️⃣ Backend Setup

cd backend
pip install -r requirements.txt

Create ".env" file:

DATABASE_URL=postgresql+asyncpg://postgres:password@localhost:5432/medweb_db

Run migrations:

alembic upgrade head

Seed database:

python scripts/seed_drugs.py

Start backend:

uvicorn app.main:app --reload

Backend runs at:
👉 http://127.0.0.1:8000

---

4️⃣ Frontend Setup

cd frontend
npm install
npm run dev

Frontend runs at:
👉 http://localhost:5173

---

🔗 API Endpoints

- "POST /analyze-prescription"
  Analyze OCR text and detect interactions

- "GET /health"
  Check server status

- "GET /docs"
  Swagger API documentation

---

🧪 How to Use the Website

1. Open the frontend in browser
2. Upload a handwritten prescription image
3. Wait for OCR to extract text
4. Edit extracted text if needed
5. Click Analyze Prescription
6. View:
   - Detected drugs
   - Interaction alerts
   - Risk severity

---

⚠️ Important Notes

- This is a hackathon/demo project
- Not intended for real clinical use without validation
- OCR accuracy depends on image quality
- Database contains sample drug interactions

---

💡 Future Improvements

- Integrate real medical APIs (RxNorm, DrugBank)
- Improve OCR accuracy with AI models
- Add patient history tracking
- Deploy as cloud-based SaaS

---

🏁 Conclusion

This project demonstrates how technology can bridge the gap between
unstructured medical data and actionable healthcare insights.

It is not just a digitizer —
it is a step toward safer, smarter healthcare systems.

---

🙌 Author

Built with focus on real-world impact, system thinking, and practical healthcare innovation.

---

⭐ If you found this useful, consider giving it a star!
