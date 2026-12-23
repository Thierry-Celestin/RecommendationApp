# Book Recommendation App: MongoDB, Neo4j and Redis

A Streamlit bookstore that combines three databases, each used for what it does best: documents in **MongoDB**, relationships in **Neo4j** and fast reads from **Redis**. Users register, browse books, rate them, add friends and receive personalised recommendations.

![Python](https://img.shields.io/badge/Python-3.9-blue) ![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B) ![MongoDB](https://img.shields.io/badge/Documents-MongoDB-47A248) ![Neo4j](https://img.shields.io/badge/Graph-Neo4j-008CC1) ![Redis](https://img.shields.io/badge/Cache-Redis-DC382D)

## Features

- **Registration and login** with bcrypt-hashed passwords
- **Browse books** by genre
- **Rate books** from 1 to 5
- **Manage friends** as relationships in a graph
- **Recommendations** from two signals: what a user's friends like (Neo4j graph traversal) and books in the user's favourite genres ranked by average rating (MongoDB aggregation)
- **Caching** of frequently read books in Redis

## Architecture

| Store | Role | Code |
|---|---|---|
| MongoDB (Atlas) | Users, books, ratings | `book-recommendation/mongodb/` |
| Neo4j (Aura) | `FRIEND` and `LIKES` relationships, friend-based recommendations | `book-recommendation/neo4jdb/` |
| Redis | Cache of books read by id | `book-recommendation/redisdb/` |
| Streamlit | Authentication pages and main application | `app.py`, `auth.py`, `main_app.py` |

Why three databases: documents suit variable book and user records, a graph answers "what do my friends like?" with one traversal instead of several joins, and a cache keeps popular reads fast.

## Run it

```bash
git clone https://github.com/Thierry-Celestin/RecommendationApp.git
cd RecommendationApp/book-recommendation
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env        # fill in your own MongoDB, Neo4j and Redis credentials
streamlit run app.py
```

You need a MongoDB cluster, a Neo4j instance and a Redis instance. Free tiers of MongoDB Atlas, Neo4j Aura and Redis Cloud are enough.

Credentials are read from environment variables and never stored in the code.

## Next steps

- Add automated tests for the recommendation queries
- Containerise the app with Docker Compose, including local database containers
- Evaluate recommendation quality with a held-out set of ratings

## Author

Thierry Célestin Légué Doho: [GitHub](https://github.com/Thierry-Celestin)
