class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        p = len(position)
        combined_pos_time = [(position[i], (target - position[i]) / speed[i]) for i in range(p)]
        combined_pos_time.sort(key=lambda u: u[0])
        running_max = 0
        num_fleets = 0
        if p == 1:
            return 1

        for i in range(p - 1, -1, -1):
            (pos_curr, time_curr) = combined_pos_time[i]
            if running_max < time_curr:
                num_fleets += 1
                running_max = time_curr

        # for i in range(1, p):
        #     (pos_curr, time_curr) = combined_pos_time[i]
        #     (pos_prev, time_prev) = combined_pos_time[i - 1]
        #     if time_curr >= time_prev:
        #         num_fleets -= 1


        
        return num_fleets