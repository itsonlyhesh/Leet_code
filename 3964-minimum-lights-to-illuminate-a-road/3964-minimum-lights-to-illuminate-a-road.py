class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        diff = [0] * (n + 1)

        # Step 1: Mark illuminated ranges using a difference array
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        # Build the visibility array via prefix sum
        visible = [False] * n
        curr = 0
        for i in range(n):
            curr += diff[i]
            if curr > 0:
                visible[i] = True

        # Step 2: Greedily cover unlit positions
        added = 0
        i = 0
        while i < n:
            if not visible[i]:
                added += 1
                i += 3  # New bulb at i + 1 covers i, i + 1, and i + 2
            else:
                i += 1

        return added