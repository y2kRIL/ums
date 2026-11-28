'''
User routes module.
'''

from typing import Any, List
from fastapi import APIRouter

# Creating router object.
router = APIRouter()

'''
PATH PARAMETER:
---------------
    Path parameter is nothing but the variable which changes dynamically in the given path/route.
    In this url path/route we have defined a path parameter (uid).
    This uid value will be changed dynamically based on the logged in user.
    
    Let say,
        if first user logged in -> http://127.0.0.1:8000/api/v1/user-info/1
        if second user logged in -> http://127.0.0.1:8000/api/v1/user-info/2

    NOTE:
    -----
        A URL path/Route might contain/have more than one path parameter.

DEFINING A PATH PARAMETER:
--------------------------
    A path paremeter is defined by enclousing it in the flower brackets.
    
    Syntax:
        https://<fixed-url>/{<path parameter name>}
    
    Ex:
        https://app.com/api/v1/user-info/{uid}

    NOTE:
    -----
        1. We must define a function argument with the same name as path parameter. we can also specify the type of the path parameter in the function argument using type hinting.
        if we don't use same name at both places(path parameter and function argument), it will cause issue.
        Then they will be treated as two separate paramaneters.

        2. All Path Parameters are Required Parameters by default, meaning we must pass/give the value
        to path parameters always, if not it will raise error/exception.

ROUTE ORDERING:
---------------
    NOTE:
    -----
        Route ordering is important in FastAPI.
        If we define a dyanamic route (route with path parameter) before a static route (route without path parameter), it will cause issue.
        
        Ex:
            # Dynamic route
            @router.get("/user-info/{uid}")
            def get_user_info(uid: int) -> dict[str, Any]:
                return {
                    "user_id": uid,
                    "user_name": "vissu"
                }

            # Static route
            @router.get("/user-info/all")
            def get_user_info_all() -> dict[str, List[dict[str, Any]]]:
                return {
                    "users": [
                        {
                            "user_id":1,
                            "user_name": "viswanadh"
                        },
                        {
                            "user_id":2,
                            "user_name": "tony starck"
                        }
                    ]
                }
'''

# Dynamic route to fetch request user information based on user id
@router.get("/user-info/{uid}")
def get_user_info(uid: int) -> dict[str, Any]:
    '''
    Arguments:
    ----------
        uid: int = user id path parameter.

    Returns:
    --------
        user_info: dict = Requested user information.
    '''

    return {
        "user_id": uid,
        "user_name": "vissu"
    }

# Static route to fetch all the user's information
@router.get("/user-info/all")
def get_user_info_all() -> dict[str, List[dict[str, Any]]]:
    '''
    Returns:
    --------
        users: list = List of all user's information.
    '''
    return {
        "users": [
            {
                "user_id":1,
                "user_name": "viswanadh"
            },
            {
                "user_id":2,
                "user_name": "tony starck"
            }
        ]
    }

