from . import main, magazines, sales, stock, customers, queries

def register_routes(app):
    main.setup(app)
    magazines.setup(app)
    sales.setup(app)
    stock.setup(app)
    customers.setup(app)
    queries.setup(app)
