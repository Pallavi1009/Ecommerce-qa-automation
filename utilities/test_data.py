import uuid


def generate_unique_email():
    unique_id = uuid.uuid4().hex[:8]
    return f"testuser_{unique_id}@example.com"

def generate_unique_name():
    unique_id = uuid.uuid4().hex[:6]
    return f"TestUser_{unique_id}"