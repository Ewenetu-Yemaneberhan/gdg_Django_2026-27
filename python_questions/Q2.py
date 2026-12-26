prices = [120, 45, 300, 85, 150]

def get_expensive_products(prices):
    return [price for price in prices if price > 100]

expensive_products = get_expensive_products(prices)

print("Expensive products:", expensive_products)