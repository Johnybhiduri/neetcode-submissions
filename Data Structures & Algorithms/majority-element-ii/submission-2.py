class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        result = []
        can1 = None
        can2 = None
        count1 = 0
        count2 = 0
        for num in nums:
            if can1 == num:
                count1+=1
            elif can2 == num:
                count2+=1
            elif count1 == 0:
                can1 = num
                count1+=1
            elif count2 == 0:
                can2 = num
                count2+=1
            else:
                count1-=1
                count2-=1
        
        if can1 is not None:
            act_count1 = 0
            for num in nums:
                if num == can1:
                    act_count1+=1
            
            if act_count1 > len(nums)/3:
                result.append(can1)
        
        if can2 is not None:
            act_count2 = 0
            for num in nums:
                if num == can2:
                    act_count2+=1
            if act_count2 > len(nums)/3:
                result.append(can2)
        
        
        
        return result