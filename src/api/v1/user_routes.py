'''
User routes module.
'''

from typing import Any, List
from fastapi import APIRouter

# Creating router object.
router = APIRouter()

DOC_PATH_PARAM = '''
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

DOC_QUERY_PARAM = '''
QUERY PARAMETER:
---------------
    Query parameters are not part of the URL Path/Route, Query parameters are a key, value pairs which will be appended at the end of the URL Path/Route.

    Query Parameters are used to send additional information to the server while requesting the resourses.

    Let say,
        we want to know the complete users list, we will send a request to the server to fetch the users list
            
            Sever URL Path/Route to get complete users list
            -> https://127.0.0.1:8000/api/v1/user-list/   # This will give the list of all users.
        
        Now, instead of all users list we want to know the list of users who is having the "Admin" role.
        So, while sending the request we have tell that we only need the list of users who are having the Role "Admin".
        
        How can we tell this to server/application?
            we can send this additional information to the server by using Query Parameters
            
            Server URL Path/Route to get users list who are having admin role
            -> https://127.0.0.1:8000/api/v1/user-list/?role=admin  # This will give the list of Admin users.

            Here, role=admin is the Query Parameter.
            
            "?" -> indicates the start of the Query Parameter. it acts like a delimiter between the URL Path/Route and Query Parameters.

    NOTE:
    -----
        A URL path/Route might contain/have more than one Query Parameter.

        Let say,
            we want to get the admin users list in Ascending order.

                -> https://127.0.0.1:8000/api/v1/user-list/?role=admin&sort=asc
            
            Here, we have 2 Query paramters.
                1. role = admin     # tell the server that we want users list who are having "admin" user role.
                2. sort = asc       # tell the server that we want the users list to be sorted in ascending order.
        
        Multiple Query Parameters are separated by "&" symbol.
            syntax:
            -------
                ?<query-parameter-1>=<value> & <query-parameter-2>=<value> & <query-parameter-3>=<value>
            Ex:
            ---
                ?role=admin & location = hyderabad & sort = asc
    


DEFINING A QUERY PARAMETER:
---------------------------
    A Query Paremeter is defined as an argument to the python function belongs to specific/respective URL Path/route.

    unlike path parameters we will not define the query parameter at both places(URL Path/Route and function's arguments), we will only define
    the query parameter in function's arguments.
    
    Syntax:
    -------
        @router.get(<URL Path/Route>):
        def <function-name>(<query-parameter>: <type-hint>):
    
    Ex:
    ---
        router.get(path='/user-list/')
        def get_user_list(role: str):
            pass

    NOTE:
    -----
        1. All Query Parameters are Required Parameters by default, meaning we must pass/give the value
        to query parameters always, if not it will raise error/exception.

'''

user_list = [
    {
        "user_id": 1,
        "user_name": "viswanadh",
        "user_role": "admin"
    },
    {
        "user_id": 2,
        "user_name": "tony starck",
        "user_role": "user"
    },
    {
        "user_id": 3,
        "user_name": "steve rogers",
        "user_role": "admin"
    }
]

@router.get(path='/user-list/')
def get_user_list(role: str):
    '''
    Arguments:
    ----------
        role: str = user role query parameter.
    Reurns:
    --------
        users: list = List of users who are having the given user role.
    '''
    return{
        "users": [user for user in user_list if user["user_role"] == role]
    }
