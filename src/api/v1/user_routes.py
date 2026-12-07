'''
User routes module.
'''

from typing import Annotated, Any, List, Optional
from fastapi import APIRouter, Path, Query, Body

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
def get_user_info(uid:int) -> dict[str, Any]:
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

        we can handle this errors by providing default value while defining the Query Parameter.

            Ex:
            ---
                router.get(path='/user-list/')
                def get_user_list(role: str, location: str = 'hyderabad'):
                    pass
                    
HOW TO DECIDE/CHOOSE WHICH TYPE (PATH AND QUERY) OF PARAMETER TO USE:
---------------------------------------------------------------------

    Thumb Rule:
    -----------
    When we want to know about a specific/individual/unique resource then we need to use the Path Parameter.

    When we want to know about the specific set/bunch/type of resources out of entire resource list, then we need to use Query Parameter.

    Ex:
    ---

        Scenario-1
        ----------
            Let say, we have a user information table and we want to know the information of a specific/particular/individual user at a time.
            Here we hae to use Path Parameter.

            https://app.com/users/{uid}     # Fetch/Get the information of given user.

            https://app.com/books/{book_id} # Fetch/Get the information of given book.

            https://app.com/expenses/{expense_id}   # Fetch the inforamtion of give expense.

        Scenario-2
        ----------
            Let say, we have a user information table and we want to know the information of specific sub-set/type(admin) of users.
            Here, we need to use Query Parameter.

            https://app.com/users/?role=admin       # Fetch/Get the information of admin users.

            https://app.com/books/?category=scifi   # Fetch/Get the information of scifi books.

            https://app.com/expenses/?category=food # Fetch/Get the inforamtion of food expenses.

