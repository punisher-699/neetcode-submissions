class Solution {
public:
    int maxProduct(vector<int>& nums) {
        
        int res = nums[0];
        int cur_max = 1, cur_min = 1;

        for(auto num : nums){
            int temp = num * cur_max;
            cur_max = max(max(temp, num), cur_min * num);
            cur_min = min(min(temp, num), cur_min * num);
            res = max(res, cur_max);
        }
        return res;
    }
};
