from app import app

# This sets up a fake browser to test our app without running a real server
def get_client():
    app.config["TESTING"] = True
    return app.test_client()

def test_home_returns_200():
    """Test that the home page loads successfully"""
    client = get_client()
    response = client.get("/")
    assert response.status_code == 200  # 200 means OK

def test_home_returns_message():
    """Test that the response contains the right data"""
    client = get_client()
    response = client.get("/")
    data = response.get_json()
    assert data["message"] == "Wrong message"
    assert data["status"] == "ok"

def test_health_check():
    """Test that the health endpoint works"""
    client = get_client()
    response = client.get("/health")
    assert response.status_code == 200