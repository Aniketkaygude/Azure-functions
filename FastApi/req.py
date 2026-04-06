from fastapi import APIRouter, Request, Header, Cookie, Form, File, UploadFile
from pydantic import BaseModel

router = APIRouter()

# Body schema
class User(BaseModel):
    name: str
    age: int

@router.post("/test/{id}")
async def full_example(
    id: int,                             # ✅ PATH PARAM
    q: str,                              # ✅ QUERY PARAM
    user: User,                          # ✅ JSON BODY
    token: str = Header(),               # ✅ HEADER
    session_id: str = Cookie(),          # ✅ COOKIE
    username: str = Form(),              # ✅ FORM DATA
    file: UploadFile = File(),           # ✅ FILE UPLOAD
    request: Request                     # ✅ FULL REQUEST OBJECT
):
    raw_body = await request.json()      # raw body (optional)

    return {
        "path": id,
        "query": q,
        "json_body": user,
        "header": token,
        "cookie": session_id,
        "form": username,
        "file_name": file.filename,
        "all_query": dict(request.query_params),
        "all_headers": dict(request.headers),
        "all_cookies": request.cookies,
        "raw_body": raw_body
    }




from fastapi import APIRouter, Request

router = APIRouter()

@router.post("/test/{id}")
async def full_request(id: int, request: Request):

    # ✅ Path param
    path_param = id

    # ✅ Query params
    query_params = dict(request.query_params)

    # ✅ Headers
    headers = dict(request.headers)

    # ✅ Cookies
    cookies = request.cookies

    # ✅ JSON body
    try:
        json_body = await request.json()
    except:
        json_body = None

    # ✅ Form data
    form_data = await request.form()

    # ✅ Files (if any)
    files = {}
    for key, value in form_data.items():
        if hasattr(value, "filename"):
            files[key] = value.filename

    return {
        "path": path_param,
        "query": query_params,
        "headers": headers,
        "cookies": cookies,
        "json_body": json_body,
        "form_data": dict(form_data),
        "files": files
    }


from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"msg": "Hello"}