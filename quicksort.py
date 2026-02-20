def quicksort(arr, low=0, high=None):
    """
    Sort an array using the quicksort algorithm.
    
    Args:
        arr: List of comparable elements to sort
        low: Starting index (default: 0)
        high: Ending index (default: len(arr) - 1)
    
    Returns:
        The sorted array (in-place sorting)
    """
    if high is None:
        high = len(arr) - 1
    
    if low < high:
        # Partition the array and get the pivot index
        pivot_index = partition(arr, low, high)
        
        # Recursively sort elements before and after partition
        quicksort(arr, low, pivot_index - 1)
        quicksort(arr, pivot_index + 1, high)
    
    return arr


def partition(arr, low, high):
    """
    Partition the array around a pivot element.
    Elements smaller than pivot go to the left, larger to the right.
    
    Args:
        arr: The array to partition
        low: Starting index
        high: Ending index
    
    Returns:
        The index of the pivot element after partitioning
    """
    # Choose the rightmost element as pivot
    pivot = arr[high]
    
    # Index of smaller element (indicates right position of pivot)
    i = low - 1
    
    # Traverse through all elements
    # Compare each element with pivot
    for j in range(low, high):
        # If current element is smaller than or equal to pivot
        if arr[j] <= pivot:
            # Increment index of smaller element
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    
    # Place pivot in its correct position
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    
    return i + 1


if __name__ == "__main__":
    print("Quicksort Algorithm")
    print("=" * 50)
    
    # Get user input
    user_input = input("Enter a list of integers (separated by spaces or commas): ").strip()
    
    if not user_input:
        print("No input provided. Exiting.")
    else:
        try:
            # Parse input - handle both space and comma separated values
            # Replace commas with spaces, then split
            numbers_str = user_input.replace(',', ' ').split()
            arr = [int(num) for num in numbers_str]
            
            # Display original array
            print(f"\nOriginal array: {arr}")
            
            # Sort the array (quicksort modifies in-place)
            sorted_arr = quicksort(arr.copy())
            
            # Display sorted array
            print(f"Sorted array:   {sorted_arr}")
            
        except ValueError:
            print("Error: Please enter only integers separated by spaces or commas.")
            print("Example: 64 34 25 12 22 11 90")
            print("Or:     64, 34, 25, 12, 22, 11, 90")
