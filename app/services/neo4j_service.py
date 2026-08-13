# app/services/neo4j_service.py

from neo4j import GraphDatabase


class Neo4jService:

    def __init__(self):

        self.driver = GraphDatabase.driver(
            "bolt://localhost:7687",
            auth=("neo4j", "password")
        )

    def get_projects_for_employee(
        self,
        employee_name: str
    ):

        query = """
        MATCH (e:Employee)-[:WORKS_ON]->(p:Project)
        WHERE e.name = $name
        RETURN p.name AS project
        """

        with self.driver.session() as session:

            result = session.run(
                query,
                name=employee_name
            )

            return [
                record["project"]
                for record in result
            ]