class Solution(object):

  def kthDistinct(self, arr, k):
    """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
    counts = {}
    for s in arr:
      counts[s] = counts.get(s, 0) + 1

    for s in arr:
      if counts[s] == 1:
        k -= 1
        if k == 0:
          return s

    return ""