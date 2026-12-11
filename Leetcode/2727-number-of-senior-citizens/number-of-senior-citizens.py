class Solution:
    def countSeniors(self, details: List[str]) -> int:
        count=0
        for i in details:
            age=i[11:13]
            # print(age)
            if int(age)>60:
                count+=1
        return count
        