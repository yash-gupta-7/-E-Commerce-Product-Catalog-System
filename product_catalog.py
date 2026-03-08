from collections import defaultdict

# Initial Catalog with 15 products across 4 categories (electronics, clothing, books, food)
catalog = {
    'SKU001': {'name': 'Laptop', 'price': 65000, 'category': 'electronics', 'stock': 15, 'rating': 4.5, 'tags': ['computer', 'work']},
    'SKU002': {'name': 'Smartphone', 'price': 45000, 'category': 'electronics', 'stock': 0, 'rating': 4.7, 'tags': ['mobile', 'communication']},
    'SKU003': {'name': 'Headphones', 'price': 5000, 'category': 'electronics', 'stock': 50, 'rating': 4.2, 'tags': ['audio', 'music']},
    'SKU004': {'name': 'Smartwatch', 'price': 15000, 'category': 'electronics', 'stock': 20, 'rating': 4.0, 'tags': ['wearable', 'fitness']},
    'SKU005': {'name': 'Tablet', 'price': 30000, 'category': 'electronics', 'stock': 30, 'rating': 4.4, 'tags': ['computer', 'portable']},
    
    'SKU006': {'name': 'T-Shirt', 'price': 800, 'category': 'clothing', 'stock': 100, 'rating': 4.1, 'tags': ['casual', 'summer']},
    'SKU007': {'name': 'Jeans', 'price': 2000, 'category': 'clothing', 'stock': 40, 'rating': 4.3, 'tags': ['casual', 'bottoms']},
    'SKU008': {'name': 'Jacket', 'price': 4000, 'category': 'clothing', 'stock': 0, 'rating': 4.6, 'tags': ['winter', 'outerwear']},
    'SKU009': {'name': 'Sneakers', 'price': 3000, 'category': 'clothing', 'stock': 60, 'rating': 4.5, 'tags': ['shoes', 'athletic']},
    
    'SKU010': {'name': 'Python Crash Course', 'price': 1500, 'category': 'books', 'stock': 25, 'rating': 4.8, 'tags': ['programming', 'learning']},
    'SKU011': {'name': 'Clean Code', 'price': 2000, 'category': 'books', 'stock': 15, 'rating': 4.9, 'tags': ['programming', 'software']},
    'SKU012': {'name': 'The Great Gatsby', 'price': 500, 'category': 'books', 'stock': 0, 'rating': 4.2, 'tags': ['fiction', 'classic']},
    
    'SKU013': {'name': 'Coffee Beans', 'price': 800, 'category': 'food', 'stock': 100, 'rating': 4.7, 'tags': ['beverage', 'morning']},
    'SKU014': {'name': 'Green Tea', 'price': 400, 'category': 'food', 'stock': 50, 'rating': 4.4, 'tags': ['beverage', 'health']},
    'SKU015': {'name': 'Chocolate Bar', 'price': 200, 'category': 'food', 'stock': 200, 'rating': 4.6, 'tags': ['snack', 'sweet']},
}

def search_by_tag(tag, input_catalog=None):
    """
    Returns all products containing a specific tag.
    Groups by tag using defaultdict to build an index.
    """
    if input_catalog is None:
        input_catalog = catalog
    
    tag_groups = defaultdict(dict)
    for sku, product in input_catalog.items():
        # Safe access to tags using .get()
        for t in product.get('tags', []):
            tag_groups[t][sku] = product
            
    return tag_groups.get(tag, {})

def out_of_stock(input_catalog=None):
    """
    Returns products with stock == 0 using a dict comprehension filter.
    """
    if input_catalog is None:
        input_catalog = catalog
        
    return {sku: product for sku, product in input_catalog.items() if product.get('stock', -1) == 0}

def price_range(min_price, max_price, input_catalog=None):
    """
    Filters products that fall within the specified price range.
    """
    if input_catalog is None:
        input_catalog = catalog
        
    return {
        sku: product for sku, product in input_catalog.items() 
        if min_price <= product.get('price', 0) <= max_price
    }

