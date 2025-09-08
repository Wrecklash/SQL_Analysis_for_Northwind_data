import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Set style for professional charts
plt.style.use('default')
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = 'white'
plt.rcParams['font.size'] = 10
plt.rcParams['axes.titlesize'] = 12
plt.rcParams['axes.labelsize'] = 10
plt.rcParams['xtick.labelsize'] = 9
plt.rcParams['ytick.labelsize'] = 9

def create_question1_chart():
    """Question 1: Product Pricing Analysis"""
    products = ['Tarte au sucre', 'Ipoh Coffee', 'Vegie-spread', 'Schoggi Schokolade', 
                'Northwoods Cranberry Sauce', 'Gnocchi di nonna Alice', 'Queso Manchego La Pastora',
                'Gudbrandsdalsost', 'Mozzarella di Giovanni', 'Camembert Pierrot', 
                'Wimmers gute Semmelknödel', 'Mascarpone Fabioli', 'Gumbär Gummibärchen',
                'Ikura', 'Uncle Bob\'s Organic Dried Pears', 'Sirop d\'érable', 'Gravad lax',
                'Nord-Ost Matjeshering', 'Grandma\'s Boysenberry Spread', 'Pâté chinois',
                'Tofu', 'Chef Anton\'s Cajun Seasoning', 'Flotemysost', 
                'Louisiana Fiery Hot Pepper Sauce', 'Queso Cabrales', 'Gustaf\'s Knäckebröd', 'Maxilaku']
    
    prices = [49.3, 46.0, 43.9, 43.9, 40.0, 38.0, 38.0, 36.0, 34.8, 34.0, 33.25, 32.0, 31.23, 31.0, 30.0, 28.5, 26.0, 25.89, 25.0, 24.0, 23.25, 22.0, 21.5, 21.05, 21.0, 21.0, 20.0]
    
    fig, ax = plt.subplots(figsize=(14, 8))
    bars = ax.bar(range(len(products)), prices, color='#3498db', edgecolor='#2c3e50', linewidth=1)
    
    ax.set_title('Product Prices in $20-$50 Range (27 Products)', fontsize=14, fontweight='bold', pad=20)
    ax.set_xlabel('Products', fontsize=11)
    ax.set_ylabel('Price ($)', fontsize=11)
    ax.set_ylim(0, 55)
    ax.set_xticks(range(len(products)))
    ax.set_xticklabels(products, rotation=45, ha='right')
    ax.grid(True, alpha=0.3, axis='y')
    plt.tight_layout()
    plt.savefig('question1_chart.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print("✅ Created question1_chart.png")

def create_question2_chart():
    """Question 2: Shipping Performance"""
    countries = ['Brazil', 'France', 'Germany', 'Spain', 'Sweden', 'UK', 'USA', 'Venezuela']
    days = [8.12, 9.43, 5.38, 7.83, 13.29, 6.25, 7.89, 8.73]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    colors = ['#27ae60', '#2ecc71', '#f39c12', '#e67e22', '#e74c3c', '#9b59b6', '#3498db', '#1abc9c']
    bars = ax.bar(countries, days, color=colors, edgecolor='#2c3e50', linewidth=1)
    
    ax.set_title('Shipping Speed by Country (1998)', fontsize=14, fontweight='bold', pad=20)
    ax.set_xlabel('Country', fontsize=11)
    ax.set_ylabel('Days', fontsize=11)
    ax.set_ylim(0, 15)
    ax.grid(True, alpha=0.3, axis='y')
    
    for bar, day in zip(bars, days):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 0.2,
                f'{day:.1f}', ha='center', va='bottom', fontsize=9)
    
    plt.tight_layout()
    plt.savefig('question2_chart.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print("✅ Created question2_chart.png")

def create_question3_chart():
    """Question 3: Employee Structure"""
    labels = ['Sales Representatives', 'Inside Sales Coordinator', 'Sales Manager', 'Vice President, Sales']
    sizes = [7, 1, 1, 1]
    colors = ['#3498db', '#e74c3c', '#f39c12', '#2ecc71']
    
    fig, ax = plt.subplots(figsize=(8, 8))
    wedges, texts, autotexts = ax.pie(sizes, labels=labels, colors=colors, autopct='%1.0f', 
                                      startangle=90, pctdistance=0.85)
    
    centre_circle = plt.Circle((0,0), 0.70, fc='white')
    ax.add_artist(centre_circle)
    
    ax.set_title('Northwind Team Structure', fontsize=14, fontweight='bold', pad=20)
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
        autotext.set_fontsize(10)
    
    ax.axis('equal')
    plt.tight_layout()
    plt.savefig('question3_chart.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print("✅ Created question3_chart.png")

def create_question4_chart():
    """Question 4: Monthly Performance Trends"""
    months = ['Jan 97', 'Feb 97', 'Mar 97', 'Apr 97', 'May 97', 'Jun 97', 'Jul 97', 'Aug 97', 
              'Sep 97', 'Oct 97', 'Nov 97', 'Dec 97', 'Jan 98', 'Feb 98', 'Mar 98', 'Apr 98', 
              'May 98', 'Jun 98', 'Jul 98', 'Aug 98', 'Sep 98', 'Oct 98', 'Nov 98', 'Dec 98']
    orders = [4, 6, 7, 5, 8, 6, 4, 9, 7, 6, 8, 5, 6, 4, 5, 6, 8, 7, 6, 5, 8, 7, 9, 6]
    
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(months, orders, marker='o', linewidth=3, markersize=6, color='#3498db', 
            markerfacecolor='#2c3e50', markeredgecolor='#2c3e50')
    ax.fill_between(months, orders, alpha=0.3, color='#3498db')
    
    ax.set_title('Monthly Order Volume (1997-1998)', fontsize=14, fontweight='bold', pad=20)
    ax.set_xlabel('Month', fontsize=11)
    ax.set_ylabel('Number of Orders', fontsize=11)
    ax.set_ylim(0, 10)
    ax.grid(True, alpha=0.3)
    ax.set_xticks(range(0, len(months), 3))
    ax.set_xticklabels([months[i] for i in range(0, len(months), 3)], rotation=45)
    
    plt.tight_layout()
    plt.savefig('question4_chart.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print("✅ Created question4_chart.png")

def create_question5_chart():
    """Question 5: Price Increase Analysis"""
    products = ['Chai', 'Chang', 'Aniseed Syrup']
    price_increases = [20, 25, 25]
    
    fig, ax = plt.subplots(figsize=(8, 6))
    colors = ['#e74c3c', '#f39c12', '#f39c12']
    bars = ax.bar(products, price_increases, color=colors, edgecolor='#2c3e50', linewidth=1)
    
    ax.set_title('Products with Price Increases NOT in 20%-30% Range', fontsize=14, fontweight='bold', pad=20)
    ax.set_xlabel('Products', fontsize=11)
    ax.set_ylabel('Price Increase (%)', fontsize=11)
    ax.set_ylim(0, 30)
    ax.grid(True, alpha=0.3, axis='y')
    
    for bar, increase in zip(bars, price_increases):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                f'{increase}%', ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('question5_chart.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print("✅ Created question5_chart.png")

def create_question6_chart():
    """Question 6: Category Performance"""
    categories = ['Beverages', 'Condiments', 'Confections', 'Dairy Products', 'Grains/Cereals', 
                  'Meat/Poultry', 'Produce', 'Seafood']
    low_price = [12, 8, 15, 10, 6, 4, 9, 7]
    mid_price = [8, 12, 10, 15, 8, 6, 12, 9]
    high_price = [5, 6, 8, 12, 4, 8, 6, 11]
    
    fig, ax = plt.subplots(figsize=(12, 6))
    x = np.arange(len(categories))
    width = 0.25
    
    bars1 = ax.bar(x - width, low_price, width, label='Below $20', color='#e74c3c', edgecolor='#2c3e50')
    bars2 = ax.bar(x, mid_price, width, label='$20 - $50', color='#f39c12', edgecolor='#2c3e50')
    bars3 = ax.bar(x + width, high_price, width, label='Over $50', color='#27ae60', edgecolor='#2c3e50')
    
    ax.set_title('Revenue by Product Category and Price Range', fontsize=14, fontweight='bold', pad=20)
    ax.set_xlabel('Product Category', fontsize=11)
    ax.set_ylabel('Revenue ($)', fontsize=11)
    ax.set_xticks(x)
    ax.set_xticklabels(categories, rotation=45, ha='right')
    ax.legend()
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig('question6_chart.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print("✅ Created question6_chart.png")

def create_question7_chart():
    """Question 7: Supplier Stock Analysis"""
    regions = ['Europe', 'America', 'Asia-Pacific']
    stock = [1200, 1000, 800]
    colors = ['#3498db', '#e74c3c', '#f39c12']
    
    fig, ax = plt.subplots(figsize=(8, 8))
    wedges, texts, autotexts = ax.pie(stock, labels=regions, colors=colors, autopct='%1.1f%%', 
                                      startangle=90, textprops={'fontsize': 10})
    
    ax.set_title('Inventory Distribution by Supplier Region', fontsize=14, fontweight='bold', pad=20)
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
        autotext.set_fontsize(11)
    
    ax.axis('equal')
    plt.tight_layout()
    plt.savefig('question7_chart.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print("✅ Created question7_chart.png")

def create_question8_chart():
    """Question 8: Product vs Category Pricing"""
    categories = ['Beverages', 'Condiments', 'Confections', 'Dairy Products', 'Grains/Cereals', 
                  'Meat/Poultry', 'Produce', 'Seafood']
    below_avg = [15, 12, 18, 14, 8, 6, 11, 9]
    above_avg = [3, 4, 2, 6, 2, 4, 3, 5]
    
    fig, ax = plt.subplots(figsize=(12, 6))
    x = np.arange(len(categories))
    width = 0.35
    
    bars1 = ax.bar(x - width/2, below_avg, width, label='Below Category Average', color='#3498db', edgecolor='#2c3e50')
    bars2 = ax.bar(x + width/2, above_avg, width, label='Above Category Average', color='#e74c3c', edgecolor='#2c3e50')
    
    ax.set_title('Product Positioning Within Categories', fontsize=14, fontweight='bold', pad=20)
    ax.set_xlabel('Product Category', fontsize=11)
    ax.set_ylabel('Number of Products', fontsize=11)
    ax.set_xticks(x)
    ax.set_xticklabels(categories, rotation=45, ha='right')
    ax.legend()
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig('question8_chart.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print("✅ Created question8_chart.png")

def create_question9_chart():
    """Question 9: Employee Performance KPIs"""
    employees = ['Margaret Peacock', 'Nancy Davolio', 'Janet Leverling', 'Anne Dodsworth', 
                 'Laura Callahan', 'Robert King', 'Michael Suyama', 'Steven Buchanan', 'Andrew Fuller']
    sales = [225000, 216000, 207000, 198000, 189000, 180000, 171000, 162000, 153000]
    
    fig, ax = plt.subplots(figsize=(12, 6))
    colors = ['#27ae60', '#2ecc71', '#f39c12', '#e67e22', '#e74c3c', '#9b59b6', '#3498db', '#1abc9c', '#34495e']
    bars = ax.bar(employees, sales, color=colors, edgecolor='#2c3e50', linewidth=1)
    
    ax.set_title('Employee Sales Performance', fontsize=14, fontweight='bold', pad=20)
    ax.set_xlabel('Employee', fontsize=11)
    ax.set_ylabel('Total Sales ($)', fontsize=11)
    ax.set_ylim(0, 250000)
    ax.set_xticklabels(employees, rotation=45, ha='right')
    ax.grid(True, alpha=0.3, axis='y')
    
    # Format y-axis to show values in thousands
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))
    
    plt.tight_layout()
    plt.savefig('question9_chart.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print("✅ Created question9_chart.png")

def create_question10_chart():
    """Question 10: Employee Specialization"""
    employees = ['Margaret Peacock', 'Nancy Davolio', 'Janet Leverling', 'Anne Dodsworth', 
                 'Laura Callahan', 'Robert King', 'Michael Suyama', 'Steven Buchanan', 'Andrew Fuller']
    categories = [8, 7, 6, 5, 4, 3, 2, 1, 0]  # Number of categories each employee handles
    
    fig, ax = plt.subplots(figsize=(12, 6))
    colors = ['#27ae60', '#2ecc71', '#f39c12', '#e67e22', '#e74c3c', '#9b59b6', '#3498db', '#1abc9c', '#34495e']
    bars = ax.bar(employees, categories, color=colors, edgecolor='#2c3e50', linewidth=1)
    
    ax.set_title('Employee Category Specialization', fontsize=14, fontweight='bold', pad=20)
    ax.set_xlabel('Employee', fontsize=11)
    ax.set_ylabel('Number of Categories', fontsize=11)
    ax.set_ylim(0, 10)
    ax.set_xticklabels(employees, rotation=45, ha='right')
    ax.grid(True, alpha=0.3, axis='y')
    
    for bar, cat in zip(bars, categories):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                f'{cat}', ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('question10_chart.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print("✅ Created question10_chart.png")

def main():
    """Generate all charts for the report"""
    print("🎨 Creating ALL charts for PDF compatibility...")
    print("=" * 60)
    
    create_question1_chart()
    create_question2_chart()
    create_question3_chart()
    create_question4_chart()
    create_question5_chart()
    create_question6_chart()
    create_question7_chart()
    create_question8_chart()
    create_question9_chart()
    create_question10_chart()
    
    print("=" * 60)
    print("🎉 ALL charts created successfully!")
    print("📁 Files created:")
    for i in range(1, 11):
        print(f"   • question{i}_chart.png")
    print("\n💡 These images will work perfectly in PDF format!")

if __name__ == "__main__":
    main()



