class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        trips = sorted(trips, key=lambda x: x[1])
        minHeap = []

        amt = 0

        for trip in trips:
            people, start, end = trip
            amt += people
            while minHeap and minHeap[0][0] <= start:
                ending, num = heapq.heappop(minHeap)
                amt -= num
            heapq.heappush(minHeap, [end, people])

            if amt > capacity:
                return False

        return True