def category_summary(input_catalog=None):
    """
    Returns count, avg price, and avg rating for each category using defaultdict(list).
    """
    if input_catalog is None:
        input_catalog = catalog
        
    # Gather products by category
    grouped_by_category = defaultdict(list)
    for sku, product in input_catalog.items():
        category = product.get('category', 'unknown')
        grouped_by_category[category].append(product)
        
    summary = {}
    for category, products in grouped_by_category.items():
        count = len(products)
        if count > 0:
            avg_price = sum(p.get('price', 0) for p in products) / count
            avg_rating = sum(p.get('rating', 0) for p in products) / count
        else:
            avg_price = 0.0
            avg_rating = 0.0
            
        summary[category] = {
            'count': count,
            'avg_price': round(avg_price, 2),
            'avg_rating': round(avg_rating, 2)
        }
        
    return summary

def apply_discount(category, percent, input_catalog=None):
    """
    Reduces prices for a category by the given percentage using a dict comprehension.
    """
    if input_catalog is None:
        input_catalog = catalog
        
    discount_multiplier = 1 - (percent / 100.0)
    
    # Use dict comprehension to apply the discount
    updated_catalog = {
        sku: {**product, 'price': round(product.get('price', 0) * discount_multiplier, 2)}
             if product.get('category') == category else product
        for sku, product in input_catalog.items()
    }
    return updated_catalog

def merge_catalogs(catalog1, catalog2):
    """
    Merges two catalogs, handling duplicate SKUs (the second catalog overrides the first).
    Handles potentially empty catalogs safely.
    """
    if not isinstance(catalog1, dict):
        catalog1 = {}
    if not isinstance(catalog2, dict):
        catalog2 = {}
        
    # Use | operator to merge dictionaries (Python 3.9+)
    # Unpacking ** can also be used: return {**catalog1, **catalog2}
    return catalog1 | catalog2

if __name__ == "__main__":
    import pprint
    
    print("--- Default Catalog Loaded ---")
    
    print("\n1. Search by Tag ('casual'):")
    casual_products = search_by_tag('casual')
    for sku, product in casual_products.items():
        print(f"  - {sku}: {product.get('name')}")
        
    print("\n2. Out of Stock Products:")
    out_stock = out_of_stock()
    for sku, product in out_stock.items():
        print(f"  - {sku}: {product.get('name')}")
        
    print("\n3. Price Range (1000 to 5000):")
    affordable = price_range(1000, 5000)
    for sku, product in affordable.items():
        print(f"  - {sku}: {product.get('name')} (Price: {product.get('price')})")
        
    print("\n4. Category Summary:")
    summary = category_summary()
    pprint.pprint(summary)
    
    print("\n5. Apply Discount (10% off books):")
    discounted_catalog = apply_discount('books', 10)
    for sku, product in discounted_catalog.items():
        if product.get('category') == 'books':
            print(f"  - {sku}: {product.get('name')} | New Price: {product.get('price')}")
            
    print("\n6. Merge Catalogs:")
    new_products = {
        'SKU016': {'name': 'T-Shirt V2', 'price': 900, 'category': 'clothing', 'stock': 50, 'rating': 4.0, 'tags': ['casual', 'summer']},
        'SKU001': {'name': 'Laptop Updated', 'price': 62000, 'category': 'electronics', 'stock': 20, 'rating': 4.6, 'tags': ['computer', 'work']}
    }
    merged_catalog = merge_catalogs(catalog, new_products)
    print(f"  - Original catalog size: {len(catalog)}")
    print(f"  - New catalog size: {len(new_products)}")
    print(f"  - Merged catalog size: {len(merged_catalog)}")
    print(f"  - Updated SKU001 Name: {merged_catalog.get('SKU001', {}).get('name')}")
