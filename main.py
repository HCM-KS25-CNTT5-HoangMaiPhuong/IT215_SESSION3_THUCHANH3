from fastapi import FastAPI

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "is_available": True,
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "is_available": True,
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "is_available": True,
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "is_available": False,
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019,
        "is_available": False,
    },
]


@app.get("/health")
def check_health():
    return {"status": "success", "messagee": "Library API is running"}


@app.get("/books")
def list_book():
    return {"status": "success", "message": "Lấy danh sách thành công", "data": books}


@app.get("/books/available")
def get_available():
    available_books = [book for book in books if book["is_available"]]

    return {
        "status": "success",
        "message": "Lấy danh sách thành công",
        "data": available_books,
    }


@app.get("/books/borrowed")
def get_borrowed():
    borrowed_books = [book for book in books if not book["is_available"]]
    return {
        "status": "success",
        "message": "Lấy danh sách thành công",
        "data": borrowed_books,
    }


@app.get("/books/statistics")
def get_statistics():
    available_books = [book for book in books if book["is_available"]]
    borrowed_books = [book for book in books if not book["is_available"]]
    return {
        "status": "success",
        "message": "Lấy danh sách thành công",
        "data": {
            "total_books": len(books),
            "available_books": len(available_books),
            "borrowed_books": len(borrowed_books),
        },
    }


@app.get("/books/categories")
def get_categories():
    categories = set([book["category"] for book in books])

    return {
        "status": "success",
        "message": "Lấy danh sách thành công",
        "data": categories,
    }


@app.get("/books/latest")
def get_latest_book():
    latest_book = max(books, key=lambda book: book["year"], default=None)
    if not latest_book:
        return {"status": "success", "message": "No books available"}
    return {
        "status": "success",
        "message": "Lấy danh sách thành công",
        "data": {"latest_book": latest_book},
    }
