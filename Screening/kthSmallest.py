

class Solution:
    def kthSmallest(self, matrix: List[List[int]], k: int) -> int:
        n = len(matrix)
        heap = []

        # Push first element of each row into heap
        for r in range(n):
            heapq.heappush(heap, (matrix[r][0], r, 0))  # (value, row, col)

        # Extract-min k times
        while k > 0:
            val, r, c = heapq.heappop(heap)
            if c + 1 < n:  # push next element from same row
                heapq.heappush(heap, (matrix[r][c + 1], r, c + 1))
            k -= 1

        return val