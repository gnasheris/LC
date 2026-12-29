class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        dictionary = {}
        for word in strs:
            sorted_word = ''.join(sorted(word))
            if sorted_word not in dictionary:
                dictionary[sorted_word] = []
            
            #this appends the word into dictionary [sorted word] += word
            dictionary[sorted_word].append(word)

        return list(dictionary.values())


        