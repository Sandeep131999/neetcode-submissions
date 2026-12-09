class Solution:

    def encode(self, strs: List[str]) -> str:
        encode_output = ""
        for i,value in enumerate(strs):
            encode_output += str(len(value))+"#"+ value
        return encode_output


    def decode(self, s: str) -> List[str]:
        decode_output, i = [],0
        while i < len(s):
            j = s.index("#", i) 

            count = int(s[i:j])    
            start = j + 1
            word = s[start:start + count]
            decode_output.append(word)
            i = start + count
        return decode_output
