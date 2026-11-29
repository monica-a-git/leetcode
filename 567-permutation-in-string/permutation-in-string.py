class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)
        if n1 > n2:
            return False

        # Frequency arrays for the 26 lowercase English letters
        s1_count = [0] * 26
        window_count = [0] * 26

        # Fill counts for s1 and the first window of s2
        for i in range(n1):
            s1_count[ord(s1[i]) - ord('a')] += 1
            window_count[ord(s2[i]) - ord('a')] += 1

        if s1_count == window_count:
            return True

        # Slide the window across the rest of s2
        for i in range(n1, n2):
            # Add new character on the right
            window_count[ord(s2[i]) - ord('a')] += 1
            # Remove old character on the left
            window_count[ord(s2[i - n1]) - ord('a')] -= 1

            if s1_count == window_count:
                return True

        return False