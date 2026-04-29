# Module 8 Assignment: Data Lookup with Dictionaries & Basic Aggregation
# GlobalTech Solutions Customer Management System

# Welcome message
print("=" * 60)
print("GLOBALTECH SOLUTIONS - CUSTOMER MANAGEMENT SYSTEM")
print("=" * 60)

# TODO 1: Create a dictionary of service categories and hourly rates
services = {
    "Web Development": 150,
    "Data Analysis": 175,
    "Cybersecurity": 200,
    "Cloud Computing": 180,
    "IT Support": 100
}

# TODO 2: Create customer dictionaries
customer1 = {"company_name": "ABC Corp", "contact_person": "John Smith", "email": "john@abc.com", "phone": "111-111-1111"}
customer2 = {"company_name": "XYZ Inc", "contact_person": "Sarah Lee", "email": "sarah@xyz.com", "phone": "222-222-2222"}
customer3 = {"company_name": "Tech Solutions", "contact_person": "Mike Brown", "email": "mike@tech.com", "phone": "333-333-3333"}
customer4 = {"company_name": "DataWorks", "contact_person": "Emily Davis", "email": "emily@data.com", "phone": "444-444-4444"}

# TODO 3: Create a master customers dictionary
customers = {
    "C001": customer1,
    "C002": customer2,
    "C003": customer3,
    "C004": customer4
}

# TODO 4: Display all customers
print("\nAll Customers:")
print("-" * 60)
for cid, info in customers.items():
    print(cid, info)

# TODO 5: Look up specific customers
c002_info = customers["C002"]
c003_contact = customers["C003"]["contact_person"]
c999_info = customers.get("C999", "Customer not found")

print("\n\nCustomer Lookups:")
print("-" * 60)
print(c002_info)
print(c003_contact)
print(c999_info)

# TODO 6: Update customer information
customers["C001"]["phone"] = "999-999-9999"
customers["C002"]["industry"] = "Technology"

print("\n\nUpdating Customer Information:")
print("-" * 60)
print(customers["C001"])
print(customers["C002"])

# TODO 7: Create project dictionaries
projects = {
    "C001": [{"name": "Website", "service": "Web Development", "hours": 100, "budget": 15000}],
    "C002": [{"name": "Security Audit", "service": "Cybersecurity", "hours": 80, "budget": 16000}],
    "C003": [{"name": "Data Report", "service": "Data Analysis", "hours": 60, "budget": 10500}],
    "C004": [{"name": "Cloud Setup", "service": "Cloud Computing", "hours": 90, "budget": 16200}]
}

print("\n\nProject Information:")
print("-" * 60)
print(projects)

# TODO 8: Calculate project costs
print("\n\nProject Cost Calculations:")
print("-" * 60)
for cid, plist in projects.items():
    for p in plist:
        rate = services[p["service"]]
        cost = rate * p["hours"]
        print(p["name"], "-", cost)

# TODO 9: Customer statistics using dictionary methods
print("\n\nCustomer Statistics:")
print("-" * 60)
print("Customer IDs:", list(customers.keys()))
print("Companies:", [c["company_name"] for c in customers.values()])
print("Total customers:", len(customers))

# TODO 10: Service usage analysis
service_counts = {}
for plist in projects.values():
    for p in plist:
        s = p["service"]
        service_counts[s] = service_counts.get(s, 0) + 1

print("\n\nService Usage Analysis:")
print("-" * 60)
print(service_counts)

# TODO 11: Financial aggregations
total_hours = 0
total_budget = 0
budgets = []

for plist in projects.values():
    for p in plist:
        total_hours += p["hours"]
        total_budget += p["budget"]
        budgets.append(p["budget"])

avg_budget = total_budget / len(budgets)
max_budget = max(budgets)
min_budget = min(budgets)

print("\n\nFinancial Summary:")
print("-" * 60)
print(total_hours, total_budget, avg_budget, max_budget, min_budget)

# TODO 12: Customer summary report
print("\n\nCustomer Summary Report:")
print("-" * 60)
for cid, plist in projects.items():
    total_h = sum(p["hours"] for p in plist)
    total_b = sum(p["budget"] for p in plist)
    print(cid, customers[cid]["company_name"], len(plist), total_h, total_b)

# TODO 13: Create rate adjustments using dictionary comprehension
adjusted_rates = {service: rate * 1.1 for service, rate in services.items()}

print("\n\nAdjusted Service Rates (10% increase):")
print("-" * 60)
print(adjusted_rates)

# TODO 14: Filter customers using dictionary comprehension
active_customers = {cid: customers[cid] for cid in projects}

print("\n\nActive Customers (with projects):")
print("-" * 60)
print(active_customers)

# TODO 15: Create project summaries using dictionary comprehension
customer_budgets = {cid: sum(p["budget"] for p in plist) for cid, plist in projects.items()}

print("\n\nCustomer Budget Totals:")
print("-" * 60)
print(customer_budgets)

# TODO 16: Service pricing tiers using dictionary comprehension
service_tiers = {
    service: "Premium" if rate >= 200 else "Standard" if rate >= 100 else "Basic"
    for service, rate in services.items()
}

print("\n\nService Pricing Tiers:")
print("-" * 60)
print(service_tiers)

# TODO 17: Customer validation function
def validate_customer(customer_dict):
    required = ["company_name", "contact_person", "email", "phone"]
    for field in required:
        if field not in customer_dict:
            return False
    return True

print("\n\nCustomer Validation:")
print("-" * 60)
for cid, c in customers.items():
    print(cid, validate_customer(c))

# TODO 18: Project status tracking
status_counts = {"active": 0, "completed": 0, "pending": 0}

for plist in projects.values():
    for p in plist:
        if p["hours"] > 80:
            p["status"] = "active"
        elif p["hours"] > 60:
            p["status"] = "pending"
        else:
            p["status"] = "completed"

        status_counts[p["status"]] += 1

print("\n\nProject Status Summary:")
print("-" * 60)
print(status_counts)

# TODO 19: Budget analysis function
def analyze_customer_budgets(projects_dict):
    result = {}
    for cid, plist in projects_dict.items():
        total = sum(p["budget"] for p in plist)
        count = len(plist)
        avg = total / count
        result[cid] = {"total": total, "average": avg, "count": count}
    return result

print("\n\nDetailed Budget Analysis:")
print("-" * 60)
print(analyze_customer_budgets(projects))

# TODO 20: Service recommendation system
def recommend_services(customer_id, customers, projects, services):
    used = [p["service"] for p in projects.get(customer_id, [])]
    rec = []
    for s in services:
        if s not in used:
            rec.append(s)
    return rec

print("\n\nService Recommendations:")
print("-" * 60)
print(recommend_services("C001", customers, projects, services))