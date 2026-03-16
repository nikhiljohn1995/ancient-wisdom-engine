from .db import get_conn

class PostRepository:

    def save(self, prompt, text, image_path):

        conn = get_conn()
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO posts(prompt, generated_text, status, image_path) VALUES(?,?,?,?)",
            (prompt, text, "generated", image_path)
        )

        conn.commit()

        return cur.lastrowid