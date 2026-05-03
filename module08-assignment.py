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
    "Cloud Infrastructure": 200,
    "Cybersecurity": 225,
    "Mobile Development": 160,
    "IT Consulting": 140
}

# TODO 2: Create customer dictionaries
customer1 = {
    "company_name": "Apex Industries",
    "contact_person": "Sarah Johnson",
    "email": "sarah.johnson@apex.com",
    "phone": "555-101-2020"
}
customer2 = {
    "company_name": "BlueStar Logistics",
    "contact_person": "Marcus Lee",
    "email": "marcus.lee@bluestar.com",
    "phone": "555-202-3030"
}
customer3 = {
    "company_name": "Crestview Financial",
    "contact_person": "Priya Patel",
    "email": "priya.patel@crestview.com",
    "phone": "555-303-4040"
}
customer4 = {
    "company_name": "Dynamo Retail",
    "contact_person": "Tom Harris",
    "email": "tom.harris@dynamo.com",
    "phone": "555-404-5050"
}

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
for cid in customers:
    print("ID:", cid)
    print("Company:", customers[cid]["company_name"])
    print("Contact:", customers[cid]["contact_person"])
    print("Email:", customers[cid]["email"])
    print("Phone:", customers[cid]["phone"])
    print()

# TODO 5: Look up specific customers
c002_info = customers["C002"]
c003_contact = customers["C003"]["contact_person"]
c999_info = customers.get("C999", "Customer not found")

print("\n\nCustomer Lookups:")
print("-" * 60)
print("C002 Info:", c002_info)
print("C003 Contact Person:", c003_contact)
print("C999 Lookup:", c999_info)

# TODO 6: Update customer information
customers["C001"]["phone"] = "555-111-9999"
customers["C002"]["industry"] = "Logistics"

print("\n\nUpdating Customer Information:")
print("-" * 60)
print("C001 new phone:", customers["C001"]["phone"])
print("C002 with industry added:", customers["C002"])

# TODO 7: Create project dictionaries for each customer
project1 = {"name": "Website Redesign", "service": "Web Development", "hours": 120, "budget": 18000, "status": "completed"}
project2 = {"name": "Security Audit", "service": "Cybersecurity", "hours": 40, "budget": 9000, "status": "completed"}
project3 = {"name": "Logistics Dashboard", "service": "Data Analysis", "hours": 80, "budget": 14000, "status": "active"}
project4 = {"name": "Cloud Migration", "service": "Cloud Infrastructure", "hours": 200, "budget": 40000, "status": "active"}
project5 = {"name": "Mobile App", "service": "Mobile Development", "hours": 300, "budget": 48000, "status": "active"}
project6 = {"name": "IT Strategy", "service": "IT Consulting", "hours": 60, "budget": 8400, "status": "completed"}
project7 = {"name": "E-Commerce Site", "service": "Web Development", "hours": 180, "budget": 27000, "status": "pending"}
project8 = {"name": "Data Reporting", "service": "Data Analysis", "hours": 90, "budget": 15750, "status": "pending"}

projects = {
    "C001": [project1, project2],
    "C002": [project3, project4],
    "C003": [project5, project6],
    "C004": [project7, project8]
}

print("\n\nProject Information:")
print("-" * 60)
for cid in projects:
    print("Customer:", cid)
    for p in projects[cid]:
        print(" -", p["name"], "| Service:", p["service"], "| Hours:", p["hours"], "| Budget: $" + str(p["budget"]))
    print()

# TODO 8: Calculate project costs
print("\n\nProject Cost Calculations:")
print("-" * 60)
for cid in projects:
    print("Customer:", cid)
    for p in projects[cid]:
        rate = services[p["service"]]
        cost = rate * p["hours"]
        print(" -", p["name"], ":", p["hours"], "hrs x $" + str(rate) + "/hr = $" + str(cost))
    print()

# TODO 9: Customer statistics using dictionary methods
print("\n\nCustomer Statistics:")
print("-" * 60)
print("Customer IDs:")
for cid in customers.keys():
    print(" -", cid)

print("Customer Companies:")
for info in customers.values():
    print(" -", info["company_name"])

print("Total Customers:", len(customers))

# TODO 10: Service usage analysis
service_counts = {}
for cid in projects:
    for p in projects[cid]:
        service = p["service"]
        if service in service_counts:
            service_counts[service] = service_counts[service] + 1
        else:
            service_counts[service] = 1

print("\n\nService Usage Analysis:")
print("-" * 60)
for service in service_counts:
    print(service + ":", service_counts[service], "project(s)")

