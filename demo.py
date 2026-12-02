# Step 1: Create Variables
restaurant_name = "SS Hyderabad Biryani"
food_item = "Chicken Biryani"
order_status = "Preparing"
delivery_partner = "Not Assigned"

# Step 2: Print Initial Status
print("--- INITIAL ORDER STATUS ---")
print(restaurant_name)
print(food_item)
print(order_status)
print(delivery_partner)

# Step 3: Update Variables
order_status = "Out for Delivery"
delivery_partner = "Rahul"

# Step 4: Swap Shortcut (1 line-la exchange)
rider_1 = "Rahul"
rider_2 = "Vignesh"
rider_1, rider_2 = rider_2, rider_1

delivery_partner = rider_1

# Step 5: Final Print (Updated Values)
print("--- UPDATED ORDER STATUS ---")
print(order_status)
print(delivery_partner)