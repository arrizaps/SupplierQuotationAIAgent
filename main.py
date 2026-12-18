import pandas as pd

# Load supplier quotations
quotations = pd.read_csv("supplier_quotation.csv")

# Load reference costs
reference = pd.read_csv("reference_costs.csv")

# Combine datasets using component ID
cost_data = pd.merge(
    quotations,
    reference,
    on="component_id",
    how="left"
)

print("Supplier Quotation Data:")
print(cost_data.to_string(index=False))

# Calculate total cost variance
cost_data["price_variance"] = (
    cost_data["quoted_price"]
    - cost_data["reference_price"]
)

# Calculate percentage variance
cost_data["variance_percentage"] = (
    cost_data["price_variance"]
    / cost_data["reference_price"]
) * 100

# Calculate individual cost differences
cost_data["material_variance"] = (
    cost_data["material_cost"]
    - cost_data["reference_material"]
)

cost_data["labor_variance"] = (
    cost_data["labor_cost"]
    - cost_data["reference_labor"]
)

cost_data["overhead_variance"] = (
    cost_data["overhead_cost"]
    - cost_data["reference_overhead"]
)

print("\nCost Variance Analysis:")

print(cost_data[
    [
        "component_name",
        "quoted_price",
        "reference_price",
        "price_variance",
        "variance_percentage"
    ]
].to_string(index=False))

# Define review threshold
threshold = 10

# Identify quotations requiring review
cost_data["review_status"] = "Within Threshold"

cost_data.loc[
    cost_data["variance_percentage"] > threshold,
    "review_status"
] = "Review Required"

# Flag missing reference prices
cost_data.loc[
    cost_data["reference_price"].isna()
    | (cost_data["reference_price"] <= 0),
    "review_status"
] = "Reference Required"

print("\nQuotation Review Status:")

print(cost_data[
    [
        "component_name",
        "variance_percentage",
        "review_status"
    ]
].to_string(index=False))

# Calculate total itemized cost
cost_data["calculated_price"] = (
    cost_data["material_cost"]
    + cost_data["labor_cost"]
    + cost_data["overhead_cost"]
)

# Calculate unexplained cost difference
cost_data["unexplained_cost"] = (
    cost_data["quoted_price"]
    - cost_data["calculated_price"]
)

# Identify inconsistent quotations
cost_data["breakdown_status"] = "Consistent"

cost_data.loc[
    cost_data["unexplained_cost"].abs() > 0.01,
    "breakdown_status"
] = "Clarification Required"

print("\nCost Breakdown Validation:")

print(cost_data[
    [
        "component_name",
        "quoted_price",
        "calculated_price",
        "unexplained_cost",
        "breakdown_status"
    ]
].to_string(index=False))




