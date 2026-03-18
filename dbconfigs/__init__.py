"""
Database Configuration Package
"""
from dbconfigs.db_config import get_db_connection, close_connection, test_connection
from dbconfigs.db_operations import (
    create_user,
    get_user_by_email,
    get_user_by_username,
    get_user_by_id,
    update_last_login,
    check_email_exists,
    check_username_exists
)

__all__ = [
    'get_db_connection',
    'close_connection',
    'test_connection',
    'create_user',
    'get_user_by_email',
    'get_user_by_username',
    'get_user_by_id',
    'update_last_login',
    'check_email_exists',
    'check_username_exists'
]
