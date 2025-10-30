def test_app():
    from simple_flask_app.app import app
    with app.test_client() as client:
        # Test the home page
        response = client.get('/')
        assert response.status_code == 200
        assert b'Simple Flask App' in response.data

        # Test the health endpoint
        response = client.get('/api/health')
        assert response.status_code == 200
        assert response.json == {'status': 'ok'}