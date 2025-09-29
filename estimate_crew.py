def estimate_crew(volume_cuft, bulky_count, stair_flights, long_distance):
    """
    Estimate the number of crew members needed for a moving job.
    
    Args:
        volume_cuft (float): Volume in cubic feet
        bulky_count (int): Number of bulky items
        stair_flights (int): Number of stair flights
        long_distance (bool): Whether it's a long distance move
    
    Returns:
        int: The estimated crew size
    """
    crew = 2
    
    if volume_cuft > 480:
        crew += 1
    
    crew += bulky_count // 2
    
    if stair_flights >= 3:
        crew += 1
    
    if long_distance:
        crew += 1
    
    return crew


if __name__ == "__main__":
    # Test case
    print(f"estimate_crew(550, 3, 2, False) = {estimate_crew(550, 3, 2, False)}")  # Expected: 4
