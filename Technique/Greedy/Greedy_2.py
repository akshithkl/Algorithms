def bubble_sort_by_end_time(activities):
    """Sort activities by their end times using Bubble Sort."""
    n = len(activities)
    for i in range(n):
        for j in range(0, n - i - 1):
            if activities[j][1] > activities[j + 1][1]:  # Compare end times
                activities[j], activities[j + 1] = activities[j + 1], activities[j]  # Swap
    return activities

def maxActivities(activities):
    # Sort activities by end time without using sort() or lambda
    activities = bubble_sort_by_end_time(activities)

    selected = []
    last_end_time = 0

    for activity in activities:
        start, end = activity
        if start >= last_end_time:  # Non-overlapping condition
            selected.append(activity)
            last_end_time = end  # Update last selected activity's end time
    
    return selected

# Example usage
activities = [(1, 3), (2, 5), (3, 9), (6, 8), (5, 7)]
result = maxActivities(activities)
print("Selected Activities:", result)



# | Step                    | Time Complexity | Space Complexity |
# |-------------------------|------------------|------------------|
# | Bubble Sort             | `O(n^2)`         | `O(1)`           |
# | Activity Selection Loop | `O(n)`           | `O(n)`           |
# | **Total**               | `O(n^2)`         | `O(n)`           |