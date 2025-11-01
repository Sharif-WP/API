from flask import Blueprint, jsonify, request

# Create blueprint
books_bp = Blueprint('books', __name__)

# In-memory storage (for demo purposes)
books = [
    {"id":1, "title":"The Greatest Gatsby", "author": "F. Scott Fitzgerald"},
    {"id":2, "title": "To kill a Mockingbird", "author": "Harper Lee"} 
]

#GET- Get all books
@books_bp.route('/books', methods=['GET'])
def get_books():
    return jsonify(books)

#Get- get a specific book by ID
@books_bp.route('/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    book = next((b for b in books if b['id'] == book_id), None)
    if book:
        return jsonify(book)
    return jsonify({"error": "Book not found"}), 404

#POST - Add a new book
@books_bp.route('/books', methods=['POST'])
def add_book():
    data = request.get_json()
    
    if not data or 'title' not in data or 'author' not in data:
        return jsonify({"error": "Title and author are required"}), 400
    
    new_book = {
        "id": len(books) + 1,
        "title": data['title'],
        "author": data['author']
    }
    books.append(new_book)
    return jsonify(new_book), 201

#PUT- update a book
@books_bp.route('/books/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    book = next((b for b in books if b['id'] == book_id), None)
    if not book:
        return jsonify({"error": "Book not found"}), 404
    
    data = request.get_json()
    if 'title' in data:
        book['title'] = data['title']
    if 'author' in data:
        book['author'] = data['author']
        
    return jsonify(book)

#DELETE - remove a book
@books_bp.route('/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    global books
    books = [b for b in books if b['id'] != book_id]
    return jsonify({"message": "Book deleted"})
