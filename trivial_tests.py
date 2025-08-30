import data
import sender


def find_dict_by_user_id(list_of_dicts, user_id):
    return next((d for d in list_of_dicts if d['id'] == user_id), None)


def test_create_user_success():
    body = data.user_body.copy()
    response = sender.post_new_user(body)
    user_id_created = response.json()['id']

    user_info_debug_response = sender.get_all_server_data().json()[
        'users'][user_id_created]

    assert response.status_code == 200
    assert response.json()['id'] != ""
    assert user_info_debug_response['username'] == body['username'] and \
        user_info_debug_response['email'] == body['email'] and \
        user_info_debug_response['password'] == body['password'] and \
        user_info_debug_response['id'] == user_id_created


def test_user_auth_success():
    body = data.user_body.copy()
    response = sender.user_auth(body)

    debug_response = sender.get_all_server_data().json()

    assert response.json()['token_type'] == 'bearer'
    assert response.json()['access_token'] != 0
    assert debug_response['tokens'].get(response.json()[
        'access_token'], "Not found") != "Not found"


def test_create_task_success():
    body_task = data.task_body.copy()
    body_user = data.user_body.copy()
    auth_token = sender.user_auth(body_user).json()['access_token']
    response = sender.post_new_task(body_task, auth_token)

    assert response.status_code == 200
    