# TODO 11: Financial aggregations
all_budgets = []
all_hours = []
for cid in projects:
    for p in projects[cid]:
        all_budgets.append(p["budget"])
        all_hours.append(p["hours"])

total_hours = sum(all_hours)
total_budget = sum(all_budgets)
avg_budget = total_budget / len(all_budgets)
max_budget = max(all_budgets)
min_budget = min(all_budgets)

print("\n\nFinancial Summary:")
print("-" * 60)
print("Total Hours:", total_hours)
print("Total Budget: $" + str(total_budget))
print("Average Budget: $" + str(avg_budget))
print("Most Expensive Budget: $" + str(max_budget))
print("Least Expensive Budget: $" + str(min_budget))

# TODO 12: Customer summary report
print("\n\nCustomer Summary Report:")
print("-" * 60)
for cid in customers:
    info = customers[cid]
    proj_list = projects[cid]
    num_projects = len(proj_list)

    cust_hours = 0
    cust_budget = 0
    for p in proj_list:
        cust_hours = cust_hours + p["hours"]
        cust_budget = cust_budget + p["budget"]

    print("Customer:", info["company_name"], "(" + cid + ")")
    print("  Contact:", info["contact_person"])
    print("  Email:", info["email"])
    print("  Number of Projects:", num_projects)
    print("  Total Hours:", cust_hours)
    print("  Total Budget: $" + str(cust_budget))
    print()

# TODO 13: Create rate adjustments using dictionary comprehension
adjusted_rates = {service: rate * 1.1 for service, rate in services.items()}

print("\n\nAdjusted Service Rates (10% increase):")
print("-" * 60)
for service in adjusted_rates:
    print(service + ": $" + str(adjusted_rates[service]))

# TODO 14: Filter customers using dictionary comprehension
active_customers = {cid: info for cid, info in customers.items() if cid in projects}

print("\n\nActive Customers (with projects):")
print("-" * 60)
for cid in active_customers:
    print(cid, "-", active_customers[cid]["company_name"])

# TODO 15: Create project summaries using dictionary comprehension
customer_budgets = {cid: sum(p["budget"] for p in projects[cid]) for cid in projects}

print("\n\nCustomer Budget Totals:")
print("-" * 60)
for cid in customer_budgets:
    print(cid + ": $" + str(customer_budgets[cid]))

# TODO 16: Service pricing tiers using dictionary comprehension
service_tiers = {service: "Premium" if rate >= 200 else "Standard" for service, rate in services.items()}

print("\n\nService Pricing Tiers:")
print("-" * 60)
for service in service_tiers:
    print(service + ":", service_tiers[service])

# TODO 17: Customer validation function
def validate_customer(customer_dict):
    required_fields = ["company_name", "contact_person", "email", "phone"]
    for field in required_fields:
        if field not in customer_dict:
            return False
    return True

print("\n\nCustomer Validation:")
print("-" * 60)
for cid in customers:
    print(cid + ":", validate_customer(customers[cid]))

# TODO 18: Project status tracking with loops and conditionals
status_counts = {"active": 0, "completed": 0, "pending": 0}
for cid in projects:
    for p in projects[cid]:
        if p["status"] == "active":
            status_counts["active"] = status_counts["active"] + 1
        if p["status"] == "completed":
            status_counts["completed"] = status_counts["completed"] + 1
        if p["status"] == "pending":
            status_counts["pending"] = status_counts["pending"] + 1

print("\n\nProject Status Summary:")
print("-" * 60)
for status in status_counts:
    print(status + ":", status_counts[status])

# TODO 19: Budget analysis function with aggregation
def analyze_customer_budgets(projects_dict):
    budget_analysis = {}
    for cid in projects_dict:
        total = 0
        count = len(projects_dict[cid])
        for p in projects_dict[cid]:
            total = total + p["budget"]
        average = total / count
        budget_analysis[cid] = {"total": total, "average": average, "count": count}
    return budget_analysis

print("\n\nDetailed Budget Analysis:")
print("-" * 60)
budget_analysis = analyze_customer_budgets(projects)
for cid in budget_analysis:
    print(cid + ":", budget_analysis[cid])

# TODO 20: Service recommendation system
def recommend_services(customer_id, customers, projects, services):
    if customer_id not in projects:
        return []
    used_services = []
    for p in projects[customer_id]:
        used_services.append(p["service"])
    recommendations = []
    for service in services:
        if service not in used_services:
            recommendations.append(service)
    return recommendations

print("\n\nService Recommendations:")
print("-" * 60)
for cid in customers:
    print(cid + ":", recommend_services(cid, customers, projects, services))