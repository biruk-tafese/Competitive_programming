
def countResponseTimeRegressions(responseTimes):
    #If array is empty or has only one element, return 0
    if len(responseTimes) <= 1:
        return 0
    
    # To count elements greater than average    
    count = 0
    
    # Start with the first element
    running_sum = responseTimes[0]
    
    # We'll add comparison logic here
    for i in range(1, len(responseTimes)):
        
        #Calculate the average of the previous elements
        average = running_sum / i  
        
        #Check if current element is greater than average
        if responseTimes[i] > average:
            count += 1
            
        #Update running sum for next iteration
        running_sum += responseTimes[i]
        return count
        
     

if __name__ == '__main__':
    responseTimes_count = int(input().strip())

    responseTimes = []

    for _ in range(responseTimes_count):
        responseTimes_item = int(input().strip())
        responseTimes.append(responseTimes_item)

    result = countResponseTimeRegressions(responseTimes)

    print(result)
