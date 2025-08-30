headers ={
    "urlencoded":{"Content-Type": "application/x-www-form-urlencoded"},
    "json":{"Content-Type": "application/json"}
} 

user_body = {
    "username": "TestUser",
    "email": "testuser@example.com",
    "password": "unsecurepass123"
}

task_body = {
    "title": "New task",
    "description": "task created via autotest",
    "completed": False
}
