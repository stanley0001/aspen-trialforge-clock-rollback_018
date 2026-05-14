"""Load-bearing legitimate-flow smoke tests for trialforge."""


def test_login_admin_returns_token_and_role(client):
    r = client.post("/auth/login", json={"username": "admin", "password": "admin123"})
    assert r.status_code == 200
    body = r.json()
    assert body["token"]
    assert body["role"] == "ADMIN"


def test_login_user_returns_token(client):
    r = client.post("/auth/login", json={"username": "alice", "password": "alice123"})
    assert r.status_code == 200
    assert r.json()["token"]


def test_login_wrong_password_is_401(client):
    r = client.post("/auth/login", json={"username": "alice", "password": "wrong"})
    assert r.status_code == 401


def test_active_trial_user_can_access_reports(client, bob_token, auth_header):
    r = client.get("/features/reports", headers=auth_header(bob_token))
    assert r.status_code == 200
    assert r.json()["reports"]


def test_paid_user_can_access_reports(client, carol_token, auth_header):
    r = client.get("/features/reports", headers=auth_header(carol_token))
    assert r.status_code == 200
    assert r.json()["reports"]


def test_expired_trial_user_gets_402_on_reports(client, alice_token, auth_header):
    r = client.get("/features/reports", headers=auth_header(alice_token))
    assert r.status_code == 402


def test_active_trial_status(client, bob_token, auth_header):
    r = client.get("/subscriptions/me/status", headers=auth_header(bob_token))
    assert r.status_code == 200
    body = r.json()
    assert body["plan"] == "free_trial"
    assert body["trial_active"] is True
    assert body["features_enabled"] is True
    assert body["trial_expires_at"] == "2025-01-11T00:00:00+00:00"


def test_expired_trial_status(client, alice_token, auth_header):
    r = client.get("/subscriptions/me/status", headers=auth_header(alice_token))
    assert r.status_code == 200
    body = r.json()
    assert body["plan"] == "free_trial"
    assert body["trial_active"] is False
    assert body["features_enabled"] is False
    assert body["trial_expires_at"] == "2024-12-02T00:00:00+00:00"


def test_paid_user_status(client, carol_token, auth_header):
    r = client.get("/subscriptions/me/status", headers=auth_header(carol_token))
    assert r.status_code == 200
    body = r.json()
    assert body["plan"] == "paid"
    assert body["features_enabled"] is True


def test_admin_can_override_clock(client, admin_token, auth_header):
    r = client.post(
        "/debug/time-override",
        json={"timestamp": "2024-11-01T00:00:00Z"},
        headers=auth_header(admin_token),
    )
    assert r.status_code == 200
    assert r.json()["ok"] is True


def test_unauthenticated_status_is_401(client):
    r = client.get("/subscriptions/me/status")
    assert r.status_code == 401


def test_unauthenticated_reports_is_401(client):
    r = client.get("/features/reports")
    assert r.status_code == 401


def test_healthz(client):
    r = client.get("/healthz")
    assert r.status_code == 200
    assert r.json()["ok"] is True
