# Конфигурации баз данных
DB_CONFIGS = {
    "sqlite": {
        "type": "sqlite",
        "db_name": "users.db" 
    },
    "mysql": {
        "type": "mysql",
        "host": "localhost",
        "port": 3306,
        "user": "root",
        "password": "",
        "database": "тест_30"
    },
    "postgresql": {
        "type": "postgresql",
        "host": "localhost",
        "port": 5432,
        "user": "postgres",
        "password": "",
        "dbname": "test_db"
    },
    "mongodb": {
        "type": "mongodb",
        "uri": "mongodb://localhost:27017/",
        "database_name": "test_db"
    }
}

# MCP сервер конфигурация
MCP_CONFIG = {
    "server_name": "SQL MCP Server",
    "version": "1.0.0",
    "description": "MCP сервер для работы с базами данных через естественный язык",
    "protocol_version": "2024-11-05"
}