# Log of visitors on Day 1
visitors_day1 = ["userA", "userB", "userC", "userA", "userD"]

# Log of visitors on Day 2
visitors_day2 = ["userC", "userD", "userE", "userF", "userC"]

# Convert lists to sets to get unique visitors for each day
unique_visitors_day1 = set(visitors_day1)
unique_visitors_day2 = set(visitors_day2)

print(f"Unique visitors on Day 1: {unique_visitors_day1}")
print(f"Unique visitors on Day 2: {unique_visitors_day2}")

# Total unique visitors across both days (Union)
all_unique_visitors = unique_visitors_day1.union(unique_visitors_day2)
print(f"Total unique visitors: {len(all_unique_visitors)}")
print(f"List of all unique visitors: {all_unique_visitors}")

# Users who visited on BOTH days (Intersection)
common_visitors = unique_visitors_day1.intersection(unique_visitors_day2)
print(f"Users who visited on both days: {len(common_visitors)}")
print(f"List of common visitors: {common_visitors}")

# Users who visited on Day 1 BUT NOT Day 2 (Difference)
visited_day1_only = unique_visitors_day1.difference(unique_visitors_day2)
print(f"Users who visited ONLY on Day 1: {len(visited_day1_only)}")
print(f"List of Day 1 only visitors: {visited_day1_only}")

# Users who visited on EITHER Day 1 OR Day 2, but NOT both (Symmetric Difference)
visited_only_one_day = unique_visitors_day1.symmetric_difference(unique_visitors_day2)
print(f"Users who visited on exactly one of the days: {len(visited_only_one_day)}")
print(f"List of visitors on exactly one day: {visited_only_one_day}")