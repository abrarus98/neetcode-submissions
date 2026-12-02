from collections import Counter,defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)
        
        for s in strs:
            
            count = [0] * 26 # a .. z

            for char in s:
                count[ord(char) - ord("a")] += 1 # add 1 to the count

            hashmap[tuple(count)].append(s)

        return list(hashmap.values())

        