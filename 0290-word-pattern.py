class Solution(object):
    def wordPattern(self, pattern, s):
        words = s.split()

        if len(pattern) != len(words):
            return False

        char_map = {}
        word_map = {}

        for ch, word in zip(pattern, words):
            if ch in char_map and char_map[ch] != word:
                return False

            if word in word_map and word_map[word] != ch:
                return False

            char_map[ch] = word
            word_map[word] = ch

        return True
