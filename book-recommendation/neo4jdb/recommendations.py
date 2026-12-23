from neo4j import GraphDatabase

from config import NEO4J_URI, NEO4J_USERNAME, NEO4J_PASSWORD

driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USERNAME, NEO4J_PASSWORD))

def add_user_relationship(user1_id, user2_id):
    with driver.session() as session:
        session.run(
            "MERGE (u1:User {id: $user1_id}) "
            "MERGE (u2:User {id: $user2_id}) "
            "MERGE (u1)-[:FRIEND]->(u2)",
            user1_id=user1_id, user2_id=user2_id
        )

def recommend_books_based_on_friends(user_id):
    with driver.session() as session:
        result = session.run(
            "MATCH (u:User {id: $user_id})-[:FRIEND]->(f)-[:LIKES]->(b:Book) "
            "RETURN b.title AS title, b.genre AS genre, b.author AS author",
            user_id=user_id
        )
        return [{"title": record["title"], "genre": record["genre"], "author": record["author"]} for record in result]