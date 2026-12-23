class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        def binarySearch(flatList, target):
            l, r = 0, len(flatList)-1
            while l <= r:
                mid = l + (r-l)//2
                if flatList[mid] == target: return True
                elif flatList[mid] < target: l = mid+1
                else: r = mid-1
            return False

        flatList = [item for sublist in matrix for item in sublist]
        return binarySearch(flatList, target)
