class Solution:
    def replaceWords(self, dictionary: list[str], sentence: str) -> str:
        
        new = []
        sentence = sentence.split()
        

        dictionary.sort(key = len)

        for x in sentence:
            flag = False
            for y in dictionary:
                if x.startswith(y):
                    new.append(y)
                    flag = True
                    break

            if flag == False:
                new.append(x)

                
        return ' '.join(new)