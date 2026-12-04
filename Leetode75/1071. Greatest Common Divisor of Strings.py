class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        largest_sub_string = []
        i = 0

        while i < len(str1) and i < len(str2):
            if str1[i] == str2[i]:
                largest_sub_string.append(str1[i])
            else:
                break
            
            i += 1
        
        return ''.join(largest_sub_string)
