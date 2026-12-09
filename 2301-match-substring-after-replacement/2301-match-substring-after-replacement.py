
class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        m = len(sub)
        n = len(s)

        mapping_set = set()

        for old, new in mappings:
            mapping_set.add((old, new))

        for i in range(n - m + 1):
            match = True

            for j in range(m):
                if sub[j] != s[i + j]:
                    if (sub[j], s[i + j]) not in mapping_set:
                        match = False
                        break

            if match:
                return True

        return False
