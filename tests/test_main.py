from fastapi.testclient import TestClient
from app.main import app




client = TestClient(app)

def test_all_get_routes():
    for route in app.routes:
        if 'GET' in getattr(route, 'methods', []) and '{' not in route.path:
            response = client.get(route.path)
            assert response.status_code in [200, 401, 403, 422], (
                f'Маршрут впав: {route.path} зі статусом {response.status_code}')


