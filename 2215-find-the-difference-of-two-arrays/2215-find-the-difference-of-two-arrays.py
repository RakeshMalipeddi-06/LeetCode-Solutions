class Solution(object):
    def findDifference(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[List[int]]
        """
        r=[]
        a=[]
        b=[]
        for i in nums1:
            if i not in nums2:
                if i not in a:
                    a.append(i)
        r.append(a)
        for i in nums2:
            if i not in nums1:
                if i not in b:
                    b.append(i)
        r.append(b)
        return r