'''

user_list = [
    {
        "user_id": 1,
        "user_name": "viswanadh",
        "user_role": "admin",
        "location": "hyderabad"
    },
    {
        "user_id": 2,
        "user_name": "tony starck",
        "user_role": "user",
        "location": "new york"
    },
    {
        "user_id": 3,
        "user_name": "steve rogers",
        "user_role": "admin",
        "location": "washington"
    }
]

@router.get(path='/user-list/')
def get_user_list(role:str, location: str = 'hyderabad') -> dict[str, list[dict[str, Any]]]:
    '''
    Arguments:
    ----------
        role: str = user role query parameter.
        location: str = user location query parameter.
    Reurns:
    --------
        users: list = List of users who are having the given user role.
    '''
    return{
        "users": [user for user in user_list \
                  if user["user_role"] == role and user['location'] == location]
    }


DOC_PARAMETER_METADATA = '''
PARAMETER METADATA:
-------------------
    Parameter metadata is nothing but the additional information about the parameter.
    We can provide the additional information about the parameter by using Query, Path and Body classes.

    HOW TO DEFINE THE PARAMETER METADATA
    ------------------------------------
        We can define the parameter metadata by using Query, Path and Body classes.
        These classes are imported from fastapi module.

        from fastapi import Query, Path, Body

        SYNTAX:
        -------
            def <function-name>(<argument-name>: <type-hint> = Query(<parameter-default-value>, <parmeter-metadata-filed>=<vlaue>, <parmeter-metadata-filed>=<value>, <parmeter-metadata-filed>=<value>)


        EX:
        ---
            def get_user_info(uid: int = Path(default=None, title="User ID", description="user id of the requested user", alias="userID", deprecated=False)):
                pass
            
            def get_user_list(role: str = Query(default=admin, title="User Role", description="user role of the requested user", alias="userRole", deprecated=True)):
                pass 
        
    ANOTHER RECOMMENDED WAY TO DEFINE PARAMETER METADATA USING ANNOTATED TYPE HINTING:
    ----------------------------------------------------------------------------------

        SYNTAX:
        -------
            def <function-name>(<argument-name>: Annotated[<type-hint>, Path(<parameter-metadata-filed>=<value>, <parameter-metadata-filed>=<value>)] = <default-value>):

        EX:
        ---
            from typing import Annotated
            from fastapi import Query, Path, Body

            def get_user_info(uid: Annotated[int, Query(title="User ID", description="user id of the requested user", alias="userID", deprecated=False)] = None):

    NOTE:
    -----
        1. Path parameters cannot have a default value
        2. We should not use the alias parameter for path parameters.
        because the alias parameter is used to change the name of the query parameter in the request URL, but path parameters are part of the URL path and cannot be changed.
'''

# Path parameter with metadata
@router.put(path = '/update-user/{uid}/')
def update_user(uid:int = Path(title="User", description="user id of the requested user", deprecated=False)) -> dict[str, str]:
    return {
        "msg": f"User with id {uid} has been updated successfully."
    }

expense_list = [
    {
        "expense_id": 1,
        "expense_type": "automobile",
        "expense_amount": 1000
    },
    {
        "expense_id": 2,
        "expense_type": "food",
        "expense_amount": 500
    }
]

# Query parameter with metadata using recomended Annotated type hinting way
@router.get(path = '/get-expenses-list/')
def get_expenses_list(etype: Annotated[str, Query(description='demo description',alias='type',deprecated=False)] = 'automobile'
                      ) -> dict[str, list[dict[str, Any]]]:
    '''
    Argumesnts:
    ----------
        etype: str = expense type query parameter.
    Returns:
    --------
        expenses: list = List of expenses based on the given expense type.
    '''
    return {
        "expenses": [expense for expense in expense_list if expense["expense_type"] == etype]
    }

DOC_SUPPORTED_TYPES = '''
What are the supported types for Path and Query Parameters?
-----------------------------------------------------------
    The supported types for Path and Query parameters are:

        1. Scalar values:
            Ex:
            ---
                str, int, float, bool, enums, and other Pydantic-supported scalar types such as UUID and date.

        2. Sequences of scalar values: 
            Ex:
            ---
                list[str], usually supplied as repeated keys like ==>   ?tag=red & tag=blue.
                list[int], usually supplied as repeated keys like ==>   ?version=1 & version=2.

                def get_users(
                    role: Annotated[str, Query(description="User type to filter by")],
                    loc: Annotated[List[str], Query(description="User locations to filter by")]
                    ):

                    pass

        3. Pydantic models for grouped query parameters/ grouped filters in FastAPI 0.115+, declared with Query().
        Instead of declaring each query parameter separately, we can declare a Pydantic model and use it as a single query parameter in the function signature.
        This is useful when we have multiple query parameters that are related to each other and we want to group them together.
            Ex:
            ---
                from pydantic import BaseModel
                from fastapi import Query
                from typing import Annotated

                class UserFilters(BaseModel):
                    role: str
                    loc: List[str]

                @router.get("/users-list/")
                def get_users_list(filters: Annotated[UserFilters. Query(deprecated=False)]):
                    ulist = [
                        user for user in users if user.role == filters.role and user.location in filters.loc
                    ]
                    return ulist
            
            URL: GET /users-list/?role=admin&loc=hyderabad&loc=guntur

What are the not supported types for Path and Query Parameters?
---------------------------------------------------------------
        1. Arbitrary JSON like dict not supported for Path and Query Parameters.
        Ex:
        ---
            from fastapi import Query
            from typing import Annotated

            @router.get("/items/")
            def list_items(filters: Annotated[dict, Query()]):
                return filters
        This will raise an error because dict is not a supported type for query parameters.
        Instead, we can use a Pydantic model to define the structure of the query parameters.
        Error message:
        --------------
            AssertionError: Query parameter 'filters' must be one of the supported types
'''


DOC_PARAMETER_VALIDTION = '''
parameter validation is used to validated the data given/passed to the path and query parameters.
there are some built-in validation rules provided by FastAPI for path and query parameters.

    1. max_length: This validation rule is used to specify the maximum length of a string parameter.
    2. min_length: This validation rule is used to specify the minimum length of a string parameter.
    3. regex: This validation rule is used to specify a regular expression pattern that the string parameter must match.
    4. gt: This validation rule is used to specify that a numeric parameter must be greater than a certain value.
    5. ge: This validation rule is used to specify that a numeric parameter must be greater than or equal to a certain value.
    6. lt: This validation rule is used to specify that a numeric parameter must be less than a certain value.
    7. le: This validation rule is used to specify that a numeric parameter must be less than or equal to a certain value.
    8. multiple_of: This validation rule is used to specify that a numeric parameter must be a multiple of a certain value.
'''

# Path parameter with validation metadata
@router.get(path = '/get-user-info-with-path-param-validation/{uid}/')
def get_user_info_with_validation(uid: Annotated[int, Path(deprecated=False, gt=0, le=1000)]) -> dict[str, Any]:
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

# Query parameter with validation metadata
@router.get(path = '/users-list-with-query-param-validation/')
def get_users_list(urole: Annotated[List[str],Query(alias="role", min_length=2, max_length=4)]) -> dict[str, list[dict[str, Any]]]:
    '''
    Arguments:
    ----------
        urole: List[str] = sequesnces of user roles to filter the users list.

    Returns:
    --------
        users: List[dict] = List of filtered user with the given roles.
    '''
    return {
        "users":[
            user for user in user_list if urole is not None and user['user_role'] in urole
        ]
    }
