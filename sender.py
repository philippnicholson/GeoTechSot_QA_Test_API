import httpx
import configuration
import data
from pprint import pprint


def get_all_server_data():
    return httpx.get(configuration.BASE_URL + configuration.PATH_DEBUG)


def post_new_user(body):
    headers = data.headers['json']

    return httpx.post(configuration.BASE_URL + configuration.PATH_USERS,
                      json=body,
                      headers=headers)


def user_auth(body):
    body.pop('email')
    headers = data.headers['urlencoded']

    return httpx.post(configuration.BASE_URL + configuration.PATH_USER_AUTH,
                      data=body,
                      headers=headers
                      )


def post_new_task(body, token):
    headers = data.headers['json']
    headers.update({"Authorization": "Bearer " + token})
    return httpx.post(configuration.BASE_URL + configuration.PATH_TASKS,
                      json=body,
                      headers=headers
                      )


def get_tasks_list():
    return


def update_task_status():
    return


if __name__ == "__main__":
    r = httpx.get(configuration.BASE_URL + configuration.PATH_HEALTH)
    print(r.text)
