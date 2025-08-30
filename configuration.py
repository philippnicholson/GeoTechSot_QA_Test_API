'''
POST /auth/login
POST /users/
GET /users/
GET /users/me
GET /users/{user_id}
DELETE /users/{user_id}
POST /tasks/
GET /tasks/
GET /tasks/search
PATCH /tasks/{task_id}
DELETE /tasks/{task_id}
POST /images/upload
POST /s3-storage/upload
GET /debug
'''

BASE_URL = 'http://localhost:8000'

PATH_USER_AUTH = '/auth/login'

PATH_USERS = '/users/'
PATH_USER_INFO = '/users/me'

PATH_TASKS = '/tasks/'
PATH_TASK_SEARCH = '/tasks/search'

PATH_DEBUG = '/debug'
PATH_HEALTH = '/health'

PATH_IMAGE_UPLOAD = '/images/upload'
PATH_S3_STORAGE_UPLOAD = '/s3-storage/upload'
