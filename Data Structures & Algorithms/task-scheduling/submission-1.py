class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = Counter(tasks)

        # Max heap: highest frequency first
        available = [-count for count in freq.values()]
        heapq.heapify(available)

        # Min heap: earliest availability time first
        cooldown = []

        time = 0

        while available or cooldown:

            # Move tasks whose cooldown has expired
            while cooldown and cooldown[0][0] <= time:
                available_time, remaining = heapq.heappop(cooldown)
                heapq.heappush(available, remaining)

            if available:
                remaining = heapq.heappop(available)

                remaining += 1  # One execution completed

                if remaining < 0:
                    heapq.heappush(
                        cooldown,
                        (time + n + 1, remaining)
                    )

            time += 1

        return time