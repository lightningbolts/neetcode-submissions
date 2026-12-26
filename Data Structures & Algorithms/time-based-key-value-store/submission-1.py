class TimeMap:

    def __init__(self):
        self.d = {} # { k: [(v, t)]}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.d:
            self.d[key] = [(value, timestamp)]
        else:
            self.d[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.d:
            return ""

        arr = self.d[key]
        n = len(arr)

        if n == 0:
            return ""
        
        l = 0
        r = n - 1

        while l <= r:
            m = (l + r) // 2
            m_pair = arr[m]
            l_pair = arr[l]
            r_pair = arr[r]

            if m_pair[1] == timestamp:
                return m_pair[0]
            elif m_pair[1] < timestamp:
                l = m + 1
            else:
                r = m - 1

        # l > r
        if r >= 0:
            return arr[r][0]

        return ""
