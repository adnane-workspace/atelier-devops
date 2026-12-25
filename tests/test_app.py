import runpy
import secrets
from unittest.mock import patch


def test_local_startup(monkeypatch):
    monkeypatch.delenv('SECRET_KEY', raising=False)
    with patch('flask.Flask.run') as start:
        namespace = runpy.run_module('app', run_name='__main__')
    start.assert_called_once_with(host='127.0.0.1', port=5000, debug=False)
    assert namespace['app'].secret_key is None


def test_wsgi_startup(monkeypatch):
    monkeypatch.setenv('FLASK_DEBUG', '1')
    test_key = secrets.token_hex(32)
    monkeypatch.setenv('SECRET_KEY', test_key)
    with patch('flask.Flask.run') as start:
        application = runpy.run_module('app')['app']
    start.assert_not_called()
    assert application.debug is False
    assert secrets.compare_digest(application.secret_key, test_key)


def test_health(client):
    assert client.get('/health').status_code == 200


def test_add_and_list(client):
    assert client.post('/tasks', json={'title': 'Docker'}).status_code == 201
    assert client.get('/tasks').get_json()


def test_mark_done(client):
    task = client.post('/tasks', json={'title': 'CI'}).get_json()
    response = client.put(f"/tasks/{task['id']}/done")
    assert response.get_json()['done'] is True


def test_metrics(client):
    assert client.get('/metrics').status_code == 200


def test_mark_done_missing(client):
    assert client.put('/tasks/999/done').status_code == 404
