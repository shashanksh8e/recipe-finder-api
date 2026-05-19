# 🍽️ Recipe Finder API

A RESTful API built with **FastAPI** and **Python** that allows users to find recipes based on available ingredients and save their favourites. Powered by the [Spoonacular API](https://spoonacular.com/food-api).

---

## 🚀 Features

- 🔍 **Search recipes** by one or more ingredients
- 📋 **Get detailed recipe info** — ingredients, instructions, and diet tags
- ❤️ **Save favourite recipes** to a local SQLite database
- 🗑️ **Delete favourites** anytime
- 🥗 **Filter by diet** — vegetarian, vegan, gluten-free
- 📖 **Auto-generated Swagger docs** at `/docs`

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| FastAPI | Web framework |
| SQLite + SQLAlchemy | Local database |
| Pydantic | Data validation |
| HTTPX | Async HTTP requests |
| Spoonacular API | Recipe data source |

---

## 📁 Project Structure

```
recipe-finder-api/
├── app/
│   ├── main.py          # App entry point
│   ├── database.py      # DB connection setup
│   ├── schemas.py       # Pydantic models
│   ├── models/
│   │   └── favourite.py # SQLAlchemy model
│   └── routers/
│       ├── recipes.py   # Recipe endpoints
│       └── favourites.py# Favourites endpoints
├── requirements.txt
├── .env.example
└── README.md
```

---

## ⚙️ Setup & Run

### 1. Clone the repo
```bash
git clone https://github.com/yourusername/recipe-finder-api.git
cd recipe-finder-api
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up your API key
- Get a free key at: https://spoonacular.com/food-api
- Copy `.env.example` to `.env` and add your key:
```bash
cp .env.example .env
```
Edit `.env`:
```
SPOONACULAR_API_KEY=your_actual_key_here
```

### 5. Run the server
```bash
uvicorn app.main:app --reload
```

Visit: **http://localhost:8000/docs** to explore the API interactively!

---

## 📡 API Endpoints

### 🔍 Recipes

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/recipes?ingredients=egg,tomato` | Search recipes by ingredients |
| `GET` | `/recipes/{id}` | Get full recipe details |

**Query Parameters for search:**
- `ingredients` *(required)* — comma-separated e.g. `egg,cheese,tomato`
- `number` *(optional)* — number of results (default: 5, max: 10)
- `diet` *(optional)* — `vegetarian`, `vegan`, `gluten-free`

---

### ❤️ Favourites

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/favourites` | Save a recipe to favourites |
| `GET` | `/favourites` | List all saved favourites |
| `DELETE` | `/favourites/{id}` | Remove a favourite |

---

## 📬 Example Requests

**Search by ingredients:**
```
GET /recipes?ingredients=egg,tomato,cheese&number=3&diet=vegetarian
```

**Save a favourite:**
```json
POST /favourites
{
  "recipe_id": 12345,
  "title": "Tomato Omelette",
  "image": "https://...",
  "diet_type": "vegetarian"
}
```

---

## 🌐 Live Docs

Once running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

---

## 📌 Future Improvements

- [ ] Add user authentication (JWT)
- [ ] Add pagination to favourites
- [ ] Cache frequent searches with Redis
- [ ] Deploy to Railway or Render

---

## 👨‍💻 Author

Built as a portfolio project to demonstrate REST API development with FastAPI and Python.
