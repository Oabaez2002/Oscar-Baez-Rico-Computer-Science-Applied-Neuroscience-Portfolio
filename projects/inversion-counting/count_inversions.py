# Oscar A. Baez Rico — CCOM 4006, March 2024
# Original coursework logic; comments and blank lines condensed for publication.
import random
import time
def CountInv(A):
    n = len(A)
    leftHalfOfA = A[:n // 2]
    rightHalfOfA = A[n // 2:]
    if n < 2:
        return 0
    else:
      leftInv = CountInv(leftHalfOfA)
      rightInv = CountInv(rightHalfOfA)
      splitInv = CountSplitInv(leftHalfOfA,rightHalfOfA)
      return leftInv + rightInv + splitInv
def CountSplitInv(left,right):
    mergedSortedArray = []
    n = len(right) + len(left)
    i = 0
    j = 0
    SplitResultInv = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            mergedSortedArray.append(left[i])
            i = i + 1
        else:
            mergedSortedArray.append(right[j])
            j = j + 1
            SplitResultInv = SplitResultInv + (n//2) - i
    while i < len(left):
        mergedSortedArray.append(left[i])
        i = i + 1
    while j < len(right):
        mergedSortedArray.append(right[j])
        j = j + 1
    return SplitResultInv
def experiments():
   NUMEXPS = 10
   timeMap = {}
   for n in range (5000,55000,5000):
        totalTime = 0
        for i in range(NUMEXPS):
            A = random.sample(range(1, 10*n+1), n)
            startTime = time.time()
            inversions = CountInv(A)
            endTime = time.time()
            totalTime = totalTime + (endTime - startTime)
        timeMap[n] = totalTime / NUMEXPS
   return timeMap
def Open_And_Store(fileName):
        array_extracted = []
        with open(fileName) as file:
            array_extracted = [int(line.strip()) for line in file.readlines()]
        return array_extracted
print("1. Count the number of inversions in a file specified by the user")
print("2. Run a series of experiments to estimate the running time of the algorithm for particular array sizes")
print("                                                                                                       ")
A = []
while True:
    try:
        option = int(input("Choose a task: "))
        if option == 1:
           try:
            print("                      ")
            file_name = input("Enter the file name: ")
            A = Open_And_Store(file_name)
            print("Number of inversions:", CountInv(A))
            print("                      ")
           except FileNotFoundError:
            print("ERROR: File not found")
            print("                      ")
        elif option == 2:
            results = experiments()
            print("                      ")
            print("  n   \t      Time  ")
            print("-----   -------------------")
            for n,time_ in results.items():
             print(f"{n}\t{time_}")
            print("                      ")
        else:
            print("ERROR: Option does not exist, there are only 2 tasks")
    except ValueError as e:
        print("ERROR: Enter numbers only")
        continue
