from fastapi import FastAPI
from pydantic import BaseModel
from products import products
from products import list_of_ids
from db import products_collection, users_collection

app = FastAPI()

# Global variables are passed here
users = []
cart = {}


# Pydantic models for the ecommerce site
class User(BaseModel):
    username: str
    email: str
    password: str


class LoginCredentials(BaseModel):
    email: str
    password: str


class CartItem(BaseModel):
    user_id: int
    product_id: int
    quantity: int


# Home page
@app.get("/")
def read_root():
    return {"message": "Welcome tour E-commerce API"}


# List of sample products endpoint
@app.get("/products")
def get_products():
    # Get all products from database
    products = products_collection.find().to_list()
    # Response
    return {"products": products}


@app.get("/products/{product_id}")
def get_product_by_id(product_id: int):
    # Return {"product_id": product_id}
    for product in products:
        if product["id"] == product_id:
            return {"products": product}
    else:
        return {"Message": "Product not found. Enter correct ID"}


# Users basic auth simulation
@app.post("/register")
def register_user(user: User):
    users.append(user.model_dump())
    return {"message": "You are Registered Successfully"}


@app.post("/login")
def user_login(login_credentials: LoginCredentials):
    for existing_user in users:
        if (
            existing_user["email"] == login_credentials.email
            and existing_user["password"] == login_credentials.password
        ):
            return {"Message": "Successful Login"}
    else:
        return {"Message": "Invalid Login Credentials"}


# Cart Simulation
@app.post("/cart")
def add_to_cart(item: CartItem):
    if item.product_id not in list_of_ids:
        return {"Error": "Product not found"}
    if item.user_id not in cart:
        cart[item.user_id] = []
        cart[item.user_id].append(item.model_dump())
        return {"Message": "Product addded to cart"}


@app.get("/cart/{user_id}")
def get_cart_by_id(user_id: int):
    if user_id in cart:
        return cart[user_id]
    else:
        return []
