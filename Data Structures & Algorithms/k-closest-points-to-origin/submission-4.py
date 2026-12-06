import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        #just a tuple (dist, x, y)

        h = []

        for point in points:
            x = point[0]
            y = point[1]
            distance = math.sqrt(abs(x)**2 + abs(y)**2)

            if len(h) == k:
                farthest = -h[0][0]

                if distance < farthest:
                    heapq.heappop(h)
                    heapq.heappush(h, (-distance, x, y))

            else:

                heapq.heappush(h, (-distance, x, y))

        for i, point in enumerate(h):
            x = point[1]
            y = point[2]
            h[i] = [x, y]

        return h


        