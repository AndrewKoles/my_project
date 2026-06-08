import requests


class TestCreateUser:

    def test_create_user(self):
        login_admin_response = requests.post(
            f"http://localhost:4111/api/auth/login",
            json={
                "username": "admin",
                "password": "123456",
            },
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
        )

        token = login_admin_response.json().get("token")

        create_user_response = requests.post(
            f"http://localhost:4111/api/admin/create-user",
            json={
                "username": "Max220",
                "password": "Qwerty12!",
                "role": "USER",
            },
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}",
            },
        )

        assert create_user_response.status_code == 200

        response = create_user_response.json()
        assert response.get("username") == "Max220"
        assert response.get("role") == "USER"
