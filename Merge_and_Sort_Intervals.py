def mergeHighDefinitionIntervals(intervals):
    
    #Handle edge cases first
    if not intervals:
        return []
    
    # Sort intervals by start time ( first element)
    intervals.sort(key=lambda x:x[0])
    
    #Intialize result list with he first interval
    merged = [intervals[0]]
    
    # Iterate through remianing intervals
    for current in intervals[1:]:
        # Get the last merged interval for comparison
        last_merged = merged[-1]
            
        #Check if current interval overlaps with last_merged
        if current[0] <= last_merged[1]:
            #Overlap found - extend the end interval to result
            last_merged[1] = max(last_merged[1], current[1])
        else:
            
            # No overlap - add current interval to result
            merged.append(current)
    return merged
        
    
    
    

if __name__ == '__main__':
    intervals_rows = int(input().strip())
    intervals_columns = int(input().strip())

    intervals = []

    for _ in range(intervals_rows):
        intervals.append(list(map(int, input().rstrip().split())))

    result = mergeHighDefinitionIntervals(intervals)

    print('\n'.join([' '.join(map(str, x)) for x in result]))
