from collections import defaultdict
import heapq


class StockPrice:
    """
    Data structure supporting dynamic updates and min/max queries over a data stream
    using heaps and lazy deletion.

    Overall Space Complexity: O(U)
        - U is the number of unique timestamps processed.
        - timestamp_price dictionary : O(U)
        - price_freq dictionary      : O(P) where P <= U (unique valid prices)
        - min_heap & max_heap        : O(U) entries
        Total Space = O(U)
    """

    def __init__(self):
        """
        Initializes the data structure.
        Time: O(1) | Space: O(1)
        """
        # latest timestamp and its price
        self.latest_price = 0                           # Time: O(1), Space: O(1)
        self.latest_timestamp = 0                       # Time: O(1), Space: O(1)

        # timestamp -> price mapping
        self.timestamp_price = {}                       # Space: O(U) -> stores current price of each timestamp

        # price -> frequency mapping (for lazy deletion)
        self.price_freq = defaultdict(int)              # Space: O(P) -> tracks count of valid occurrences for each price

        # heaps
        self.max_heap = []   # store -price             # Space: O(U) -> max-heap via inverted values
        self.min_heap = []   # store price              # Space: O(U) -> min-heap

    def update(self, timestamp: int, price: int) -> None:
        """
        Updates or inserts the price at a given timestamp.

        Overall Time Complexity : O(log K) where K is the number of elements in the heap (K <= U)
            - Map lookups & updates : O(1) average
            - Heap pushes           : O(log K)
            Total Time = O(log K)

        Overall Auxiliary Space : O(1) per update call
        """
        # if timestamp already exists, invalidate old price
        if timestamp in self.timestamp_price:           # Time: O(1) average hash map lookup
            prev_price = self.timestamp_price[timestamp]# Time: O(1) lookup
            self.price_freq[prev_price] -= 1            # Time: O(1) frequency decrement (logically invalidates old price)

            # update latest price if modifying current latest timestamp
            if timestamp == self.latest_timestamp:      # Time: O(1) comparison
                self.latest_price = price               # Time: O(1)

        # if new timestamp is the latest
        elif timestamp > self.latest_timestamp:         # Time: O(1) comparison
            self.latest_timestamp = timestamp           # Time: O(1)
            self.latest_price = price                   # Time: O(1)

        # push price into heaps if first occurrence among active prices
        if self.price_freq[price] == 0:                 # Time: O(1)
            heapq.heappush(self.max_heap, -price)       # Time: O(log K) heap push
            heapq.heappush(self.min_heap, price)        # Time: O(log K) heap push

        # update mappings
        self.timestamp_price[timestamp] = price         # Time: O(1) average hash map insertion
        self.price_freq[price] += 1                     # Time: O(1) frequency increment

    def current(self) -> int:
        """
        Returns the latest price seen so far.
        Time Complexity : O(1)
        Space Complexity: O(1)
        """
        return self.latest_price                        # Time: O(1), Space: O(1)

    def maximum(self) -> int:
        """
        Returns the current maximum price using lazy deletion.

        Overall Time Complexity : Amortized O(1), Worst-Case O(K log K)
            - Invalid entries are flushed from heap top. Each entry was pushed once
              and is popped at most once across the lifetime of the structure.
            - Amortized cost across all queries is O(log K) or O(1).
        Overall Space Complexity: O(1) auxiliary
        """
        # remove invalid max values from heap top (lazy cleanup)
        while self.price_freq[-self.max_heap[0]] == 0:  # Time: O(1) check heap top
            heapq.heappop(self.max_heap)                # Time: O(log K) per popped stale element
        return -self.max_heap[0]                        # Time: O(1) peek max value

    def minimum(self) -> int:
        """
        Returns the current minimum price using lazy deletion.

        Overall Time Complexity : Amortized O(1), Worst-Case O(K log K)
            - Invalid entries are flushed from heap top. Each entry is popped at most once.
            - Amortized cost across all queries is O(log K) or O(1).
        Overall Space Complexity: O(1) auxiliary
        """
        # remove invalid min values from heap top (lazy cleanup)
        while self.price_freq[self.min_heap[0]] == 0:   # Time: O(1) check heap top
            heapq.heappop(self.min_heap)                # Time: O(log K) per popped stale element
        return self.min_heap[0]                         # Time: O(1) peek min value


# ---------------------------------------------------
# 🧪 Driver Code (Testing)
# ---------------------------------------------------

if __name__ == "__main__":
    sp = StockPrice()

    sp.update(1, 10)
    sp.update(2, 5)
    print("Current:", sp.current())    # 5
    print("Maximum:", sp.maximum())    # 10
    print("Minimum:", sp.minimum())    # 5

    sp.update(1, 3)    # update previous timestamp
    print("Maximum:", sp.maximum())    # 5
    print("Minimum:", sp.minimum())    # 3

    sp.update(4, 2)
    print("Current:", sp.current())    # 2
    print("Maximum:", sp.maximum())    # 5
    print("Minimum:", sp.minimum())    # 2
